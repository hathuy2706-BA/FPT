# Chuẩn Viết Đặc Tả API Trên Các Hệ Thống Lớn & Bài Học Nâng Cấp Cho BA

Tài liệu này tổng hợp các thực hành chuẩn mực (industry benchmarks) từ **OpenAPI 3.1**, **Stripe API Reference**, **Google Cloud API Design Guide (AIP)**, **Microsoft REST API Guidelines**, **GitHub REST API**, và chuẩn **RFC 9457 Problem Details**, đồng thời đối chiếu trực tiếp với mẫu mô tả API thực tế nội bộ FRT (Confluence Page `136560902` — Mục `4. Mô tả API`).

---

## 1. BÀI HỌC TỪ CÁC HỆ THỐNG LỚN (INDUSTRY BENCHMARKS)

| Hệ thống / Chuẩn | Điểm mạnh cốt lõi cho BA áp dụng | Quy ước tiêu biểu |
| :--- | :--- | :--- |
| **OpenAPI 3.1 (JSON Schema 2020-12)** | Chuẩn hóa hợp đồng máy-đọc-được (Contract-First) làm Single Source of Truth cho FE, BE, QA, Gateway. | Tách `parameters` (`path`, `query`, `header`), `requestBody`, `responses` theo từng mã HTTP; hỗ trợ `type: ["string", "null"]`, `enum`, `format`, `webhooks` cấp root. |
| **Stripe API Reference** | Trải nghiệm đọc cực tốt nhờ **mô tả tham số đi kèm JSON Payload thực tế** ngay bên cạnh/bên dưới. | Dữ liệu mẫu thực tế (`"cus_101"`, `2000`, `"vnd"`), hỗ trợ `Idempotency-Key` cho lệnh ghi, Cursor Pagination (`starting_after`, `has_more`), thông báo rõ trường mở rộng. |
| **Google Cloud AIP (API Improvement Proposals)** | Thiết kế API hướng tài nguyên (Resource-Oriented) nhất quán ở quy mô doanh nghiệp lớn. | URL dùng danh từ số nhiều (`/v1/inventory-slips`); Custom Method cho hành động trạng thái (`POST .../slips/{id}:cancel`); bảng ánh xạ lỗi chuẩn (`INVALID_ARGUMENT`, `PERMISSION_DENIED`, `NOT_FOUND`, `ALREADY_EXISTS`, `FAILED_PRECONDITION`). |
| **Microsoft REST API Guidelines** | Chuẩn hóa phân trang, lọc/sắp xếp, versioning và tính tương thích ngược. | Hỗ trợ Offset/Limit rõ ràng cho bảng quản trị; quy tắc versioning (`/api/v1/...`), giữ tương thích ngược (additive-only), header `RateLimit-*` và `Retry-After`. |
| **RFC 9457 Problem Details** | Một cấu trúc lỗi duy nhất cho toàn hệ thống thay vì mỗi API trả một kiểu. | `Content-Type: application/problem+json` với các trường chuẩn: `type`, `title`, `status`, `detail`, `instance` + mở rộng `errorCode`, `traceId`, `invalidParams`. |

---

## 2. ĐỐI CHIẾU MẪU NỘI BỘ FRT (`136560902`) VỚI CHUẨN NÂNG CẤP BA

Tại mục `4. Mô tả API` trong tài liệu *App Kiểm kê* (Confluence `136560902`), bảng hiện hành dùng cấu trúc 6 cột (`STT | API | System | Mô tả API | Input | Output`), mỗi ô `Input`/`Output` lồng bảng 4 cột (`Name | Type | Mandatory | Description`).

### 2.1. Những điểm tốt cần giữ lại
1. **Có bảng tổng hợp mục lục API theo STT và `System`**: Giúp PM/BA/Dev nhìn nhanh toàn bộ danh sách API và hệ thống phụ trách (`FE`, `BE SIM`, `ERP`, `SSO`...).
2. **Cột Input/Output dùng 4 trục cốt lõi (`Name | Type | Mandatory | Description`)**: Ngắn gọn, dễ hiểu với stakeholder nghiệp vụ.

