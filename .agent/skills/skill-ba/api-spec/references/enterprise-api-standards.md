# Chuẩn Viết Đặc Tả API Trên Các Hệ Thống Lớn & Quy Tắc Chuẩn Hóa Cho BA

Tài liệu này tổng hợp các thực hành chuẩn mực trong thiết kế và đặc tả API trên các hệ thống doanh nghiệp quy mô lớn, kết hợp từ **OpenAPI 3.1 (JSON Schema 2020-12)**, **kiến trúc RESTful hướng tài nguyên (Resource-Oriented)**, **mô hình tài liệu kèm Payload thực tế** và **RFC 9457 Problem Details**.

---

## 1. CHUẨN MỰC ĐẶC TẢ API TỪ CÁC HỆ THỐNG LỚN

| Trụ cột chuẩn | Giá trị cốt lõi cho BA | Quy ước áp dụng thực tế |
| :--- | :--- | :--- |
| **OpenAPI 3.1 & JSON Schema 2020-12** | Tạo hợp đồng giao tiếp rõ ràng (Contract-First), làm Single Source of Truth giữa BA, FE, BE và QA. | Tách rõ `parameters` (`path`, `query`, `header`), `requestBody`, `responses` theo từng mã HTTP; khai báo tường minh `type: ["string", "null"]`, `enum`, `format`, `min/max`, và `webhooks`. |
| **Tài liệu trực quan kèm Payload thực tế** | Giúp đội phát triển và kiểm thử đọc bảng mô tả là hình dung ngay cấu trúc JSON thật, giảm tối đa sai lệch khi tích hợp. | Mọi API đều trình bày bảng định nghĩa trường đi kèm **Request Payload**, **Success Response Payload** và **Error Payload** có dữ liệu ngữ nghĩa rõ ràng (không dùng `"string"`, `0`). |
| **Thiết kế hướng tài nguyên (Resource-Oriented)** | Giữ cấu trúc URL nhất quán khi hệ thống mở rộng lên hàng trăm endpoint. | URL dùng danh từ số nhiều, `kebab-case` (`/api/v1/orders`); hành động chuyển trạng thái đặc thù dùng sub-resource hoặc custom method (`POST .../orders/{orderId}:cancel`); ánh xạ lỗi theo nhóm ngữ nghĩa chuẩn. |
| **Quản trị vòng đời & Khả năng mở rộng** | Đảm bảo tương thích ngược, an toàn khi retry và kiểm soát tải hệ thống. | Versioning theo đường dẫn (`/api/v1/...`), thay đổi mang tính bổ sung (additive-only), hỗ trợ `Idempotency-Key` cho thao tác ghi, chuẩn hóa Pagination và `RateLimit-*` / `Retry-After`. |
| **RFC 9457 Problem Details** | Thống nhất một định dạng lỗi duy nhất cho toàn hệ thống thay vì mỗi endpoint trả một kiểu khác nhau. | `Content-Type: application/problem+json` với 5 trường chuẩn (`type`, `title`, `status`, `detail`, `instance`) + trường mở rộng nghiệp vụ (`errorCode`, `traceId`, `invalidParams`). |

---

## 2. ĐỐI CHIẾU BẢNG MÔ TẢ API DẠNG CŨ VỚI CHUẨN NÂNG CẤP BA

Nhiều tài liệu nghiệp vụ cũ sử dụng bảng 6 cột (`STT | API | System | Mô tả API | Input | Output`) với bảng con 4 cột (`Name | Type | Mandatory | Description`). Khi nâng cấp lên chuẩn `api-spec`, BA giữ nguyên cấu trúc bảng danh mục dễ đọc nhưng bắt buộc vá 7 điểm sau:

