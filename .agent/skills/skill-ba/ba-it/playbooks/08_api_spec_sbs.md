# Playbook 08: Đặc Tả Chi Tiết API Song Song (Request | Response) Chuẩn IT BA & Google Sheets

Dùng khi cần lập tài liệu đặc tả API đầy đủ cho Dev BE/FE/QC theo chuẩn IT BA FPT: tách sheet theo luồng nghiệp vụ, đối chiếu dữ liệu thực tế trên Prod/Staging (và JS Bundle), kèm bảng **Request | Response song song (Side-by-Side)** tự động co giãn cấp lồng JSON và xuất trực tiếp lên Google Sheets.

---

## 1. Quy Trình 5 Bước Thực Hiện

### Bước 1: Kiểm chứng API thực tế trước khi viết (`Evidence-Based`)
- **Không tự bịa field hoặc kiểu dữ liệu:**
  1. Truy cập thực tế luồng trên **Prod / Staging** (bằng Chrome DevTools hoặc browser subagent) theo từng loại sản phẩm/dịch vụ (`Internet`, `Camera`, `SA`, `Thiết bị khác`, hoặc các luồng nghiệp vụ mục tiêu) để thu thập **HTTP Method, Endpoint, Headers, Request Payload, Response JSON** thật (HTTP 200 & HTTP 4xx).
  2. Tuyệt đối **không submit đơn hàng/OTP thật** làm bẩn dữ liệu Prod. Với các API bước cuối (`complete`, `payment/callback`, `active-*`...), trích xuất cấu trúc từ **JS Bundle** đang chạy trên Prod/Staging và gắn nhãn trạng thái `Từ JS Bundle`.
  3. Đối chiếu thêm với **Design (Figma)**, **CMS/Admin**, và **Codebase/Swagger** để xác định field cần mở rộng (`Cần mở rộng`, `Bổ sung FCP`, `Bổ sung CMS`, `Đề xuất mới`).

### Bước 2: Phân rã cấu trúc Sheet / Tài liệu khi số lượng API lớn
Khi hệ thống có nhiều nhóm API, không dồn tất cả vào 1 bảng dài gây khó đọc. Tách thành các tab/phần độc lập:
1. **Tab `Danh sách API & Error Codes`**:
   - **Phần 1 — Danh mục API theo nhóm luồng** (`STT | Nhóm API | Mã API | Tên API | Method | Endpoint | Mô tả ngắn | Trạng thái | Nguồn kiểm chứng`).
   - **Phần 2 — Mã lỗi thực tế, chuẩn RFC 9457 & Quy tắc Backend** (`BR-01, BR-02...` reset theo bảng).
2. **Các Tab Đặc tả chi tiết theo luồng nghiệp vụ**:
   - Tách riêng theo giai đoạn/nghiệp vụ, ví dụ: `API Master Data` (`MD-##`), `API Detail` (`DT-##`), `API Checkout` (`CK-##`).
   - Với luồng phụ thuộc loại SPDV/nền tảng (như Checkout), đặt **Phần 1: Ma trận luồng thực tế theo từng loại SPDV** (Decision Matrix gồm: `Nhóm SPDV | Nền tảng & Route | API Khởi tạo | Tham số tính giá đặc thù | PTTT thực tế | Trường riêng Customer | API Hoàn tất & Kích hoạt | Quy tắc BA & Khuyến nghị BE`) ngay phía trên **Phần 2: Đặc tả chi tiết Request | Response song song**.

### Bước 3: Quy chuẩn bảng Đặc tả API Song Song (Phần 2)
Mỗi API là một block độc lập gồm 4 thành phần từ trên xuống dưới:

1. **Banner API (1 dòng merge ngang)**:
   - Format tiêu đề: `[<Mã API>] <METHOD> <endpoint> — <Mô tả ngắn> (<Nguồn: Prod | Staging | Prod Bundle | ĐỀ XUẤT>)`
   - Style: nền Navy đậm `#0C2D56`, chữ trắng Bold `11pt`, viền dưới Cam FPT `#F26522`.

2. **Group Header (1 dòng chia 2 khối cách nhau đúng 1 cột trống)**:
   - Khối **Request** (trái): nền `#FCEEE2`, chữ `#9A3412` Bold.
   - **1 cột trống ngăn cách (Gap Column)**: không tô màu, không kẻ viền.
   - Khối **Response** (phải): nền `#E5F6EB`, chữ `#166534` Bold.

3. **Header Cột Động Theo Độ Sâu Lồng JSON**:
   - **Vế Request**: `Object` | `<Cột Field động>` | `Type` | `Required` | `Mô tả` | `JSON Mẫu`
   - **Vế Response**: `Object` | `<Cột Field động>` | `Type` | `Trạng thái` | `Mô tả` | `JSON Mẫu`
   - **Quy tắc cột Field động (Bắt buộc):**
     - Tính riêng độ sâu lồng JSON lớn nhất (`depth`) của Request và của Response trong **từng API**.
     - Nếu `depth == 1`: chỉ hiển thị **1 cột tên `Field`** (tuyệt đối không hiển thị `Field level 2`, `Field level 3` thừa).
     - Nếu `depth >= 2`: tự sinh `Field level 1`, `Field level 2`, ..., `Field level N` đúng bằng độ sâu thực tế của vế đó.

