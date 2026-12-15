#!/usr/bin/env python3
"""
Audit deliverables (.doc HTML, .docx/Word ZIP, .xlsx, .svg) against FPT Telecom
format, typography, table layout, BR naming, and diagram rules before delivery.

Usage:
    python3 .agent/scripts/audit_deliverable.py <path1> [<path2> ...]
"""
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter


def is_zip(path: str) -> bool:
    try:
        with open(path, "rb") as f:
            return f.read(4) == b"PK\x03\x04"
    except OSError:
        return False


def audit_html_doc(path: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    # 1. Font family check
    fonts = re.findall(r"font-family\s*:\s*([^;}]+)", html, flags=re.IGNORECASE)
    cleaned_fonts = [ft.strip().strip("\"'") for ft in fonts if ft.strip().strip("\"'")]
    non_tnr = [ft for ft in cleaned_fonts if "times new roman" not in ft.lower()]
    if non_tnr:
        counts = Counter(non_tnr).most_common(5)
        errors.append(f"Font khac 'Times New Roman' (Global Rule 19): {counts}")

    # 2. Detail / heading font size checks in CSS or inline
    body_match = re.search(r"body\s*\{[^}]*font-size\s*:\s*([0-9.]+pt)", html, flags=re.IGNORECASE)
    if body_match and body_match.group(1).lower() != "13pt":
        errors.append(f"Body font-size la {body_match.group(1)} (yeu cau 13pt theo Global Rule 19)")

    for tag, expected in [("h1", "16pt"), ("h2", "15pt"), ("h3", "14pt")]:
        m = re.search(rf"(?:^|\s){tag}\s*\{{[^}}]*font-size\s*:\s*([0-9.]+pt)", html, flags=re.IGNORECASE)
        if m and m.group(1).lower() != expected:
            warnings.append(f"<{tag}> font-size la {m.group(1)} (chuan Rule 19 la {expected} Bold)")

    # 3. BR prefix violation (Global Rule 23)
    text_only = re.sub(r"<[^>]+>", " ", html)
    prefixed_br = sorted(set(re.findall(r"\b[A-Za-z0-9_]+-BR-\d+\b", text_only)))
    if prefixed_br:
        errors.append(
            f"Ma BR co tien to (vi pham Global Rule 23, chi dung BR-01, BR-02...): {prefixed_br[:8]}"
        )

    # 4. Unfilled TOC page 'X' or placeholders
    toc_x = re.findall(r'class="toc-entry[^"]*"[^>]*>.*?(?:\t|>)X</p>', html, flags=re.DOTALL)
    if toc_x:
        warnings.append(f"Muc luc (TOC) con {len(toc_x)} dong chua dien so trang thuc (van de 'X').")

    placeholders = sorted(set(re.findall(r"\[(?:PLACEHOLDER|DD/MM/YYYY|Tên [^\]]+|TÊN [^\]]+)\]", text_only)))
    if placeholders:
        warnings.append(f"Con placeholder chua thay the: {placeholders[:6]}")

    # 5. Table overflow / alignment check
    tables = re.findall(r"<table\b([^>]*)>", html, flags=re.IGNORECASE)
    no_width_tables = [t for t in tables if "width" not in t.lower() and "data-table" not in t.lower() and "usecase-table" not in t.lower()]
    if no_width_tables:
        warnings.append(f"Co {len(no_width_tables)} the <table> chua khai bao width ro rang (de lech le Word).")

    return errors, warnings


def audit_openxml_doc(path: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

    with zipfile.ZipFile(path) as z:
        if "word/document.xml" not in z.namelist():
            return ["Khong tim thay word/document.xml trong file OpenXML."], []
        root = ET.fromstring(z.read("word/document.xml"))

        # 1. Fonts in document.xml
        non_tnr = Counter()
        for rf in root.findall(".//w:rFonts", ns):
            for attr in ("ascii", "hAnsi", "cs"):
                val = rf.attrib.get(f"{{{ns['w']}}}{attr}")
                if val and val.lower() not in ("times new roman", "symbol", "wingdings"):
                    non_tnr[val] += 1
        if non_tnr:
            errors.append(f"Co run dung font khac 'Times New Roman': {non_tnr.most_common(5)}")

        # 2. Detail font sizes in runs (w:sz is in half-points: 26 == 13pt)
        sz_counter = Counter()
        for sz in root.findall(".//w:r/w:rPr/w:sz", ns):
            val = sz.attrib.get(f"{{{ns['w']}}}val")
            if val:
                sz_counter[val] += 1
        if sz_counter and "26" not in sz_counter:
            warnings.append(f"Khong thay run co chu 13pt (w:sz=26); cac co chu hien co (half-pt): {sz_counter.most_common(6)}")

        # 3. Table widths (Global Rule 20 & 21)
        tbl_widths = []
        for idx, tbl in enumerate(root.findall(".//w:tbl", ns), 1):
            tw = tbl.find("./w:tblPr/w:tblW", ns)
            if tw is None:
                warnings.append(f"Bang #{idx} thieu w:tblW.")
                continue
            w_val = tw.attrib.get(f"{{{ns['w']}}}w", "")
            w_type = tw.attrib.get(f"{{{ns['w']}}}type", "")
            if w_type == "dxa":
                try:
                    num = float(w_val)
                    tbl_widths.append(round(num))
                    if num > 15500:
                        errors.append(f"Bang #{idx} co chieu rong {num} dxa > 15500 dxa (nguy co tran vien A4).")
                except ValueError:
                    pass
        if len(set(tbl_widths)) > 4:
            warnings.append(f"Do rong cac bang chua dong deu ({len(set(tbl_widths))} gia tri dxa khac nhau): {sorted(set(tbl_widths))[:8]}")

        # 4. Text checks (BR prefix, placeholders)
        all_text = "".join(t.text or "" for t in root.findall(".//w:t", ns))
        prefixed_br = sorted(set(re.findall(r"\b[A-Za-z0-9_]+-BR-\d+\b", all_text)))
        if prefixed_br:
            errors.append(f"Ma BR co tien to (vi pham Global Rule 23): {prefixed_br[:8]}")

        placeholders = sorted(set(re.findall(r"\[(?:PLACEHOLDER|DD/MM/YYYY|Tên [^\]]+|TÊN [^\]]+)\]", all_text)))
        if placeholders:
            warnings.append(f"Con placeholder chua thay the: {placeholders[:6]}")

    return errors, warnings


def audit_svg(path: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        svg = f.read()

    if "viewBox" not in svg:
        warnings.append("SVG thieu thuoc tinh viewBox (co the bi cat khi nhung vao Word/Figma).")

    has_white_bg = bool(
        re.search(r'fill\s*[:=]\s*["\']?(?:#ffffff|#fff|white)\b', svg, flags=re.IGNORECASE)
        or re.search(r'background(?:-color)?\s*:\s*(?:#ffffff|#fff|white)\b', svg, flags=re.IGNORECASE)
    )
    if not has_white_bg:
        errors.append("SVG chua khai bao nen trang (Global Rule 16 yeu cau nen trang).")

    text_only = re.sub(r"<[^>]+>", " ", svg)
    prefixed_br = sorted(set(re.findall(r"\b[A-Za-z0-9_]+-BR-\d+\b", text_only)))
    if prefixed_br:
        errors.append(f"SVG co ma BR gan tien to (vi pham Global Rule 23): {prefixed_br[:8]}")

    return errors, warnings


def audit_xlsx(path: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    ns_main = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}

    with zipfile.ZipFile(path) as z:
        # 1. Check formula / cached errors across sheets
        for name in sorted(z.namelist()):
            if name.startswith("xl/worksheets/sheet") and name.endswith(".xml"):
                xml_data = z.read(name).decode("utf-8", errors="ignore")
                for err_tok in ("#REF!", "#NAME?", "#VALUE!", "#DIV/0!", "#ERROR!"):
                    if f">{err_tok}<" in xml_data:
                        errors.append(f"{name} chua loi cong thuc {err_tok}.")

        # 2. Check fonts in xl/styles.xml
        if "xl/styles.xml" in z.namelist():
            styles_root = ET.fromstring(z.read("xl/styles.xml"))
            fonts = {
                n.attrib.get("val")
                for n in styles_root.findall(".//s:fonts/s:font/s:name", ns_main)
                if n.attrib.get("val")
            }
            non_tnr = sorted(ft for ft in fonts if ft.lower() != "times new roman")
            if non_tnr:
                warnings.append(f"Workbook co font ngoai 'Times New Roman': {non_tnr}")

        # 3. Check shared strings for formula error tokens
        if "xl/sharedStrings.xml" in z.namelist():
            ss = z.read("xl/sharedStrings.xml").decode("utf-8", errors="ignore")
            for err_tok in ("#REF!", "#NAME?", "#VALUE!", "#ERROR!"):
                if err_tok in ss:
                    errors.append(f"SharedStrings chua loi {err_tok}.")

    return errors, warnings


def audit_file(path: str) -> int:
    if not os.path.exists(path):
        print(f"[FAIL] Khong tim thay file: {path}")
        return 1

    ext = os.path.splitext(path)[1].lower()
    if ext == ".docx" or (ext == ".doc" and is_zip(path)):
        errors, warnings = audit_openxml_doc(path)
    elif ext == ".doc" or ext in (".html", ".htm"):
        errors, warnings = audit_html_doc(path)
    elif ext == ".svg":
        errors, warnings = audit_svg(path)
    elif ext == ".xlsx":
        errors, warnings = audit_xlsx(path)
    else:
        print(f"[SKIP] Dinh dang chua ho tro audit tu dong: {path}")
        return 0

    status = "PASS" if not errors else "FAIL"
    print(f"[{status}] {path}")
    for e in errors:
        print(f"  - ERROR: {e}")
    for w in warnings:
        print(f"  - WARN : {w}")
    return 1 if errors else 0


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 .agent/scripts/audit_deliverable.py <file1> [<file2> ...]")
        return 2
    exit_code = 0
    for p in sys.argv[1:]:
        exit_code |= audit_file(p)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
