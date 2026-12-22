---
name: brd-writer
description: >-
  Kỹ năng viết, chuẩn hóa và xuất tài liệu BRD (Business Requirements Document) theo template `.md` trung lập thuộc `doc-writer` (`skill-ba`).
  CHỈ kích hoạt khi người dùng chỉ định dùng `doc-writer` / `brd-writer` cho dự án khác hoặc yêu cầu BRD theo mẫu `.md` tách biệt; không thay thế template doanh nghiệp hiện hữu trong `ba-senior`.
---

# KỸ NĂNG VIẾT TÀI LIỆU BRD CHUẨN (`brd-writer`)

> **Thuộc bộ kỹ năng**: `skill-ba`  
> **Template `.md` chuẩn**: [`../templates/brd-template.md`](../templates/brd-template.md)  
> **Bổ trợ Traceability (khi cần Audit ID)**: [`../../ba-it/templates/brd_prd_agent_ready.md`](../../ba-it/templates/brd_prd_agent_ready.md)  
> **Thư mục lưu file bàn giao**: `thuyttdoc/doc/` (định dạng `.doc` HTML-based mở chuẩn trên MS Word)  
> **Thư mục lưu sơ đồ BPMN**: `thuyttdoc/pic-ba/`  
> **Công cụ kiểm định bắt buộc**: `python3 .agent/scripts/audit_deliverable.py <file>`

---

## 1. QUY TẮC CÔ LẬP & CHUẨN FORMAT BẮT BUỘC

1. **Phạm vi kích hoạt & Chế độ chỉnh sửa (Global Rules 24 & 25)**:
   - *Tách biệt phạm vi*: Chỉ dùng skill này khi người dùng **chỉ định dùng `doc-writer`** hoặc viết BRD cho **dự án khác / trung lập thương hiệu**. Nếu cần viết cho doanh nghiệp hiện hữu theo mẫu cũ có logo/nhận diện sẵn có, ưu tiên ngữ cảnh và nhận diện từ luồng hiện hữu (`../../ba-senior/`), không lẫn lộn hai luồng.
   - *Chỉ sửa nội dung*: Giữ nguyên 100% CSS, layout, cấu trúc bảng hiện có của file `.doc`. Dùng Python đọc/ghi UTF-8 theo dòng để tránh làm hỏng chuỗi `base64`.
   - *Chỉ sửa format/layout*: Giữ nguyên 100% câu chữ nghiệp vụ.
   - *Tạo mới BRD*: Copy nguyên vẹn HTML shell từ [`../templates/brd-template.md`](../templates/brd-template.md), **không tự chế CSS từ trí nhớ** (không dùng Arial hay font-size `12pt` kiểu cũ), và chỉ điền logo/thông tin của dự án được chỉ định.
2. **Typography & Trang in (Global Rules 19 & 21)**:
   - Khổ **A4 Portrait** (`21.0cm × 29.7cm`, lề `2.0cm`), bọc toàn bộ thân tài liệu trong `<div class="Section1">` kèm footer đánh số trang `PAGE / NUMPAGES`.
   - Font duy nhất: **`Times New Roman`**, **`line-height: 1.15`**.
   - Cỡ chữ: Detail / nội dung bảng / `li` / `p` / TOC **`13pt`**; `h1` **`16pt Bold`**; `h2` **`15pt Bold`**; `h3` **`14pt Bold`**.
   - Page break: `.toc-title`, `h1`, và các `h2` phân hệ lớn tự động xuống trang mới (`page-break-before: always; mso-page-break-before: always`). Không đặt thêm thẻ ngắt trang ngay trước `<h1>`/`<h2>`.
   - Bảng biểu: `table-layout: fixed; width: 100%;` và đơn vị **`%` width** trên `<th>` (tổng = **100%**, cột mô tả chi tiết chiếm tỷ lệ lớn nhất 40–73%).
3. **Sơ đồ, Business Rules & Văn phong (Global Rules 16, 23, 27)**:
   - Sơ đồ tổng quan dùng chuẩn **BPMN nền trắng** (`diagram-drawer`), nhúng `base64 Data URI` ngay dưới heading (không đặt bullet/text trước ảnh).
   - Business Rules: viết dạng **bảng 3 cột** (`Mã Rule | Tên Quy tắc | Nội dung quy tắc chi tiết & Logic hệ thống`), chỉ dùng mã **`BR-01`, `BR-02`...** (không gắn tiền tố module như `CART-BR-01`; **reset lại từ `BR-01`** cho mỗi tính năng/luồng mới).
   - Sạch văn phong AI & nội bộ: không để sót nhãn nháp hay chữ `"X"` chưa thay thế ở TOC.

