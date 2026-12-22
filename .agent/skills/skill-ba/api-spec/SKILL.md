---
name: api-spec
description: >-
  Kỹ năng viết, chuẩn hóa và kiểm định Đặc tả API (API Specification) chuẩn chỉnh dành cho Business Analyst (`skill-ba`).
  Tự động kích hoạt bất cứ khi nào người dùng yêu cầu: viết mô tả API, tạo API spec, nâng cấp bảng API Input/Output,
  bổ sung Request/Response Payload mẫu, thiết kế danh sách API cho tài liệu đặc tả nghiệp vụ,
  review hoặc chuẩn hóa tài liệu API hiện có, đặc tả Error Codes (RFC 9457), phân trang, Idempotency hoặc Webhook.
---

# KỸ NĂNG ĐẶC TẢ API CHUẨN BA (`api-spec`)

> **Thuộc bộ kỹ năng**: `skill-ba`  
> **Chuẩn tham chiếu kỹ thuật**: OpenAPI 3.1 (JSON Schema 2020-12), RESTful Resource-Oriented Design, RFC 9457 Problem Details  
> **Kỹ năng & Template phối hợp**: `role-permission` (Phân quyền & phạm vi dữ liệu), `ba-it` (Bảng đặc tả song song), `ba-senior` (Đặc tả yêu cầu nghiệp vụ)

---

## 1. VÌ SAO BA KHÔNG ĐƯỢC CHỈ VIẾT BẢNG `INPUT / OUTPUT` PHẲNG?

Cách viết mô tả API dạng bảng phẳng truyền thống (chỉ có `STT | API | System | Mô tả API | Input | Output` với bảng con `Name | Type | Mandatory | Description`) thường để lại **6 khoảng trống lớn** khiến Frontend, Backend và QA dễ hiểu lệch khi triển khai:

1. **Thiếu HTTP Contract**: Không có `Method` (`GET/POST/PUT/PATCH/DELETE`), không có `Endpoint URL`, không phân biệt tham số nằm ở `Header`, `Path`, `Query` hay `Body`.
2. **Thiếu Payload JSON mẫu sau mô tả**: Bảng trường phẳng chỉ ghi `Array` hoặc `Object` mà không có JSON mẫu khiến đội phát triển tự đoán cấu trúc lồng nhau, lớp vỏ bọc (`data`/`meta`), hoặc cách biểu diễn giá trị `null`.
3. **Thiếu Error Handling & Business Rules**: Không quy định HTTP Status Code (`200/201/400/401/403/404/409/422/500`), không có Error Payload chuẩn, không gắn mã quy tắc `BR-01, BR-02...`.
4. **Thiếu Bảo mật & Phạm vi dữ liệu (Data Scope)**: Không nêu cơ chế xác thực (`Bearer JWT`), `Role` được phép gọi và ràng buộc phạm vi dữ liệu (chống truy cập chéo trái phép giữa các đơn vị/tài khoản — Anti-IDOR).
5. **Thiếu Ràng buộc Vận hành**: API danh sách thiếu `Pagination / Filter / Sort`; API ghi dữ liệu nhạy cảm thiếu `Idempotency-Key` và điều kiện trạng thái hợp lệ (`State Precondition`).
6. **Thiếu nhất quán dữ liệu**: Sai kiểu dữ liệu, lẫn lộn `camelCase`/`PascalCase`, bỏ trống `Mandatory` hoặc `Description`, mô tả mã định danh nhầm thành tên hiển thị.

**Nguyên tắc cốt lõi của `api-spec`**: Mọi API do BA đặc tả đều phải đạt chuẩn **Contract-First + Payload-Verified** — đọc xong là Dev có thể triển khai độc lập và QA thiết kế được ngay bộ test case đầy đủ mà không cần phỏng đoán.

---

## 2. QUY TRÌNH 6 BƯỚC VIẾT MÔ TẢ API CHUẨN CHỈNH BA