| Vấn đề thường gặp ở bảng dạng cũ | Tác động khi triển khai | Chuẩn nâng cấp trong `api-spec` |
| :--- | :--- | :--- |
| Không có `HTTP Method` và `Endpoint Path` | FE/BE tự đặt tên đường dẫn dẫn đến lệch contract hoặc dùng sai phương thức HTTP | Bắt buộc có `Method` (`GET`/`POST`/`PUT`/`PATCH`/`DELETE`) + `Endpoint` RESTful (`/api/v1/...`) |
| Không có cột `Location` trong bảng `Input` | Không rõ tham số truyền qua `Header`, `Path`, `Query` hay JSON `Body` | Bổ sung cột `Location` (`Header` \| `Path` \| `Query` \| `Body`) cho mọi tham số đầu vào |
| Không có **JSON Payload mẫu** sau mô tả | Với trường kiểu `Array` / `Object`, Dev tự đoán cấu trúc lồng nhau hoặc wrapper `data` | **Bắt buộc** bổ sung `Request Payload` + `Success Response Payload` + `Error Payloads` ngay sau bảng |
| Không có **HTTP Status Codes & Error Mapping** | Không rõ hệ thống trả mã lỗi nào khi sai điều kiện nghiệp vụ, hết hạn phiên hay sai trạng thái | Bổ sung bảng `HTTP Status \| Error Code \| Trigger Condition \| Hành vi UI` kèm JSON RFC 9457 |
| Không có **Auth / Role / Data Scope** | Nguy cơ lỗ hổng phân quyền (IDOR): tài khoản đơn vị A gọi được dữ liệu đơn vị B | Khai báo `Auth`, `Role` và `Data Scope` (`Own` / `Unit` / `Hierarchy` / `Global`) cho từng endpoint |
| Thiếu **Pagination / Filter / Sort** ở API danh sách | Truy vấn tải toàn bộ bản ghi gây chậm hoặc quá tải khi dữ liệu tăng | Đặc tả tham số `pageIndex`/`pageSize` (Offset) hoặc `cursor`/`limit` (Cursor) và `pagination` metadata |
| Lỗi typo kiểu dữ liệu, lệch casing, bỏ trống `Mandatory`/`Description` | Gây hiểu nhầm kiểu dữ liệu, thiếu căn cứ viết validation & test case | Áp dụng Self-Audit Gate: kiểm tra chính tả kiểu, thống nhất naming convention, điền đủ 100% dòng |

---

## 3. QUY ƯỚC CHUẨN HÓA KHI BA VIẾT API SPEC

### 3.1. Naming Convention & Kiểu dữ liệu
- **Nhất quán một quy chuẩn trong toàn hệ thống**:
  - Khuyến nghị: **`camelCase`** cho JSON properties và Query parameters (`unitCode`, `itemCode`, `hasSerial`, `stockQty`), **`kebab-case`** cho URL paths (`/api/v1/work-orders`), **`UPPER_SNAKE_CASE`** cho `errorCode` và Enum trạng thái (`OPEN`, `CLOSED`, `CANCELLED`).
  - Nếu làm việc trên hệ thống hiện hữu dùng `PascalCase`, phải giữ nhất quán 100%, không trộn lẫn hai kiểu trong cùng một payload.
- **Bảng kiểu dữ liệu chuẩn hóa**:
  - Chuỗi: `string` (kèm giới hạn độ dài hoặc regex nếu có, VD: `string (max 50)`)
  - Ngày giờ: `string (date-time)` theo chuẩn ISO 8601 UTC (`2026-01-15T09:30:00Z`) hoặc `string (date)` (`YYYY-MM-DD`)
  - Số nguyên: `integer`
  - Tiền tệ / số thập phân: `number (decimal)` (tránh dùng kiểu số thực dấu phẩy động cho tiền tệ)
  - Đúng/sai: `boolean` (`true` / `false`)
  - Mảng: `array<object>` hoặc `array<string>`
  - Nullable: ghi rõ `string | null` (hoặc cột `Nullable: Y/N`)

### 3.2. Chọn phương thức HTTP phù hợp
- `GET /resources` hoặc `GET /resources/{id}`: Đọc danh sách hoặc chi tiết (Safe, Idempotent, không có Request Body).
- `POST /resources`: Tạo mới tài nguyên (`201 Created` + header `Location`).
- `PUT /resources/{id}`: Thay thế toàn bộ tài nguyên (Idempotent).
- `PATCH /resources/{id}`: Cập nhật một phần thuộc tính của tài nguyên.
- `POST /resources/{id}/cancel` hoặc `POST /resources/{id}:cancel`: Thực thi hành động chuyển trạng thái có kiểm soát điều kiện nghiệp vụ và phân quyền.

### 3.3. Chọn chiến lược Phân trang (Pagination)
- **Offset (`pageIndex`, `pageSize`)**: Phù hợp với giao diện quản trị dạng bảng cần nhảy đến trang cụ thể và hiển thị tổng số bản ghi (`totalCount`, `totalPages`).
- **Cursor (`cursor`, `limit`, `nextCursor`, `hasMore`)**: Phù hợp với ứng dụng di động (tải cuộn liên tục), danh sách biến động theo thời gian thực hoặc tập dữ liệu rất lớn.
