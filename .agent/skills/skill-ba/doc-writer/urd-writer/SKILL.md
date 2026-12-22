---
name: urd-writer
description: >-
  Kỹ năng viết, chuẩn hóa và xuất tài liệu URD (User Requirements Document) theo template `.md` trung lập thuộc `doc-writer` (`skill-ba`).
  CHỈ kích hoạt khi người dùng chỉ định dùng `doc-writer` / `urd-writer` cho dự án khác hoặc yêu cầu URD theo mẫu `.md` tách biệt; không thay thế template doanh nghiệp hiện hữu trong `ba-senior`.
---

# KỸ NĂNG VIẾT TÀI LIỆU URD CHUẨN (`urd-writer`)

> **Thuộc bộ kỹ năng**: `skill-ba`  
> **Template `.md` chuẩn**: [`../templates/urd-template.md`](../templates/urd-template.md) *(đồng bộ layout/CSS chuẩn từ [`../../ba-senior/templates/urd-template.md`](../../ba-senior/templates/urd-template.md))*  
> **Thư mục lưu file bàn giao**: `thuyttdoc/doc/` (định dạng `.doc` HTML-based mở chuẩn trên MS Word)  
> **Thư mục lưu sơ đồ BPMN**: `thuyttdoc/pic-ba/`  
> **Công cụ kiểm định bắt buộc**: `python3 .agent/scripts/audit_deliverable.py <file>`

---

## 1. QUY TẮC CÔ LẬP & CHUẨN FORMAT BẮT BUỘC

1. **Phạm vi kích hoạt & Chế độ chỉnh sửa (Global Rules 24 & 25)**:
   - *Tách biệt phạm vi*: Chỉ dùng skill này khi người dùng **chỉ định dùng `doc-writer`** hoặc viết URD cho **dự án khác / trung lập thương hiệu**. Nếu cần giống template cũ có logo/doanh nghiệp hiện hữu, dùng trực tiếp `../../ba-senior/SKILL.md` và `../../ba-senior/templates/urd-template.md` (`urd.docx`).
   - *Chỉ sửa nội dung*: Giữ nguyên 100% CSS, layout, cấu trúc bảng hiện có của file `.doc`. Dùng Python đọc/ghi UTF-8 theo dòng (`split('\n')`) thay vì chỉnh sửa text mù để tránh làm hỏng chuỗi `base64`.
   - *Chỉ sửa format/layout*: Giữ nguyên 100% câu chữ nghiệp vụ.
   - *Tạo mới URD*: Copy nguyên vẹn HTML shell từ [`../templates/urd-template.md`](../templates/urd-template.md), **không tự chế CSS từ trí nhớ** và chỉ chèn logo/thông tin của dự án được chỉ định (không tự ý lấy logo doanh nghiệp cũ).
2. **Typography & Trang in (Global Rules 19 & 21)**:
   - Khổ **A4 Portrait** (`21.0cm × 29.7cm`, lề `2.0cm` đều 4 phía), bọc toàn bộ thân tài liệu trong `<div class="Section1">` kèm `@page Section1 { mso-footer: f1; }` để đánh số trang `PAGE / NUMPAGES`.
   - Font duy nhất: **`Times New Roman`**, **`line-height: 1.15`**.
   - Cỡ chữ: Detail / nội dung bảng / `li` / `p` / TOC **`13pt`**; `h1` **`16pt Bold`**; `h2` **`15pt Bold`**; `h3` **`14pt Bold`**.
   - Page break: `h1`, `h2` và `.toc-title` tự động xuống trang mới (`page-break-before: always; mso-page-break-before: always`). **Không** chèn thêm `<div style="page-break-before:always">` ngay trước `<h1>`/`<h2>` (tránh tạo trang trắng thừa). Dùng inline `style="page-break-before: always; mso-page-break-before: always;"` khi cần ngắt trang thủ công (Word bỏ qua CSS class).
   - Bảng biểu: Dùng `table-layout: fixed; width: 100%;` và đơn vị **`%` width** trên `<th>` (tổng = **100%**, cột chi tiết/mô tả chiếm tỷ lệ lớn nhất 40–73%).
3. **Sơ đồ & Business Rules (Global Rules 16, 23, 27)**:
   - Sơ đồ tổng quan dùng chuẩn **BPMN nền trắng** (`diagram-drawer`), xuất PNG (`rsvg-convert -w 1600`), nhúng dạng `base64 Data URI` với `width="605" height="..."` và `style="width:16.0cm; height:auto; border:none; padding:0; mso-width-source:userset; mso-height-source:userset;"`. **Không** đặt text/bullet trước thẻ `<img>`; đặt khối giải thích cách đọc và nguyên tắc vận hành **sau** ảnh.
   - Business Rules viết dạng **bảng 3 cột** (`Mã | Tên quy tắc | Nội dung & Logic hệ thống`), chỉ dùng mã **`BR-01`, `BR-02`...** (không tiền tố, **reset từ `BR-01`** cho mỗi luồng/bảng mới).
   - **Mục lục (TOC)**: Phải điền số trang thực sau khi render PDF/Word (không để `"X"` hay `"—"` ở bản phát hành).