### Bước 1: Định danh API & Thiết kế HTTP Contract
Mỗi tài liệu đặc tả luôn bắt đầu bằng **Bảng Danh mục API Tổng hợp**:
- **Các cột chuẩn**: `STT | Mã API | Tên API | Method | Endpoint | Service / Thành phần xử lý | Màn hình / Trigger | Mô tả nghiệp vụ | Trạng thái`.
- **Quy chuẩn Endpoint**:
  - Dùng danh từ số nhiều, chữ thường, `kebab-case`: `/api/v1/resources`, `/api/v1/resources/{resourceId}/items`.
  - Không đưa động từ vào URL CRUD thông thường (`/getResource` → sai; `GET /api/v1/resources/{resourceId}` → đúng).
  - Với hành động chuyển trạng thái nghiệp vụ đặc thù (như *duyệt*, *đóng*, *hủy*), dùng sub-resource hoặc custom action rõ ràng: `POST /api/v1/resources/{resourceId}/cancel` hoặc `POST /api/v1/resources/{resourceId}:cancel`.
  - Luôn gắn phiên bản API (`/api/v1/...`).

### Bước 2: Xác định Xác thực, Phân quyền & Cơ chế An toàn
Ngay đầu mỗi API chi tiết, khai báo rõ 4 thông số kiểm soát:
1. **Authentication**: `Bearer JWT` / `OAuth 2.0` / `API Key` / `Public`.
2. **Authorization & Data Scope** *(phối hợp skill `role-permission`)*: Role nào được gọi và phạm vi dữ liệu được phép truy cập (`Own` / `Unit` / `Hierarchy` / `Global`) để chống truy cập chéo IDOR.
3. **State Precondition (nếu có)**: Thực thể phải ở trạng thái nào mới được gọi API (VD: chỉ cập nhật khi ở trạng thái `OPEN` / `DRAFT`; trả `422` hoặc `409` nếu đã `CLOSED`/`CANCELLED`).
4. **Idempotency & Rate Limit**: Thao tác tạo mới, giao dịch hoặc đổi trạng thái nhạy cảm phải yêu cầu header `Idempotency-Key: <UUIDv4>` để chống gửi lặp; ghi rõ giới hạn tần suất (Rate Limit) và SLA timeout nếu có.

### Bước 3: Đặc tả Tham số Đầu vào (`Input Specification`)
Tách rõ cột **`Location`** (`Header` | `Path` | `Query` | `Body`):

| Location | Field Name | Type | Mandatory | Validation & Format | Business Rule / Description | Example |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `Header` | `Authorization` | `string` | `Y` | `Bearer <jwt>` | Access token hợp lệ | `Bearer eyJhbG...` |
| `Path` | `resourceId` | `string` | `Y` | `^[A-Z0-9-]{4,32}$` | Mã định danh tài nguyên (`BR-01`) | `"RES-001"` |
| `Body` | `items[].note` | `string \| null` | `N` | Tối đa 250 ký tự | Ghi chú bổ sung cho từng dòng | `"Kiểm tra đợt 1"` |

**Quy chuẩn bắt buộc cho bảng Input:**
- **Đặt tên nhất quán**: Thống nhất `camelCase` cho JSON payload và query param (hoặc giữ 1 chuẩn thống nhất của codebase hiện hữu — tuyệt đối không trộn lẫn `PascalCase` và `camelCase` trong cùng 1 API).
- **Kiểu dữ liệu chuẩn OpenAPI / JSON Schema**: Chỉ dùng `string`, `integer`, `number (decimal)`, `boolean`, `array<T>`, `object`, `string (date-time ISO 8601)`, `string (uuid)`, hoặc union `string | null`.
- **Tường minh mảng & object lồng**: Dùng ký pháp `object.field` hoặc `array[].field` (hoặc phân cấp `Field level 1 / 2` khi dùng bảng song song).
- **Không bỏ trống cột**: Mọi dòng phải ghi rõ `Mandatory` (`Y` / `N` / `C` kèm điều kiện) và `Description`.

### Bước 4: Đặc tả Dữ liệu Đầu ra (`Output Specification`)
Phân tách rõ **Envelope chuẩn** (`success`/`statusCode`, `message`, `traceId`, `meta` phân trang) và **`data` payload**:
- Với API trả danh sách (`GET` search/list): Bắt buộc đặc tả cấu trúc **Pagination** (Offset `pageIndex/pageSize/totalCount` cho màn hình bảng có số trang, hoặc Cursor `nextCursor/hasMore/limit` cho tải cuộn liên tục / dữ liệu lớn).
- Nếu cần đánh dấu phạm vi thay đổi trên API sẵn có, bổ sung cột `Trạng thái` (`Hiện có` | `Cần mở rộng` | `Đề xuất mới`).

