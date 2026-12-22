# Playbook 08: Đặc Tả Chi Tiết API Song Song (Request | Response) Chuẩn IT BA

Dùng khi cần lập tài liệu đặc tả API đầy đủ cho Dev BE/FE/QC theo chuẩn IT BA: tách sheet theo luồng nghiệp vụ, đối chiếu dữ liệu thực tế trên môi trường vận hành, kèm bảng **Request | Response song song (Side-by-Side)** tự động co giãn cấp lồng JSON và hỗ trợ xuất sang bảng tính.

---

## 1. Quy Trình 5 Bước Thực Hiện

### Bước 1: Kiểm chứng API thực tế trước khi viết (`Evidence-Based`)
- **Không tự bịa field hoặc kiểu dữ liệu:**
  1. Kiểm tra luồng chạy thực tế theo từng loại sản phẩm/dịch vụ (`Nhóm A`, `Nhóm B`, `Nhóm C`...) để thu thập **HTTP Method, Endpoint, Headers, Request Payload, Response JSON** thật (HTTP 200 & HTTP 4xx).
  2. Tuyệt đối **không submit giao dịch thật** làm sai lệch dữ liệu vận hành. Với các API bước cuối (`complete`, `payment/callback`, `active-*`...), trích xuất cấu trúc từ mã nguồn giao diện/client đang chạy và gắn nhãn trạng thái `Từ mã nguồn FE`.
  3. Đối chiếu thêm với thiết kế UI, cấu hình quản trị, và tài liệu đặc tả/mã nguồn để xác định field cần mở rộng (`Cần mở rộng`, `Bổ sung hệ thống nguồn`, `Bổ sung cấu hình`, `Đề xuất mới`).

### Bước 2: Phân rã cấu trúc Sheet / Tài liệu khi số lượng API lớn
Khi hệ thống có nhiều nhóm API, không dồn tất cả vào 1 bảng dài gây khó đọc. Tách thành các tab/phần độc lập:
1. **Tab `Danh sách API & Error Codes`**:
   - **Phần 1 — Danh mục API theo nhóm luồng** (`STT | Nhóm API | Mã API | Tên API | Method | Endpoint | Mô tả ngắn | Trạng thái | Ghi chú xác minh`).
   - **Phần 2 — Mã lỗi thực tế, chuẩn RFC 9457 & Quy tắc Backend** (`BR-01, BR-02...` reset theo bảng).
2. **Các Tab Đặc tả chi tiết theo luồng nghiệp vụ**:
   - Tách riêng theo giai đoạn/nghiệp vụ, ví dụ: `API Master Data` (`MD-##`), `API Detail` (`DT-##`), `API Checkout` (`CK-##`).
   - Với luồng phụ thuộc loại sản phẩm/dịch vụ hoặc nền tảng, đặt **Phần 1: Ma trận luồng thực tế theo từng nhóm** (Decision Matrix gồm: `Nhóm dịch vụ | Nền tảng & Route | API Khởi tạo | Tham số tính giá đặc thù | PTTT thực tế | Trường riêng Customer | API Hoàn tất & Kích hoạt | Quy tắc BA & Khuyến nghị BE`) ngay phía trên **Phần 2: Đặc tả chi tiết Request | Response song song**.

### Bước 3: Quy chuẩn bảng Đặc tả API Song Song (Phần 2)
Mỗi API là một block độc lập gồm 4 thành phần từ trên xuống dưới:

