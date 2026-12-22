---
name: prd-writer
description: >-
  Kỹ năng viết, chuẩn hóa và xuất tài liệu PRD (Product Requirements Document) theo template `.md` trung lập thuộc `doc-writer` (`skill-ba`).
  CHỈ kích hoạt khi người dùng chỉ định dùng `doc-writer` / `prd-writer` cho dự án khác hoặc yêu cầu PRD trung lập theo mẫu `.md`; không dùng đè lên mẫu PRD doanh nghiệp hiện hữu trong `ba-senior`.
---

# KỸ NĂNG VIẾT TÀI LIỆU PRD CHUẨN (`prd-writer`)

> **Thuộc bộ kỹ năng**: `skill-ba`  
> **Template cấu trúc `.md`**: [`../templates/prd-template.md`](../templates/prd-template.md)  
> **Template OpenXML gốc khi xuất Word**: [`../../ba-senior/templates/prd_new.docx`](../../ba-senior/templates/prd_new.docx)  
> **Thư mục lưu file bàn giao**: `thuyttdoc/doc/`  
> **Công cụ kiểm định bắt buộc**: `python3 .agent/scripts/audit_deliverable.py <file>`

---

## 1. QUY TẮC CÔ LẬP & CHUẨN FORMAT BẮT BUỘC

1. **Phạm vi kích hoạt & Chế độ chỉnh sửa (Global Rules 24 & 25)**:
   - *Tách biệt phạm vi*: Chỉ dùng skill này khi người dùng **chỉ định dùng `doc-writer`** hoặc viết PRD cho **dự án khác / trung lập thương hiệu**. Nếu cần giống template cũ có doanh nghiệp hiện hữu, dùng trực tiếp `../../ba-senior/SKILL.md` và `../../ba-senior/templates/prd_new.docx`.
   - *Chỉ sửa nội dung*: Giữ nguyên 100% layout, CSS, style XML gốc của file hiện có.
   - *Chỉ sửa format/layout*: Giữ nguyên 100% nội dung câu chữ, không thêm/bớt/viết lại nghiệp vụ.
   - *Tạo mới PRD*: Dựa trên cấu trúc `../templates/prd-template.md`; nếu cần xuất `.docx` bằng vỏ OpenXML từ `../../ba-senior/templates/prd_new.docx` cho dự án khác thì **bắt buộc thay mới hoặc gỡ bỏ logo/tên doanh nghiệp cũ ở trang bìa/header/footer** sang thông tin của dự án được chỉ định, không để lẫn thương hiệu.
2. **Typography & Bố cục trang (Global Rules 19 & 21)**:
   - Khổ trang PRD chuẩn: **A4 Landscape** (`16838 × 11906 dxa`, lề `1080 dxa`), vùng nội dung rộng `14668 dxa`.
   - Font duy nhất: **`Times New Roman`**, **`line-spacing 1.15`**.
   - Cỡ chữ: Detail / nội dung bảng / Mục lục **`13pt`**; Tiêu đề cấp 1 (`PART`) **`16pt Bold`**; Tiêu đề cấp 2 **`15pt Bold`**; Tiêu đề cấp 3 **`14pt Bold`**.
   - Toàn bộ bảng có `tblW` cố định vừa sườn trang (`<= 14668 dxa` hoặc `100%`), không tràn viền.
3. **Quy chuẩn mã & Sạch văn phong (Global Rules 23 & 27)**:
   - Business Rules: chỉ dùng **`BR-01`, `BR-02`...** (không gắn tiền tố; **reset từ `BR-01`** cho mỗi chức năng `FR` / bảng quy tắc nghiệp vụ mới).
   - **Xóa sạch phần meta template** khi xuất bản chính thức: xóa dòng hướng dẫn mẫu, ví dụ minh họa mẫu và toàn bộ `PART D — TEMPLATE META & USAGE`.
   - Không để sót câu chữ mang tính AI, nhãn kiểm chứng nội bộ hay tên tài liệu thô vào nội dung bàn giao.

---

## 2. CẤU TRÚC CHUẨN CỦA TÀI LIỆU PRD (THEO `prd_new.docx`)

Tài liệu PRD chuẩn gồm **Trang bìa + Revision History + Mục lục + 3 Phần nội dung (`PART A`, `PART B`, `PART C`)**:

1. **Trang bìa & Metadata**:
   - Tên dự án/sản phẩm, Tiêu đề `PRD – Product Requirements Document`, Logo nhúng, Bảng Mã hiệu & Phiên bản.
   - **Revision History**: `Date | Version | Author | Reviewer | Approver | Change Description` *(Version bìa phải khớp version mới nhất trong bảng này)*.
   - **Mục lục (TOC)**: Cập nhật đúng số trang thực trước khi phát hành.
2. **`PART A — BUSINESS CONTEXT & RATIONALE`**:
   - **Mục 1 — `EXECUTIVE SUMMARY – TỔNG QUAN SẢN PHẨM`**: Bảng 2 cột gồm đủ 9 dòng (`Product/Project Name`, `PO/Sponsor`, `Description`, `Business Need`, `Expected Outcomes`, `Target Users/Customers`, `In-scope / High-level Scope`, `Out of Scope`, `Impact if Not Done`).
   - **Mục 2 — `GOALS & SUCCESS METRICS – MỤC TIÊU SẢN PHẨM/DỰ ÁN`**:
     - `2.1 Mục tiêu cụ thể (đo được)`: `ID | Goal Type (Business Goal / Product Goal) | Goals | Success Metrics/KPI | Baseline | Timeframe`.
     - `2.2 Thuật ngữ, từ ngữ viết tắt`: `ID | Thuật ngữ | Mô tả`.
