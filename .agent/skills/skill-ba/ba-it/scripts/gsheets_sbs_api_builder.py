#!/usr/bin/env python3
"""
Side-by-Side (Request | Response) API Specification Builder for Google Sheets.

Generates preclean, batch ops, and formatting/Data Validation/Conditional Formatting
requests compatible with `gsheets mutate raw-batch` and `gsheets mutate batch`.
Zero external Python dependencies (pure standard library).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

# FPT Telecom standard palette
C_NAVY = {"red": 0.0, "green": 0.329, "blue": 0.651}        # #0054A6
C_DARK_NAVY = {"red": 0.047, "green": 0.176, "blue": 0.337}  # #0C2D56
C_ORANGE = {"red": 0.949, "green": 0.396, "blue": 0.133}    # #F26522
C_WHITE = {"red": 1.0, "green": 1.0, "blue": 1.0}
C_DARK = {"red": 0.118, "green": 0.161, "blue": 0.231}
C_MUTED = {"red": 0.278, "green": 0.333, "blue": 0.412}
C_SEC_BG = {"red": 0.922, "green": 0.953, "blue": 0.988}    # #EBF3FC
C_SUB_BG = {"red": 0.969, "green": 0.976, "blue": 0.988}
C_ZEBRA = {"red": 0.988, "green": 0.992, "blue": 1.0}
C_REQ_HDR = {"red": 0.988, "green": 0.933, "blue": 0.886}   # #FCEEE2
C_REQ_FG = {"red": 0.604, "green": 0.204, "blue": 0.071}
C_RES_HDR = {"red": 0.898, "green": 0.965, "blue": 0.922}   # #E5F6EB
C_RES_FG = {"red": 0.086, "green": 0.396, "blue": 0.204}
C_BORDER = {"red": 0.816, "green": 0.843, "blue": 0.871}

STATUS_PALETTE: dict[str, tuple[dict[str, float], dict[str, float]]] = {
    "Đủ": ({"red": 0.863, "green": 0.988, "blue": 0.906}, {"red": 0.086, "green": 0.396, "blue": 0.204}),
    "Hiện có": ({"red": 0.863, "green": 0.988, "blue": 0.906}, {"red": 0.086, "green": 0.396, "blue": 0.204}),
    "Từ JS Bundle": ({"red": 0.878, "green": 0.949, "blue": 0.996}, {"red": 0.012, "green": 0.412, "blue": 0.631}),
    "Cần mở rộng": ({"red": 0.996, "green": 0.953, "blue": 0.780}, {"red": 0.573, "green": 0.251, "blue": 0.055}),
    "Thiếu một phần": ({"red": 0.996, "green": 0.953, "blue": 0.780}, {"red": 0.573, "green": 0.251, "blue": 0.055}),
    "Lệch cấu trúc": ({"red": 0.996, "green": 0.953, "blue": 0.780}, {"red": 0.573, "green": 0.251, "blue": 0.055}),
    "Thiếu FCP & CMS": ({"red": 0.996, "green": 0.886, "blue": 0.886}, {"red": 0.600, "green": 0.106, "blue": 0.106}),
    "Thiếu FCP": ({"red": 0.996, "green": 0.886, "blue": 0.886}, {"red": 0.600, "green": 0.106, "blue": 0.106}),
    "Thiếu / Null": ({"red": 0.996, "green": 0.886, "blue": 0.886}, {"red": 0.600, "green": 0.106, "blue": 0.106}),
    "Bổ sung FCP": ({"red": 0.996, "green": 0.886, "blue": 0.886}, {"red": 0.600, "green": 0.106, "blue": 0.106}),
    "Thiếu CMS": ({"red": 0.996, "green": 0.914, "blue": 0.835}, {"red": 0.604, "green": 0.204, "blue": 0.071}),
    "Bổ sung CMS": ({"red": 0.996, "green": 0.914, "blue": 0.835}, {"red": 0.604, "green": 0.204, "blue": 0.071}),
    "Đề xuất mới": ({"red": 0.933, "green": 0.910, "blue": 0.996}, {"red": 0.357, "green": 0.129, "blue": 0.714}),
    "Chờ làm rõ": ({"red": 0.945, "green": 0.961, "blue": 0.976}, {"red": 0.278, "green": 0.333, "blue": 0.412}),
    "Y": ({"red": 0.996, "green": 0.886, "blue": 0.886}, {"red": 0.600, "green": 0.106, "blue": 0.106}),
    "N": ({"red": 0.945, "green": 0.961, "blue": 0.976}, {"red": 0.278, "green": 0.333, "blue": 0.412}),
    "Bắt buộc": ({"red": 0.996, "green": 0.886, "blue": 0.886}, {"red": 0.600, "green": 0.106, "blue": 0.106}),
    "Cao": ({"red": 0.996, "green": 0.914, "blue": 0.835}, {"red": 0.604, "green": 0.204, "blue": 0.071}),
    "Trung bình": ({"red": 0.996, "green": 0.953, "blue": 0.780}, {"red": 0.573, "green": 0.251, "blue": 0.055}),
}

DROPDOWN_SETS: dict[str, list[str]] = {
    "api_status": ["Hiện có", "Từ JS Bundle", "Cần mở rộng", "Bổ sung FCP", "Bổ sung CMS", "Đề xuất mới", "Chờ làm rõ"],
    "severity": ["Bắt buộc", "Cao", "Trung bình"],
    "yn": ["Y", "N"],
}

DEFAULT_SBS_WIDTHS = [130, 155, 130, 100, 160, 210, 175, 110, 145, 155, 145, 140, 115, 130, 220, 210]


class SbsApiSheetBuilder:
    """Builds Google Sheets requests for matrix tables and Side-by-Side API specs."""

    def __init__(self, title: str, sheet_id: int, col_widths: list[int] | None = None, freeze_rows: int = 2):
        self.title = title
        self.sheet_id = sheet_id
        self.col_widths = col_widths or list(DEFAULT_SBS_WIDTHS)
        self.freeze_rows = freeze_rows
        self.rows: list[list[str]] = []
        self.row_meta: list[dict[str, Any]] = []

    def add_banner(self, title_text: str, subtitle_text: str = "") -> None:
        ncols = len(self.col_widths)
        self.rows.append([title_text] + [""] * (ncols - 1))
        self.row_meta.append({"kind": "banner"})
        if subtitle_text:
            self.rows.append([subtitle_text] + [""] * (ncols - 1))
            self.row_meta.append({"kind": "subtitle"})
        self.add_spacer()

    def add_section(self, text: str) -> None:
        ncols = len(self.col_widths)
        self.rows.append([text] + [""] * (ncols - 1))
        self.row_meta.append({"kind": "section"})

    def add_table_header(
        self,
        headers: list[str],
        center_first: bool = True,
        merges: list[tuple[int, int]] | None = None,
    ) -> None:
        if len(headers) != len(self.col_widths):
            raise ValueError(f"{self.title}: header len {len(headers)} != {len(self.col_widths)}")
        self.rows.append(headers)
        self.row_meta.append({"kind": "header", "center_first": center_first, "merges": merges or []})

    def add_data_row(
        self,
        values: list[str],
        dropdowns: dict[int, str] | None = None,
        center_cols: list[int] | None = None,
        merges: list[tuple[int, int]] | None = None,
    ) -> None:
        if len(values) != len(self.col_widths):
            raise ValueError(f"{self.title}: row len {len(values)} != {len(self.col_widths)} -> {values[:3]}")
        self.rows.append([str(v) for v in values])
        self.row_meta.append({
            "kind": "data",
            "dropdowns": dropdowns or {},
            "center_cols": center_cols if center_cols is not None else [0],
            "merges": merges or [],
        })

    def add_spacer(self) -> None:
        self.rows.append([""] * len(self.col_widths))
        self.row_meta.append({"kind": "spacer"})

    def add_sbs_api(
        self,
        api_title: str,
        req_rows: list[tuple[str, list[str], str, str, str] | list[Any]],
        res_rows: list[tuple[str, list[str], str, str, str] | list[Any]],
        req_json: str = "",
        res_json: str = "",
    ) -> None:
        """Append one Side-by-Side API block with per-side dynamic Field level columns."""
        ncols = len(self.col_widths)
        req_depth = max((len(r[1]) for r in req_rows), default=1)
        res_depth = max((len(r[1]) for r in res_rows), default=1)

        req_field_hdrs = ["Field"] if req_depth == 1 else [f"Field level {i + 1}" for i in range(req_depth)]
        res_field_hdrs = ["Field"] if res_depth == 1 else [f"Field level {i + 1}" for i in range(res_depth)]

        req_hdr = ["Object"] + req_field_hdrs + ["Type", "Required", "Mô tả", "JSON Mẫu"]
        res_hdr = ["Object"] + res_field_hdrs + ["Type", "Trạng thái", "Mô tả", "JSON Mẫu"]
        req_ncols = len(req_hdr)
        res_ncols = len(res_hdr)
        res_start = req_ncols + 1  # 1 empty gap column separates Request & Response
        res_end = res_start + res_ncols
        total_used = res_end
        if total_used > ncols:
            raise ValueError(f"{api_title}: total_used {total_used} exceeds col_widths {ncols}")

        pad_tail = [""] * (ncols - total_used)

        banner_end = max(total_used, min(13, ncols))
        self.rows.append([api_title] + [""] * (ncols - 1))
        self.row_meta.append({"kind": "sbs_api_title", "end_col": banner_end})

        row_grp = (["Request"] + [""] * (req_ncols - 1)) + [""] + (["Response"] + [""] * (res_ncols - 1)) + pad_tail
        self.rows.append(row_grp)
        self.row_meta.append({"kind": "sbs_grp", "req_end": req_ncols, "res_start": res_start, "res_end": res_end})

        hdr = req_hdr + [""] + res_hdr + pad_tail
        self.rows.append(hdr)
        self.row_meta.append({"kind": "sbs_hdr", "req_end": req_ncols, "res_start": res_start, "res_end": res_end})

        req_col_idx = 1 + req_depth + 1
        req_json_idx = req_ncols - 1
        res_status_idx = res_start + 1 + res_depth + 1
        res_json_idx = res_end - 1

        n_rows = max(len(req_rows), len(res_rows))
        for i in range(n_rows):
            if i < len(req_rows):
                obj, flds, tp, reqd, desc = req_rows[i]
                f_padded = list(flds) + [""] * (req_depth - len(flds))
                left = [str(obj)] + [str(x) for x in f_padded] + [str(tp), str(reqd), str(desc), req_json if i == 0 else ""]
            else:
                left = [""] * req_ncols

            if i < len(res_rows):
                obj, flds, tp, st, desc = res_rows[i]
                f_padded = list(flds) + [""] * (res_depth - len(flds))
                right = [str(obj)] + [str(x) for x in f_padded] + [str(tp), str(st), str(desc), res_json if i == 0 else ""]
            else:
                right = [""] * res_ncols

            row = left + [""] + right + pad_tail
            dds: dict[int, str] = {}
            if i < len(req_rows) and str(req_rows[i][3]).strip() in ("Y", "N"):
                dds[req_col_idx] = "yn"
            if i < len(res_rows) and str(res_rows[i][3]).strip():
                dds[res_status_idx] = "api_status"

            self.rows.append(row)
            self.row_meta.append({
                "kind": "sbs_data",
                "has_left": i < len(req_rows),
                "has_right": i < len(res_rows),
                "req_end": req_ncols,
                "res_start": res_start,
                "res_end": res_end,
                "req_json_idx": req_json_idx,
                "res_json_idx": res_json_idx,
                "dropdowns": dds,
                "json_left": i == 0 and bool(req_json),
                "json_right": i == 0 and bool(res_json),
            })

        self.add_spacer()

    def to_grid_prep_requests(self, max_rows: int = 700, max_cols: int = 26) -> list[dict[str, Any]]:
        """Ensure tab title and minimum grid bounds before preclean & batch clear."""
        target_rows = max(len(self.rows) + 30, max_rows)
        target_cols = max(len(self.col_widths), max_cols)
        return [{
            "updateSheetProperties": {
                "properties": {
                    "sheetId": self.sheet_id,
                    "title": self.title,
                    "gridProperties": {"rowCount": target_rows, "columnCount": target_cols},
                },
                "fields": "title,gridProperties.rowCount,gridProperties.columnCount",
            }
        }]

    def to_clear_op(self, max_rows: int = 700, max_cols: int = 26) -> dict[str, Any]:
        col_end = self._col_letter(max(len(self.col_widths), max_cols))
        row_end = max(len(self.rows) + 30, max_rows)
        return {"op": "clear", "range": f"'{self.title}'!A1:{col_end}{row_end}"}

    def to_write_op(self) -> dict[str, Any]:
        max_col = self._col_letter(len(self.col_widths))
        return {
            "op": "write",
            "range": f"'{self.title}'!A1:{max_col}{len(self.rows)}",
            "data": self.rows,
            "value_input": "RAW",
        }

    def to_preclean_requests(self, existing_cond_count: int = 0, max_rows: int = 700, max_cols: int = 26) -> list[dict[str, Any]]:
        sid = self.sheet_id
        end_row = max(len(self.rows) + 30, max_rows)
        end_col = max(len(self.col_widths), max_cols)
        reqs: list[dict[str, Any]] = []
        for _ in range(existing_cond_count):
            reqs.append({"deleteConditionalFormatRule": {"sheetId": sid, "index": 0}})
        rng = {"sheetId": sid, "startRowIndex": 0, "endRowIndex": end_row, "startColumnIndex": 0, "endColumnIndex": end_col}
        reqs.append({"unmergeCells": {"range": rng}})
        reqs.append({"setDataValidation": {"range": rng}})
        reqs.append({"repeatCell": {"range": rng, "cell": {"userEnteredFormat": {}}, "fields": "userEnteredFormat"}})
        return reqs

    def to_format_requests(self) -> list[dict[str, Any]]:
        reqs: list[dict[str, Any]] = []
        sid = self.sheet_id
        ncols = len(self.col_widths)
        nrows = len(self.rows)

        reqs.append({
            "updateSheetProperties": {
                "properties": {
                    "sheetId": sid,
                    "title": self.title,
                    "gridProperties": {
                        "rowCount": max(nrows + 30, 150),
                        "columnCount": max(ncols, 16),
                        "frozenRowCount": self.freeze_rows,
                    },
                },
                "fields": "title,gridProperties(rowCount,columnCount,frozenRowCount)",
            }
        })
        reqs.append({
            "repeatCell": {
                "range": {"sheetId": sid, "startRowIndex": 0, "endRowIndex": nrows, "startColumnIndex": 0, "endColumnIndex": ncols},
                "cell": {
                    "userEnteredFormat": {
                        "textFormat": {"fontFamily": "Arial", "fontSize": 10, "foregroundColor": C_DARK},
                        "verticalAlignment": "TOP",
                        "wrapStrategy": "WRAP",
                        "padding": {"top": 4, "bottom": 4, "left": 6, "right": 6},
                    }
                },
                "fields": "userEnteredFormat(textFormat,verticalAlignment,wrapStrategy,padding)",
            }
        })
        for ci, px in enumerate(self.col_widths):
            reqs.append({
                "updateDimensionProperties": {
                    "range": {"sheetId": sid, "dimension": "COLUMNS", "startIndex": ci, "endIndex": ci + 1},
                    "properties": {"pixelSize": px},
                    "fields": "pixelSize",
                }
            })

        dv_spans: list[tuple[int, int, int, str]] = []
        active_span: dict[int, tuple[int, int, str]] = {}

        def flush_spans() -> None:
            for ci, (sr, er, dk) in active_span.items():
                dv_spans.append((ci, sr, er, dk))
            active_span.clear()

        border_solid = {"style": "SOLID", "color": C_BORDER}
        all_borders = {"top": border_solid, "bottom": border_solid, "left": border_solid, "right": border_solid}

        data_zebra_idx = 0
        for ri, meta in enumerate(self.row_meta):
            kind = meta["kind"]
            if kind not in ("data", "sbs_data"):
                flush_spans()

            if kind == "banner":
                reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ncols}, "mergeType": "MERGE_ALL"}})
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ncols},
                        "cell": {"userEnteredFormat": {"backgroundColor": C_NAVY, "textFormat": {"fontFamily": "Arial", "fontSize": 13, "bold": True, "foregroundColor": C_WHITE}, "verticalAlignment": "MIDDLE"}},
                        "fields": "userEnteredFormat(backgroundColor,textFormat,verticalAlignment)",
                    }
                })
                reqs.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": ri, "endIndex": ri + 1}, "properties": {"pixelSize": 36}, "fields": "pixelSize"}})
            elif kind == "subtitle":
                reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ncols}, "mergeType": "MERGE_ALL"}})
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ncols},
                        "cell": {"userEnteredFormat": {"backgroundColor": C_SUB_BG, "textFormat": {"fontFamily": "Arial", "fontSize": 10, "italic": True, "foregroundColor": C_MUTED}, "verticalAlignment": "MIDDLE"}},
                        "fields": "userEnteredFormat(backgroundColor,textFormat,verticalAlignment)",
                    }
                })
            elif kind == "section":
                data_zebra_idx = 0
                reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ncols}, "mergeType": "MERGE_ALL"}})
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ncols},
                        "cell": {"userEnteredFormat": {"backgroundColor": C_SEC_BG, "textFormat": {"fontFamily": "Arial", "fontSize": 11, "bold": True, "foregroundColor": C_NAVY}, "verticalAlignment": "MIDDLE", "borders": {"top": {"style": "SOLID_MEDIUM", "color": C_NAVY}, "bottom": {"style": "SOLID", "color": C_NAVY}, "left": {"style": "SOLID", "color": C_NAVY}, "right": {"style": "SOLID", "color": C_NAVY}}}},
                        "fields": "userEnteredFormat(backgroundColor,textFormat,verticalAlignment,borders)",
                    }
                })
                reqs.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": ri, "endIndex": ri + 1}, "properties": {"pixelSize": 30}, "fields": "pixelSize"}})
            elif kind == "header":
                data_zebra_idx = 0
                for sc, ec in meta.get("merges", []):
                    reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": sc, "endColumnIndex": ec}, "mergeType": "MERGE_ALL"}})
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ncols},
                        "cell": {"userEnteredFormat": {"backgroundColor": C_NAVY, "textFormat": {"fontFamily": "Arial", "fontSize": 10, "bold": True, "foregroundColor": C_WHITE}, "horizontalAlignment": "CENTER", "verticalAlignment": "MIDDLE", "borders": {"top": {"style": "SOLID", "color": C_WHITE}, "bottom": {"style": "SOLID_MEDIUM", "color": C_ORANGE}, "left": {"style": "SOLID", "color": C_WHITE}, "right": {"style": "SOLID", "color": C_WHITE}}}},
                        "fields": "userEnteredFormat(backgroundColor,textFormat,horizontalAlignment,verticalAlignment,borders)",
                    }
                })
                reqs.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": ri, "endIndex": ri + 1}, "properties": {"pixelSize": 32}, "fields": "pixelSize"}})
            elif kind == "data":
                bg = C_ZEBRA if data_zebra_idx % 2 == 1 else C_WHITE
                data_zebra_idx += 1
                for sc, ec in meta.get("merges", []):
                    reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": sc, "endColumnIndex": ec}, "mergeType": "MERGE_ALL"}})
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ncols},
                        "cell": {"userEnteredFormat": {"backgroundColor": bg, "borders": all_borders}},
                        "fields": "userEnteredFormat(backgroundColor,borders)",
                    }
                })
                for cc in meta.get("center_cols", []):
                    reqs.append({
                        "repeatCell": {
                            "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": cc, "endColumnIndex": cc + 1},
                            "cell": {"userEnteredFormat": {"horizontalAlignment": "CENTER", "textFormat": {"bold": True}}},
                            "fields": "userEnteredFormat(horizontalAlignment,textFormat.bold)",
                        }
                    })
                self._apply_dropdowns_row(reqs, sid, ri, meta.get("dropdowns", {}), active_span, dv_spans)
            elif kind == "sbs_api_title":
                ec = meta["end_col"]
                reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ec}, "mergeType": "MERGE_ALL"}})
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": ec},
                        "cell": {"userEnteredFormat": {"backgroundColor": C_DARK_NAVY, "textFormat": {"fontFamily": "Arial", "fontSize": 11, "bold": True, "foregroundColor": C_WHITE}, "verticalAlignment": "MIDDLE", "borders": {"bottom": {"style": "SOLID_MEDIUM", "color": C_ORANGE}}}},
                        "fields": "userEnteredFormat(backgroundColor,textFormat,verticalAlignment,borders)",
                    }
                })
                reqs.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": ri, "endIndex": ri + 1}, "properties": {"pixelSize": 32}, "fields": "pixelSize"}})
            elif kind == "sbs_grp":
                re_c, rs_c, rend_c = meta["req_end"], meta["res_start"], meta["res_end"]
                reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": re_c}, "mergeType": "MERGE_ALL"}})
                reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": rs_c, "endColumnIndex": rend_c}, "mergeType": "MERGE_ALL"}})
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": re_c},
                        "cell": {"userEnteredFormat": {"backgroundColor": C_REQ_HDR, "textFormat": {"fontFamily": "Arial", "fontSize": 10, "bold": True, "foregroundColor": C_REQ_FG}, "horizontalAlignment": "LEFT", "verticalAlignment": "MIDDLE", "borders": all_borders}},
                        "fields": "userEnteredFormat(backgroundColor,textFormat,horizontalAlignment,verticalAlignment,borders)",
                    }
                })
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": rs_c, "endColumnIndex": rend_c},
                        "cell": {"userEnteredFormat": {"backgroundColor": C_RES_HDR, "textFormat": {"fontFamily": "Arial", "fontSize": 10, "bold": True, "foregroundColor": C_RES_FG}, "horizontalAlignment": "LEFT", "verticalAlignment": "MIDDLE", "borders": all_borders}},
                        "fields": "userEnteredFormat(backgroundColor,textFormat,horizontalAlignment,verticalAlignment,borders)",
                    }
                })
            elif kind == "sbs_hdr":
                data_zebra_idx = 0
                re_c, rs_c, rend_c = meta["req_end"], meta["res_start"], meta["res_end"]
                for s_col, e_col in [(0, re_c), (rs_c, rend_c)]:
                    reqs.append({
                        "repeatCell": {
                            "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": s_col, "endColumnIndex": e_col},
                            "cell": {"userEnteredFormat": {"backgroundColor": C_NAVY, "textFormat": {"fontFamily": "Arial", "fontSize": 10, "bold": True, "foregroundColor": C_WHITE}, "horizontalAlignment": "CENTER", "verticalAlignment": "MIDDLE", "borders": all_borders}},
                            "fields": "userEnteredFormat(backgroundColor,textFormat,horizontalAlignment,verticalAlignment,borders)",
                        }
                    })
                reqs.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": ri, "endIndex": ri + 1}, "properties": {"pixelSize": 30}, "fields": "pixelSize"}})
            elif kind == "sbs_data":
                bg = C_ZEBRA if data_zebra_idx % 2 == 1 else C_WHITE
                data_zebra_idx += 1
                re_c, rs_c, rend_c = meta["req_end"], meta["res_start"], meta["res_end"]
                if meta["has_left"]:
                    reqs.append({
                        "repeatCell": {
                            "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": re_c},
                            "cell": {"userEnteredFormat": {"backgroundColor": bg, "borders": all_borders}},
                            "fields": "userEnteredFormat(backgroundColor,borders)",
                        }
                    })
                    if self.rows[ri][0]:
                        reqs.append({"repeatCell": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": 0, "endColumnIndex": 1}, "cell": {"userEnteredFormat": {"textFormat": {"bold": True}}}, "fields": "userEnteredFormat.textFormat.bold"}})
                    if meta.get("json_left"):
                        jci = meta["req_json_idx"]
                        reqs.append({"repeatCell": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": jci, "endColumnIndex": jci + 1}, "cell": {"userEnteredFormat": {"wrapStrategy": "CLIP", "textFormat": {"fontFamily": "Courier New", "fontSize": 9}}}, "fields": "userEnteredFormat(wrapStrategy,textFormat)"}})
                if meta["has_right"]:
                    reqs.append({
                        "repeatCell": {
                            "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": rs_c, "endColumnIndex": rend_c},
                            "cell": {"userEnteredFormat": {"backgroundColor": bg, "borders": all_borders}},
                            "fields": "userEnteredFormat(backgroundColor,borders)",
                        }
                    })
                    if self.rows[ri][rs_c]:
                        reqs.append({"repeatCell": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": rs_c, "endColumnIndex": rs_c + 1}, "cell": {"userEnteredFormat": {"textFormat": {"bold": True}}}, "fields": "userEnteredFormat.textFormat.bold"}})
                    if meta.get("json_right"):
                        jri = meta["res_json_idx"]
                        reqs.append({"repeatCell": {"range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": jri, "endColumnIndex": jri + 1}, "cell": {"userEnteredFormat": {"wrapStrategy": "CLIP", "textFormat": {"fontFamily": "Courier New", "fontSize": 9}}}, "fields": "userEnteredFormat(wrapStrategy,textFormat)"}})

                self._apply_dropdowns_row(reqs, sid, ri, meta.get("dropdowns", {}), active_span, dv_spans)

        flush_spans()

        cond_rule_idx = 0
        for ci, sr, er, dkey in dv_spans:
            opts = DROPDOWN_SETS[dkey]
            grid_range = {"sheetId": sid, "startRowIndex": sr, "endRowIndex": er, "startColumnIndex": ci, "endColumnIndex": ci + 1}
            reqs.append({
                "setDataValidation": {
                    "range": grid_range,
                    "rule": {
                        "condition": {"type": "ONE_OF_LIST", "values": [{"userEnteredValue": o} for o in opts]},
                        "showCustomUi": True,
                        "strict": False,
                    },
                }
            })
            for opt in opts:
                if opt in STATUS_PALETTE:
                    sbg, sfg = STATUS_PALETTE[opt]
                    reqs.append({
                        "addConditionalFormatRule": {
                            "rule": {
                                "ranges": [grid_range],
                                "booleanRule": {
                                    "condition": {"type": "TEXT_EQ", "values": [{"userEnteredValue": opt}]},
                                    "format": {"backgroundColor": sbg, "textFormat": {"bold": True, "foregroundColor": sfg}},
                                },
                            },
                            "index": cond_rule_idx,
                        }
                    })
                    cond_rule_idx += 1

        if nrows > 2:
            reqs.append({"autoResizeDimensions": {"dimensions": {"sheetId": sid, "dimension": "ROWS", "startIndex": 2, "endIndex": nrows}}})
        return reqs

    def _apply_dropdowns_row(self, reqs: list[dict[str, Any]], sid: int, ri: int, dds: dict[int, str], active_span: dict[int, tuple[int, int, str]], dv_spans: list[tuple[int, int, int, str]]) -> None:
        for ci in list(active_span.keys()):
            if ci not in dds or active_span[ci][2] != dds[ci]:
                sr, er, dk = active_span.pop(ci)
                dv_spans.append((ci, sr, er, dk))
        for ci, dkey in dds.items():
            if ci in active_span:
                sr, _, dk = active_span[ci]
                active_span[ci] = (sr, ri + 1, dk)
            else:
                active_span[ci] = (ri, ri + 1, dkey)
            val = self.rows[ri][ci].strip()
            pal = STATUS_PALETTE.get(val)
            if pal:
                sbg, sfg = pal
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": ci, "endColumnIndex": ci + 1},
                        "cell": {"userEnteredFormat": {"backgroundColor": sbg, "horizontalAlignment": "CENTER", "textFormat": {"fontFamily": "Arial", "fontSize": 10, "bold": True, "foregroundColor": sfg}}},
                        "fields": "userEnteredFormat(backgroundColor,horizontalAlignment,textFormat)",
                    }
                })
            else:
                reqs.append({
                    "repeatCell": {
                        "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1, "startColumnIndex": ci, "endColumnIndex": ci + 1},
                        "cell": {"userEnteredFormat": {"horizontalAlignment": "CENTER", "textFormat": {"bold": True}}},
                        "fields": "userEnteredFormat(horizontalAlignment,textFormat.bold)",
                    }
                })

    @staticmethod
    def _col_letter(n: int) -> str:
        res = ""
        while n > 0:
            n, r = divmod(n - 1, 26)
            res = chr(65 + r) + res
        return res


def build_from_spec(spec: dict[str, Any]) -> list[SbsApiSheetBuilder]:
    builders: list[SbsApiSheetBuilder] = []
    for sh in spec.get("sheets", []):
        b = SbsApiSheetBuilder(
            title=sh["title"],
            sheet_id=int(sh["sheet_id"]),
            col_widths=sh.get("col_widths"),
            freeze_rows=int(sh.get("freeze_rows", 2)),
        )
        banner = sh.get("banner")
        if banner:
            b.add_banner(banner.get("title", ""), banner.get("subtitle", ""))
        for sec in sh.get("sections", []):
            heading = sec.get("heading", "")
            if heading:
                b.add_section(heading)
            kind = sec.get("kind", "sbs_apis")
            if kind == "matrix":
                merges = [tuple(m) for m in sec.get("merges", [])]
                b.add_table_header(sec["headers"], merges=merges)
                center_cols = sec.get("center_cols", [0])
                for row in sec.get("rows", []):
                    dds = {int(k): v for k, v in row.get("dropdowns", {}).items()} if isinstance(row, dict) else {}
                    vals = row["values"] if isinstance(row, dict) else row
                    b.add_data_row(vals, dropdowns=dds, center_cols=center_cols, merges=merges)
                b.add_spacer()
            elif kind == "sbs_apis":
                for api in sec.get("apis", []):
                    b.add_sbs_api(
                        api_title=api["api_title"],
                        req_rows=api.get("req_rows", []),
                        res_rows=api.get("res_rows", []),
                        req_json=api.get("req_json", ""),
                        res_json=api.get("res_json", ""),
                    )
        builders.append(b)
    return builders


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Side-by-Side API Spec batch files for Google Sheets.")
    parser.add_argument("--input", required=True, help="Path to JSON spec following templates/api_spec_sbs.md")
    parser.add_argument("--spreadsheet-id", default="", help="Google Spreadsheet ID (required when querying live info or --push)")
    parser.add_argument("--out-dir", required=True, help="Directory to write prep.json, preclean.json, ops.json, style.json")
    parser.add_argument("--push", action="store_true", help="Push generated JSONs sequentially via gsheets CLI")
    args = parser.parse_args()

    spec = json.loads(Path(args.input).read_text(encoding="utf-8"))
    builders = build_from_spec(spec)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    cond_counts: dict[int, int] = {}
    if args.spreadsheet_id:
        info_raw = subprocess.check_output(["gsheets", "readonly", "info", args.spreadsheet_id, "--json"], text=True)
        info_json = json.loads(info_raw)
        cond_counts = {
            int(s.get("properties", {}).get("sheetId") or 0): len(s.get("conditionalFormats", []))
            for s in info_json.get("sheets", [])
        }

    prep_reqs: list[dict[str, Any]] = []
    preclean_reqs: list[dict[str, Any]] = []
    clear_ops: list[dict[str, Any]] = []
    write_ops: list[dict[str, Any]] = []
    style_reqs: list[dict[str, Any]] = []

    for b in builders:
        prep_reqs.extend(b.to_grid_prep_requests())
        preclean_reqs.extend(b.to_preclean_requests(cond_counts.get(b.sheet_id, 0)))
        clear_ops.append(b.to_clear_op())
        write_ops.append(b.to_write_op())
        style_reqs.extend(b.to_format_requests())

    prep_path = out_dir / "prep.json"
    preclean_path = out_dir / "preclean.json"
    ops_path = out_dir / "ops.json"
    style_path = out_dir / "style.json"

    prep_path.write_text(json.dumps({"requests": prep_reqs}, ensure_ascii=False, indent=2), encoding="utf-8")
    preclean_path.write_text(json.dumps({"requests": preclean_reqs}, ensure_ascii=False, indent=2), encoding="utf-8")
    ops_path.write_text(json.dumps(clear_ops + write_ops, ensure_ascii=False, indent=2), encoding="utf-8")
    style_path.write_text(json.dumps({"requests": style_reqs}, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Generated: prep={len(prep_reqs)}, preclean={len(preclean_reqs)}, ops={len(clear_ops + write_ops)}, style={len(style_reqs)}")
    for b in builders:
        print(f" - {b.title} (id={b.sheet_id}): {len(b.rows)} rows x {len(b.col_widths)} cols")

    if args.push:
        if not args.spreadsheet_id:
            print("Error: --spreadsheet-id is required with --push", file=sys.stderr)
            return 1
        for cmd in [
            ["gsheets", "mutate", "raw-batch", args.spreadsheet_id, "-f", str(prep_path)],
            ["gsheets", "mutate", "raw-batch", args.spreadsheet_id, "-f", str(preclean_path)],
            ["gsheets", "mutate", "batch", args.spreadsheet_id, "-f", str(ops_path)],
            ["gsheets", "mutate", "raw-batch", args.spreadsheet_id, "-f", str(style_path)],
        ]:
            subprocess.check_call(cmd)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