### Bước 5: Bổ sung Payload Mẫu Đầy Đủ Ngay Sau Mô Tả API *(BẮT BUỘC)*
**Ngay dưới phần bảng mô tả Input/Output của từng API, BẮT BUỘC xuất khối `Payload Mẫu` gồm đủ các phần sau** (tham khảo mẫu tại `references/payload-and-error-patterns.md`):

1. **Request Payload Sample**:
   - Ghi rõ dòng `METHOD /endpoint?query=...` + Headers quan trọng + Body JSON hoàn chỉnh với dữ liệu có ngữ nghĩa thực tế (tránh giá trị vô nghĩa như `"string"`, `0`, `"test"`).
2. **Success Response Payload Sample**:
   - Ghi rõ HTTP Status (`200 OK`, `201 Created` kèm header `Location`, hoặc `204 No Content`) + Body JSON đầy đủ khớp 100% với bảng Output (kể cả cấu trúc lồng nhau và `null`).
3. **Error Mapping Table & Error Payload Samples**:
   - Bảng ánh xạ tối thiểu các lỗi nghiệp vụ & kỹ thuật: `HTTP Status | Error Code | Điều kiện kích hoạt | Thông báo gợi ý UI`.
   - Kèm tối thiểu **1–2 Error Payload mẫu chuẩn RFC 9457 (`application/problem+json`)** cho các lỗi điển hình như `400/422` (validation / vi phạm quy tắc nghiệp vụ) và `403/404/409` (không đủ quyền phạm vi / không tìm thấy / xung đột dữ liệu).
4. **Webhook / Async Callback Payload** *(nếu API xử lý bất đồng bộ)*:
   - Đặc tả rõ `eventId`, `eventType`, `occurredAt`, `data`, chữ ký xác thực (`X-Signature`) và cơ chế retry.

### Bước 6: Quy tắc Nghiệp vụ, Non-Functional & Tự Kiểm Định
- **Business Rules**: Liệt kê theo định dạng **`BR-01`, `BR-02`, ...** (không thêm tiền tố, reset lại từ `BR-01` cho mỗi tính năng/API độc lập).
- **Non-Functional & Edge Cases**: Timeout SLA, Retry & Exponential Backoff, Rate Limit, xử lý mất kết nối / hàng đợi đồng bộ.
- **Checklist kiểm định trước khi bàn giao**:
  - [ ] Đủ `Method`, `Endpoint`, `Service/System`, `Auth / Role / Data Scope` cho mọi API?
  - [ ] Bảng `Input` tách rõ `Header / Path / Query / Body`, đủ `Mandatory`, `Type`, `Validation`, `Description`?
  - [ ] Kiểu dữ liệu và naming convention nhất quán 100%, không sai chính tả?
  - [ ] Ngay sau bảng mô tả của mỗi API đều có **Request Payload + Success Response Payload + Error Payloads** khớp từng field với bảng?
  - [ ] Đã kiểm tra Anti-IDOR, Idempotency cho lệnh ghi, Pagination cho lệnh danh sách, và chuẩn lỗi RFC 9457?
  - [ ] Không chứa tên doanh nghiệp, tên dự án, hay thông tin hệ thống đặc thù bên ngoài phạm vi tài liệu đang soạn?

---

## 3. ĐIỀU PHỐI TEMPLATE & TÀI LIỆU THAM KHẢO

| Nhu cầu sử dụng | Tài liệu / Template áp dụng |
| :--- | :--- |
| **Viết API Spec chuẩn mới cho tài liệu đặc tả nghiệp vụ / kỹ thuật** | `templates/api-spec-standard.md` |
| **Nâng cấp từ bảng mô tả API dạng 6 cột truyền thống sang chuẩn có Payload** | `templates/api-spec-table-upgraded.md` |
| **Tra cứu chuẩn thiết kế API trên các hệ thống quy mô lớn & quy tắc chuẩn hóa** | `references/enterprise-api-standards.md` |
| **Lấy mẫu JSON Payload (Pagination, Idempotency, RFC 9457 Error, Webhook)** | `references/payload-and-error-patterns.md` |
| **Cần bảng đặc tả `Request \| Response` song song nhiều cấp lồng nhau** | Skill `ba-it` (Playbook `08_api_spec_sbs.md` & Template `api_spec_sbs.md`) |
| **Cần nhúng mục Đặc tả API vào tài liệu URD / PRD hoàn chỉnh** | Skill `ba-senior` (Template `urd-template.md` / `prd_new.docx`) |