3. **`PART B — USERS, SCOPE & REQUIREMENTS`**:
   - **Mục 3 — `PERSONAS`**: `Persona | Description | Business Goals | Pain Points | Key Activities | Frequency`.
   - **Mục 4 — `SCOPES`**: `In-scope / High-level Scope | Out of Scope | Tích hợp với các hệ thống khác | Đơn vị chủ trì / phối hợp`.
   - **Mục 5 — `BUSINESS PROCESS`**:
     - `5.1 Workflow`: Sơ đồ tổng quan (BPMN nền trắng lưu `thuyttdoc/pic-ba/`, xem `diagram-drawer`).
     - `5.2 Mô tả các bước`: `ID (S-01...) | Step Name | Actor | Hành động/Mô tả thao tác | Kết quả`.
   - **Mục 6 — `USER STORIES & ACCEPTANCE CRITERIA`**:
     - `6.0 Quy ước ID — AC ID Convention`: Bắt buộc định dạng **`AC-{US}.{Scenario}.{Case}`** kèm nhãn trạng thái (`✅ Happy Path`, `❌ Negative/Lỗi`, `⚠️ Edge Case`).
     - `6.1 Primary user stories`: `ID (US01...) | Priority (MoSCoW) | As a... | I want to... | So that... | AC liên quan`.
     - `6.2 Acceptance Criteria`: Bảng Given-When-Then cho từng `AC-xx.y.zz`.
   - **Mục 7 — `FEATURE CATALOGUE – DANH SÁCH CHỨC NĂNG`**:
     - `7.1 Sơ đồ tổng quan`
     - `7.2 Feature & Requirement Traceability`: `Trạng thái (🆕 MỚI / 🔄 UPDATE / ✅ GIỮ) | FR | US liên quan | Feature | Mô tả | Ghi chú`
     - `7.3 Ma trận phân quyền` *(phối hợp skill `role-permission`)*: `Feature | Các Role...`
   - **Mục 8 — `FEATURE DETAIL - ĐẶC TẢ CHỨC NĂNG CHI TIẾT`**:
     - Mỗi chức năng `8.x FRxx — <Tên chức năng>` gồm:
       - Bảng tổng quan: `Description | Actor | Trigger | Pre-Conditions | Post-Conditions`
       - `8.x.1 Business Rules`: Bảng `BR ID | Mô tả` (reset từ `BR-01`)
       - `8.x.2 Business Workflow / Activity Flow`
       - `8.x.3 Các bước thực hiện`: `ID | Activity (Mô tả hoạt động) | Đầu ra (Output) | Actor`
       - `8.x.4 UI / Field Spec`: Link thiết kế + bảng `Tên field | Bắt buộc | Kiểu | Mô tả chi tiết`
       - *(Nếu có API mới/thay đổi, đính kèm đặc tả theo skill `api-spec`)*.
   - **Mục 9 — `NON-FUNCTIONAL REQUIREMENTS`**: `NFR ID | Danh mục | Yêu cầu | Cách đo` (Performance, Uptime, Data Integrity, SLA, Security, Scalability, UX, Idempotency).
   - **Mục 10 — `ARTIFACT REFERENCE`**: `Loại Artifact | Mô tả | Link/Vị trí lưu trữ`.
4. **`PART C — GOVERNANCE`**:
   - **Mục 11 — `DEFINITION OF DONE – TIÊU CHÍ NGHIỆM THU`**: `# | Tiêu chí | Owner | Kết quả (☐)`.
   - **Mục 12 — Phê duyệt PO (PO Approval)**: Ký duyệt trước khi chuyển sang bước Design/Dev.

---

## 3. QUY TRÌNH THỰC THI 5 BƯỚC & CỔNG KIỂM ĐỊNH

1. **Bước 1 — Khảo sát & Chốt nội dung**: Rà soát input nghiệp vụ; nếu còn mơ hồ chạy `product-discovery`, nếu cần chi tiết API/phân quyền dùng `api-spec` và `role-permission`.
2. **Bước 2 — Dựng khung theo `../templates/prd-template.md`**: Điền đầy đủ `PART A → PART C`, đánh dấu `N/A` kèm lý do nếu mục nào không áp dụng.
3. **Bước 3 — Nhúng sơ đồ & Chuẩn hóa Word**:
   - Vẽ sơ đồ nền trắng bằng `diagram-drawer` (lưu `thuyttdoc/pic-ba/`).
   - Khi xuất file bàn giao vào `thuyttdoc/doc/`, nếu dùng vỏ OpenXML A4 Landscape từ `../../ba-senior/templates/prd_new.docx`, phải thay mới hoặc gỡ bỏ logo/nhận diện doanh nghiệp cũ trên trang bìa/header/footer theo đúng dự án được chỉ định, **xóa `PART D` và ví dụ mẫu**, giữ nguyên margins/font `Times New Roman`.
4. **Bước 4 — Tự kiểm tra nội dung**:
   - Khớp 100% truy vết `Goal → US → AC → FR → BR → NFR`.
   - Kiểm tra tất cả `BR-01, BR-02...` đã reset đúng cho từng bảng `8.x.1`.
5. **Bước 5 — Chốt chặn kiểm định (BẮT BUỘC)**:
   ```bash
   python3 .agent/scripts/audit_deliverable.py thuyttdoc/doc/<ten_file_prd>.docx
   ```
   Sửa hết mọi `ERROR` và `WARNING` quan trọng trước khi báo hoàn thành.