### 2.2. Bảng đối chiếu nâng cấp những điểm còn thiếu
| Vấn đề ghi nhận ở mẫu cũ (`136560902`) | Tác động thực tế khi Dev/QA triển khai | Chuẩn nâng cấp bắt buộc trong `api-spec` |
| :--- | :--- | :--- |
| Không có `HTTP Method` và `Endpoint Path` (chỉ ghi tên tiếng Việt như `API check barcode`) | FE/BE phải tự đặt tên endpoint dẫn đến lệch path, dùng sai `GET`/`POST` | Bắt buộc có `Method` (`GET`/`POST`/`PUT`/`PATCH`/`DELETE`) + `Endpoint` RESTful (`/api/v1/...`) |
| Không có `Location` (`Header` / `Path` / `Query` / `Body`) | Không biết truyền `ShopCode` qua query string hay JSON body, không rõ token đặt ở header nào | Bổ sung cột `Location` (`Header` \| `Path` \| `Query` \| `Body`) vào bảng Input |
| Không có **JSON Payload mẫu** sau bảng mô tả (ghi `Shop: Aray -> ShopCode, ShopName`) | Dev tự đoán object lồng nhau, wrapper `data` hay trả mảng trực tiếp ở root | **Bắt buộc** có `Request Payload Sample` + `Success Response Payload Sample` + `Error Payload Samples` ngay dưới mô tả |
| Không có **HTTP Status Codes & Error Mapping** (chỉ có 1 API login ghi `StatusCode`, `Message`) | Không rõ khi hết hàng, sai ngành hàng, phiếu đã đóng hoặc trái quyền shop trả mã HTTP & lỗi gì | Bổ sung bảng `HTTP Status \| Error Code \| Trigger Condition \| Message` + JSON RFC 9457 |
| Không có **Auth / Role / Data Scope (Anti-IDOR)** | Lỗ hổng bảo mật: user truyền `ShopCode` khác shop được phân quyền vẫn xem/sửa được phiếu | Gắn block `Authorization & Data Scope` liên kết `role-permission` cho từng endpoint |
| Không có **Pagination / Filter / Sort** cho API tìm kiếm (như `tìm kiếm phiếu KK`, `load danh sách kiểm thừa thiếu`) | Query tải toàn bộ dữ liệu gây chậm hoặc OOM khi dữ liệu lớn | Bắt buộc đặc tả tham số `pageIndex`/`pageSize` (hoặc `cursor`/`limit`) và `meta` phân trang |
| Lỗi typo (`Aray`, `Sting`, `Tyoe`, `Udatedate`), lệch `camelCase`/`PascalCase`, trống `Mandatory`/`Description` | Gây hiểu nhầm kiểu dữ liệu, Dev phải hỏi lại nhiều lần, QA thiếu căn cứ viết test case boundary | Áp dụng Self-Audit Gate: kiểm tra chính tả kiểu dữ liệu, naming convention đồng nhất, 100% dòng có `Mandatory` & `Description` |

---

## 3. QUY ƯỚC CHUẨN HÓA KHI BA VIẾT API SPEC

### 3.1. Naming Convention & Kiểu dữ liệu
- **Nhất quán 1 kiểu cho cả hệ thống**:
  - Khuyến nghị chuẩn mới: **`camelCase`** cho JSON properties và Query parameters (`shopCode`, `itemCode`, `hasImei`, `systemQty`), **`kebab-case`** cho URL paths (`/api/v1/inventory-slips`), **`UPPER_SNAKE_CASE`** cho `errorCode` và Enum trạng thái (`OPEN`, `CLOSED`, `CANCELLED`).
  - Nếu làm việc trên hệ thống legacy đang dùng `PascalCase` (`ShopCode`, `ItemCode`), phải giữ thống nhất 100% `PascalCase`, không trộn lẫn `ItemCode` với `itemName` hay `Imei` với `imei` trong cùng payload.
- **Bảng kiểu dữ liệu chuẩn hóa**:
  - Chuỗi: `string` (kèm độ dài/pattern nếu có, VD: `string (max 50)`)
  - Ngày giờ: `string (date-time)` (chuẩn ISO 8601 UTC: `2026-12-22T09:30:00Z`) hoặc `string (date)` (`YYYY-MM-DD`)
  - Số nguyên: `integer` (thay cho `int`/`Int`)
  - Tiền tệ / số thập phân: `number (decimal)` (tuyệt đối không dùng float cho tiền)
  - Đúng/sai: `boolean` (`true` / `false`; ưu tiên thay cho `'Y'/'N'` hoặc `'Yes'/'No'` ở API mới)
  - Mảng: `array<object>` hoặc `array<string>` (không viết `Aray`)
  - Nullable: ghi rõ `string | null` (theo JSON Schema 2020-12 / OpenAPI 3.1)

### 3.2. Khi nào chọn `PUT` vs `PATCH` vs `POST` custom action?
- `POST /resources`: Tạo mới tài nguyên (`201 Created` + header `Location`).
- `PUT /resources/{id}`: Thay thế toàn bộ tài nguyên.
- `PATCH /resources/{id}`: Cập nhật một phần thông tin (ví dụ sửa ghi chú hoặc số lượng 1 dòng).
- `POST /resources/{id}/cancel` hoặc `POST /resources/{id}:cancel`: Thực thi hành động chuyển trạng thái nghiệp vụ có điều kiện (rõ ràng hơn `PUT` chung chung, dễ gắn quyền SoD và Idempotency).

### 3.3. Khi nào chọn Offset Pagination vs Cursor Pagination?
- **Offset (`pageIndex`, `pageSize`)**: Dùng cho màn hình Web Admin / Back-office cần nhảy trực tiếp đến trang N và hiển thị tổng số bản ghi (`totalCount`, `totalPages`).
- **Cursor (`cursor`, `limit`, `nextCursor`, `hasMore`)**: Dùng cho Mobile App (infinite scroll), dữ liệu biến động liên tục hoặc bảng dữ liệu lớn để tránh lệch/trùng dòng khi đang phân trang.