1. **Banner API (1 dòng merge ngang)**:
   - Format tiêu đề: `[<Mã API>] <METHOD> <endpoint> — <Mô tả ngắn> (<Trạng thái: Hiện có | ĐỀ XUẤT>)`
   - Style: nền Navy đậm `#0C2D56`, chữ trắng Bold `11pt`, viền dưới Cam nhấn `#F26522`.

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
   - **Cột `Object`**: Ghi `Header`, `Path`, `Query`, `Body`, tên mảng/object gốc (`items[]`, `Envelope`, `data`, `meta`, tên nhánh con khi gộp API...). Các dòng con liên tiếp cùng `Object` để trống cột `Object`, chỉ in Bold ở dòng đầu nhóm.
   - **Cột `Required` (Request)**: Dropdown `ONE_OF_LIST`: `Y` | `N` (+ Conditional Formatting tô màu).
   - **Cột `Trạng thái` (Response)**: Dropdown `ONE_OF_LIST`:
     - `Hiện có` (đã kiểm chứng chạy thật 200/4xx)
     - `Từ mã nguồn FE` (đọc chính xác từ mã nguồn client, chưa trigger submit thật)
     - `Cần mở rộng` (API đã có nhưng cần thêm field/enum)
     - `Bổ sung hệ thống nguồn` / `Bổ sung cấu hình` (cần phía hệ thống liên quan bổ sung)
     - `Đề xuất mới` (API chưa tồn tại, đề xuất xây dựng)
     - `Chờ làm rõ` (chưa đủ căn cứ)
   - **Cột `JSON Mẫu`**: Chỉ điền ở dòng đầu tiên (`row 0`) của Request và Response, font `Courier New` `9pt`, `wrapStrategy: CLIP` để giữ bảng gọn, không bị phình chiều cao dòng.
   - **Chống viền thừa**: Chỉ tô nền zebra và kẻ viền ô trên số dòng thực tế của từng vế (`has_left` cho Request, `has_right` cho Response); giữa hai API cách nhau 1 dòng trống.

### Bước 4: Checklist Audit BE & Anti-AI-Tone trước khi xuất
Mỗi API hoặc cụm API phải được rà soát 5 điểm kỹ thuật:
1. **Headers & Token Lifecycle**: Ghi rõ `client-id`, `Authorization`, `x-xsrf-token`, hoặc cơ chế xoay vòng JWT (VD: `X-Session-Token` thay đổi sau mỗi bước).
2. **Idempotency**: Kiểm tra các thao tác ghi nhạy cảm (`create`, `complete`, `payment`, `save-publish`) đã có `Idempotency-Key: <UUIDv4>` hay cần đề xuất BE bổ sung.
3. **Tiền tệ & Thuế**: Kiểm tra đơn vị/kiểu (`decimal`, không dùng float), đồng bộ `price_before_tax`, `tax_rate`, `total_amount` giữa các bước Detail và Checkout.
4. **Error Contract & RFC 9457**: Ghi nhận mã lỗi thực tế hiện hữu (kể cả trường hợp đang trả HTTP 200 kèm `success: false`) và đề xuất chuẩn hóa HTTP `4xx/5xx` `Content-Type: application/problem+json` cho API mới/v2.
5. **Anti-AI-Tone**: Cột `Mô tả` ngắn gọn, súc tích, chỉ nêu đúng điều kiện/enum/ví dụ thực tế; không chèn lời giải thích rườm rà hay nhãn nháp nội bộ.

### Bước 5: Sinh JSON Batch & Xuất Bảng Tính Bằng Script Chuẩn
Sử dụng script `<skill_dir>/scripts/gsheets_sbs_api_builder.py`:
1. Soạn file spec JSON theo schema trong [api_spec_sbs.md](../templates/api_spec_sbs.md) (hoặc import class `SheetBuilder` trong Python).
2. Chạy script sinh 3 file batch (`preclean.json`, `ops.json`, `style.json`) và tự động kiểm tra bounds lưới (`rowCount`, `columnCount`):
   ```bash
   python3 .agent/skills/skill-ba/ba-it/scripts/gsheets_sbs_api_builder.py \
     --input <spec.json> \
     --spreadsheet-id <SPREADSHEET_ID> \
     --out-dir <scratch_dir> \
     --push
   ```
3. Kiểm chứng lại trang tính sau khi push trên các ô dropdown và phạm vi dữ liệu.

---

## 2. Tài Nguyên Liên Quan
- **Template chuẩn**: [api_spec_sbs.md](../templates/api_spec_sbs.md)
- **Script dựng bảng tính**: [gsheets_sbs_api_builder.py](../scripts/gsheets_sbs_api_builder.py)
- **Mapping tích hợp tổng quát**: [02_specs_stories_rules.md §6](02_specs_stories_rules.md)
