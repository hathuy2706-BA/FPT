---
name: doc-writer
description: >-
  Bộ skill điều phối viết, chuẩn hóa và xuất tài liệu đặc tả BA (PRD, URD, BRD) theo đúng template chuẩn `.md`, vỏ Word gốc và bộ rule chất lượng (`skill-ba`).
  Tự động kích hoạt khi người dùng yêu cầu: viết PRD, viết URD, viết BRD, chuẩn hóa layout tài liệu nghiệp vụ, chuyển đặc tả sang `.doc`/`.docx` chuẩn, hoặc áp dụng template `.md` của BA.
---

# KỸ NĂNG VIẾT TÀI LIỆU NGHIỆP VỤ BA (`doc-writer`)

> **Thuộc bộ kỹ năng**: `skill-ba`  
> **Thư mục bàn giao tài liệu**: `thuyttdoc/doc/`  
> **Thư mục lưu sơ đồ BPMN**: `thuyttdoc/pic-ba/`  
> **Công cụ kiểm định bắt buộc**: `python3 .agent/scripts/audit_deliverable.py <file>`

---

## 1. CẤU TRÚC THƯ MỤC `doc-writer`

```
doc-writer/
├── SKILL.md                      # Cổng điều phối chọn loại tài liệu & bộ rule chung
├── prd-writer/
│   └── SKILL.md                  # Hướng dẫn viết & xuất PRD (Product Requirements Document)
├── urd-writer/
│   └── SKILL.md                  # Hướng dẫn viết & xuất URD (User Requirements Document)
├── brd-writer/
│   └── SKILL.md                  # Hướng dẫn viết & xuất BRD (Business Requirements Document)
└── templates/
    ├── prd-template.md           # Template cấu trúc chuẩn PRD (khớp vỏ prd_new.docx)
    ├── urd-template.md           # Template cấu trúc & HTML-Word CSS chuẩn URD
    └── brd-template.md           # Template cấu trúc & HTML-Word CSS chuẩn BRD
```

---

## 2. MA TRẬN CHỌN ĐÚNG SKILL & TEMPLATE THEO LOẠI TÀI LIỆU

| Loại tài liệu | Khi nào dùng | Skill chuyên biệt | Template `.md` chuẩn | Định dạng & Khổ trang xuất |
| :--- | :--- | :--- | :--- | :--- |
| **PRD** *(Product Requirements Document)* | Đặc tả tầm nhìn sản phẩm, mục tiêu KPI, Persona, Scope, User Story + AC (`AC-{US}.{Scenario}.{Case}`), Feature Traceability, Feature Detail (`FRxx`), DoD & PO Approval | [`prd-writer/SKILL.md`](prd-writer/SKILL.md) | [`templates/prd-template.md`](templates/prd-template.md) *(phối hợp vỏ [`../ba-senior/templates/prd_new.docx`](../ba-senior/templates/prd_new.docx))* | `.docx` / `.doc` **A4 Landscape** |
| **URD** *(User Requirements Document)* | Đặc tả chi tiết luồng nghiệp vụ & hành vi người dùng cuối: AS-IS vs TO-BE, BPMN tổng quan, Ma trận phân quyền, Use Case từng bước (`B1..Bn`, `Alt`), BR, UI Field Spec, Edge Cases & Bảng mã lỗi | [`urd-writer/SKILL.md`](urd-writer/SKILL.md) | [`templates/urd-template.md`](templates/urd-template.md) *(đồng bộ chuẩn [`../ba-senior/templates/urd-template.md`](../ba-senior/templates/urd-template.md))* | `.doc` HTML-Word **A4 Portrait** |
| **BRD** *(Business Requirements Document)* | Đặc tả bài toán kinh doanh, mục tiêu chuyển đổi, danh sách chức năng, phân quyền, đặc tả từng luồng chức năng & giao diện, Business Rules, thông báo lỗi & NFR | [`brd-writer/SKILL.md`](brd-writer/SKILL.md) | [`templates/brd-template.md`](templates/brd-template.md) *(bổ trợ traceability: [`../ba-it/templates/brd_prd_agent_ready.md`](../ba-it/templates/brd_prd_agent_ready.md))* | `.doc` HTML-Word **A4 Portrait** |

---

## 3. BỘ RULE CHẤT LƯỢNG DÙNG CHUNG BẮT BUỘC

1. **Chế độ cô lập sửa tài liệu**:
   - *Chỉ sửa nội dung*: Giữ nguyên 100% layout, CSS, cấu trúc XML/bảng gốc của file đang sửa.
   - *Chỉ sửa format/layout*: Giữ nguyên 100% nội dung câu chữ nghiệp vụ.
   - *Tạo mới từ template*: Đọc đúng skill + template `.md` tương ứng (và vỏ OpenXML gốc với PRD), không tự chế CSS/layout từ trí nhớ.
2. **Typography & Bố cục trang**:
   - Font duy nhất: **`Times New Roman`**, **`line-spacing 1.15`**.
   - Cỡ chữ: Detail / nội dung bảng / danh sách / Mục lục **`13pt`**; Tiêu đề cấp 1 **`16pt Bold`**; Tiêu đề cấp 2 **`15pt Bold`**; Tiêu đề cấp 3 **`14pt Bold`**.
   - Toàn bộ bảng biểu dùng độ rộng cố định vừa sườn trang (`width: 100%; table-layout: fixed;` với HTML `.doc`, hoặc `<= 14668 dxa` với PRD `.docx`), không tràn viền.
   - Cập nhật **số trang thực** vào Mục lục (TOC) sau khi render, không để `"X"` hoặc `"—"` ở bản phát hành.
3. **Quy chuẩn mã, sơ đồ & văn phong**:
   - **Business Rules**: chỉ dùng **`BR-01`, `BR-02`...** (không gắn tiền tố; **reset từ `BR-01`** cho mỗi luồng/chức năng mới).
   - **Sơ đồ nghiệp vụ**: vẽ chuẩn **BPMN nền trắng** bằng `diagram-drawer`, lưu ảnh nguồn vào `thuyttdoc/pic-ba/`, đặt ngay dưới tiêu đề mục tương ứng (không đặt text/bullet trước ảnh).
   - **Sạch văn phong (Anti-AI-Tone)**: xóa sạch phần meta/ví dụ hướng dẫn của template, không để sót câu chữ máy móc hay ghi chú nội bộ trong bản bàn giao.
4. **Phối hợp module chuyên sâu trong `skill-ba`**:
   - Khai thác yêu cầu còn mơ hồ: chạy `../product-discovery/SKILL.md`.
   - Đặc tả phân quyền (`Role × Permission`, `Data Scope`, `SoD`): dùng `../role-permission/SKILL.md`.
   - Đặc tả API (`Method`, `Endpoint`, `Input/Output`, `JSON Payload` mẫu, `RFC 9457`): dùng `../api-spec/SKILL.md`.
   - Viết User Story chuẩn INVEST / Gherkin: dùng `../user-story-ac-writer/SKILL.md`.

---

## 4. CHỐT CHẶN KIỂM ĐỊNH TRƯỚC KHI BÀN GIAO (BẮT BUỘC)

Mọi file `.doc` hoặc `.docx` xuất ra `thuyttdoc/doc/` từ `doc-writer` **bắt buộc** phải vượt qua kiểm định với **0 ERROR**:

```bash
python3 .agent/scripts/audit_deliverable.py thuyttdoc/doc/<ten_file>.doc
```