---

## 2. CẤU TRÚC CHUẨN CỦA TÀI LIỆU URD (MỤC A → F)

1. **Trang bìa**:
   - **Bảng 1**: Logo nhúng `base64` (`width="110" height="39"`) | Tiêu đề `URD – USER REQUIREMENTS DOCUMENT`; dòng 2 ghi `Mã hiệu | Phiên bản | Ngày`.
   - **Bảng 2** (cách Bảng 1 `2cm`): **Revision History** (`Date | Version | Author | Reviewer | Approver | Change Description`). Phiên bản Bảng 1 phải khớp Bảng 2.
2. **Mục lục (`MỤC LỤC`)**: Level 1 Bold sát lề, Level 2 thụt `0.75cm`, Level 3 thụt `1.5cm`, tab-stop phải `16.8cm`.
3. **`A. GIỚI THIỆU`**:
   - `1. Mục đích tài liệu`
   - `2. Thông tin chung & Hiện trạng (AS-IS vs TO-BE)` (bảng 3 cột: `5% | 22% | 73%`)
   - `3. Thuật ngữ và viết tắt` (bảng 4 cột: `5% | 14% | 26% | 55%`)
4. **`B. TỔNG QUAN HỆ THỐNG & PHẠM VI`**:
   - `1. Sơ đồ luồng nghiệp vụ tổng quan (BPMN)` (ảnh ngay dưới tiêu đề → hộp cách đọc sơ đồ → nguyên tắc vận hành xuyên suốt)
   - `2. Phân loại nhóm luồng & sơ đồ luồng chính`
   - `3. Danh sách chức năng & Ma trận phân quyền` (cách nhau bằng khoảng đệm `18px`; phối hợp skill `role-permission`)
   - `4. Đặc tả giao diện dùng chung & trạng thái hệ thống`
5. **`C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG NGHIỆP VỤ`**:
   - Mỗi luồng là một `<h2>` tự chứa (xuống trang mới) gồm **4 phần cố định**:
     - `x.1 Đặc tả chi tiết (Quy trình từng bước)`: bảng `usecase-table` (Tác nhân, Điều kiện bắt đầu, Luồng xử lý chính B1..Bn, Điều kiện kết thúc, Luồng thay thế / Ngoại lệ Alt 1..Alt n) + kịch bản đặc thù nếu có.
     - `x.2 Quy tắc nghiệp vụ`: bảng 3 cột `BR-01, BR-02...` (không dùng alert-box).
     - `x.3 Đặc tả giao diện & ràng buộc trường`: bảng 4 cột (`20% | 16% | 8% | 56%`).
     - `x.4 Edge cases & Bảng mã lỗi`: bảng 4 cột (`16% | 26% | 36% | 22%`), dùng `.error-inline` cho message lỗi cụ thể và `.success-inline` cho message thành công.
6. **`D. TRƯỜNG HỢP LỖI & THÔNG BÁO HỆ THỐNG`**:
   - `1. Nguyên tắc hiển thị lỗi & retry`
   - `2. Trạng thái lỗi dùng chung`
   - `3. Bảng mã lỗi dùng chung` (`15% | 18% | 25% | 28% | 14%`)
7. **`E. YÊU CẦU PHI CHỨC NĂNG`**: Hiệu năng, Bảo mật & An toàn thông tin, UI/UX & Responsive.
8. **`F. PHỤ LỤC & TÀI LIỆU THAM KHẢO`** + **Footer đánh số trang Word (`Trang X / Y | Mã hiệu · Version`)**.

---

## 3. QUY TRÌNH THỰC THI 5 BƯỚC & CỔNG KIỂM ĐỊNH

1. **Bước 1 — Chốt nghiệp vụ & sơ đồ**: Thu thập đủ các luồng, bảng quy tắc, edge cases; vẽ sơ đồ BPMN nền trắng lưu `thuyttdoc/pic-ba/` và convert sang PNG `1600px`.
2. **Bước 2 — Lắp ráp HTML từ `../templates/urd-template.md`**: Copy nguyên phần `<head><style>...</style></head><body><div class="Section1">...`, nhúng logo & ảnh sơ đồ dạng `base64`, điền nội dung Mục `A → F`.
3. **Bước 3 — Kiểm tra tỷ lệ cột & clean nội dung**: Đảm bảo mọi bảng tổng = 100%, không còn placeholder `[...]`, không lặp từ khóa AI hoặc text nháp.
4. **Bước 4 — Render PDF & điền số trang TOC thực tế**: Render bản in A4 để dò số trang thật của từng mục trong TOC và thay toàn bộ `X` bằng số trang thật.
5. **Bước 5 — Chốt chặn kiểm định (BẮT BUỘC)**:
   ```bash
   python3 .agent/scripts/audit_deliverable.py thuyttdoc/doc/<ten_file_urd>.doc
   ```
   Khắc phục hết 100% `ERROR` trước khi bàn giao.