4. **Dòng Dữ Liệu & Dropdown Chuẩn**:
   - **Cột `Object`**: Ghi `Header`, `Path`, `Query`, `Body`, tên mảng/object gốc (`bundles[]`, `Envelope`, `data`, `meta`, tên nhánh con khi gộp API...). Các dòng con liên tiếp cùng `Object` để trống cột `Object`, chỉ in Bold ở dòng đầu nhóm.
   - **Cột `Required` (Request)**: Dropdown `ONE_OF_LIST`: `Y` | `N` (+ Conditional Formatting tô màu).
   - **Cột `Trạng thái` (Response)**: Dropdown `ONE_OF_LIST`:
     - `Hiện có` (đã verify chạy thật 200/4xx)
     - `Từ JS Bundle` (đọc chính xác từ source bundle Prod/Staging, chưa trigger submit thật)
     - `Cần mở rộng` (API đã có nhưng cần thêm field/enum)
     - `Bổ sung FCP` / `Bổ sung CMS` (cần phía hệ thống nguồn bổ sung)
     - `Đề xuất mới` (API chưa tồn tại, đề xuất xây dựng)
     - `Chờ làm rõ` (chưa đủ căn cứ)
   - **Cột `JSON Mẫu`**: Chỉ điền ở dòng đầu tiên (`row 0`) của Request và Response, font `Courier New` `9pt`, `wrapStrategy: CLIP` để giữ bảng gọn, không bị phình chiều cao dòng.
   - **Chống viền thừa**: Chỉ tô nền zebra và kẻ viền ô trên số dòng thực tế của từng vế (`has_left` cho Request, `has_right` cho Response); giữa hai API cách nhau 1 dòng trống.

### Bước 4: Checklist Audit BE & Anti-AI-Tone trước khi xuất (`skill-dev` + Rule 27)
Mỗi API hoặc cụm API phải được rà soát 5 điểm kỹ thuật:
1. **Headers & Token Lifecycle**: Ghi rõ `client-id`, `Authorization`, `x-xsrf-token`, hoặc cơ chế xoay vòng JWT (VD: `X-Checkout-Token` thay đổi sau mỗi bước).
2. **Idempotency**: Kiểm tra các thao tác ghi nhạy cảm (`create`, `complete`, `payment`, `save-publish`) đã có `Idempotency-Key: <UUIDv4>` hay cần đề xuất BE bổ sung.
3. **Tiền tệ & Thuế**: Kiểm tra đơn vị/kiểu (`decimal`, không dùng float), đồng bộ `price_before_vat`, `vat_rate`, `total_amount_vat` giữa API Detail và Checkout Summary.
4. **Error Contract & RFC 9457**: Ghi nhận mã lỗi thực tế hiện hữu (kể cả trường hợp Prod đang trả HTTP 200 kèm `success: false`) và đề xuất chuẩn hóa HTTP `4xx/5xx` `Content-Type: application/problem+json` cho API mới/v2.
5. **Anti-AI-Tone**: Cột `Mô tả` ngắn gọn, súc tích, chỉ nêu đúng điều kiện/enum/ví dụ thực tế; không chèn lời giải thích rườm rà hay nhãn nháp nội bộ.

### Bước 5: Sinh JSON Batch & Đẩy Lên Google Sheets Bằng Script Chuẩn
Sử dụng script `<skill_dir>/scripts/gsheets_sbs_api_builder.py`:
1. Soạn file spec JSON theo schema trong [api_spec_sbs.md](../templates/api_spec_sbs.md) (hoặc import class `SheetBuilder` trong Python).
2. Chạy script sinh 3 file batch (`preclean.json`, `ops.json`, `style.json`) và tự động kiểm tra bounds lưới (`rowCount`, `columnCount`) qua `gsheets readonly info`:
   ```bash
   python3 .agent/skills/skill-ba/ba-it/scripts/gsheets_sbs_api_builder.py \
     --input <spec.json> \
     --spreadsheet-id <SPREADSHEET_ID> \
     --out-dir <scratch_dir> \
     --push
   ```
3. Kiểm chứng lại sheet sau khi push bằng `gsheets readonly info`, `gsheets readonly read`, và `gsheets readonly inspect-cell` trên các ô dropdown.

---

## 2. Tài Nguyên Liên Quan
- **Template chuẩn**: [api_spec_sbs.md](../templates/api_spec_sbs.md)
- **Script dựng Google Sheets**: [gsheets_sbs_api_builder.py](../scripts/gsheets_sbs_api_builder.py)
- **Mapping tích hợp tổng quát**: [02_specs_stories_rules.md §6](02_specs_stories_rules.md)