---

## 2. CẤU TRÚC CHUẨN CỦA TÀI LIỆU BRD (MỤC A → E)

1. **Trang bìa**:
   - **Bảng 1**: Logo nhúng `base64` (`width="110" height="39"`) | Tiêu đề `BRD – BUSINESS REQUIREMENTS DOCUMENT`; dòng 2 ghi `Mã hiệu | Phiên bản | Ngày`.
   - **Bảng 2** (cách Bảng 1 `2cm`): **Revision History** (`Date | Version | Author | Reviewer | Approver | Change Description`).
2. **Mục lục (`MỤC LỤC`)**: Level 1 Bold sát lề, Level 2 thụt `0.75cm`, Level 3 thụt `1.5cm`, tab-stop phải `16.8cm`, điền số trang thực.
3. **`A. GIỚI THIỆU`**:
   - `1. Mục đích tài liệu`
   - `2. Thông tin chung & Phạm vi (AS-IS vs TO-BE)` (`5% | 22% | 73%`)
   - `3. Thuật ngữ và viết tắt` (`5% | 14% | 26% | 55%`)
4. **`B. TỔNG QUAN LUỒNG NGHIỆP VỤ & PHÂN QUYỀN`**:
   - `1. Sơ đồ luồng nghiệp vụ tổng quan (BPMN)`
   - `2. Danh sách các chức năng (Functional List)` (`5% | 25% | 15% | 55%`)
   - `3. Ma trận phân quyền (Permission Matrix)` *(phối hợp skill `role-permission`)*
5. **`C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG CHỨC NĂNG & GIAO DIỆN`**:
   - Mỗi luồng / nhóm chức năng (`<h2>`) gồm:
     - `1. Business Workflow / Quy trình tương tác`
     - `2. Quy tắc nghiệp vụ (Business Rules)`: Bảng 3 cột `BR-01, BR-02...` (reset theo từng luồng)
     - `3. Mô tả Giao diện & Ràng buộc Trường (Screen Fields & Validation)`: Bảng `Tên trường/Phần tử | Kiểu hiển thị | Bắt buộc | Hành vi / Ràng buộc / Logic hệ thống`
     - `4. Các trường hợp lỗi & Thông báo hiển thị (Error Messages)`: Bảng `STT | Tình huống lỗi | Thông báo hiển thị chính xác | Hành vi giao diện & Xử lý hệ thống`
     - *(Nếu có API tích hợp, bổ sung theo chuẩn `api-spec` — đủ Input/Output + JSON Payload mẫu).*
6. **`D. YÊU CẦU PHI CHỨC NĂNG & KỊCH BẢN NGOẠI LỆ`**:
   - `1. Yêu cầu phi chức năng` (Hiệu năng, Bảo mật & An toàn thông tin, Trải nghiệm người dùng & Responsive)
   - `2. Kịch bản kiểm thử ngoại lệ (Edge Cases)`: Bảng `Mã | Kịch bản Ngoại lệ | Kết quả mong đợi`
7. **`E. PHỤ LỤC & TÀI LIỆU THAM KHẢO`** + **Footer đánh số trang Word (`Trang X / Y | Mã hiệu · Version`)**.

---

## 3. QUY TRÌNH THỰC THI 5 BƯỚC & CỔNG KIỂM ĐỊNH

1. **Bước 1 — Chốt bài toán kinh doanh & phạm vi**: Rà soát pain points, mục tiêu, stakeholder và hiện trạng AS-IS vs TO-BE (dùng `product-discovery` nếu yêu cầu còn mơ hồ).
2. **Bước 2 — Vẽ sơ đồ nghiệp vụ**: Tạo sơ đồ BPMN nền trắng bằng `diagram-drawer` (`thuyttdoc/pic-ba/`), xuất PNG `1600px`.
3. **Bước 3 — Lắp ráp tài liệu từ `../templates/brd-template.md`**: Copy HTML shell chuẩn, nhúng logo & sơ đồ dạng `base64`, điền nội dung Mục `A → E`, đảm bảo toàn bộ bảng `% width` có tổng = `100%` và mọi `BR` đánh mã `BR-01, BR-02...` không tiền tố.
4. **Bước 4 — Render PDF & cập nhật số trang TOC thực tế**: Render bản A4 dò số trang thật của từng mục và cập nhật vào TOC.
5. **Bước 5 — Chốt chặn kiểm định (BẮT BUỘC)**:
   ```bash
   python3 .agent/scripts/audit_deliverable.py thuyttdoc/doc/<ten_file_brd>.doc
   ```
   Khắc phục hết 100% `ERROR` trước khi bàn giao.
