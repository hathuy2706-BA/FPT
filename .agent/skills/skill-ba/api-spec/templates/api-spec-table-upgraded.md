# TEMPLATE NÂNG CẤP TỪ BẢNG MÔ TẢ API 6 CỘT TRUYỀN THỐNG (+ PAYLOAD)

> **Mục đích**: Chuyển đổi và chuẩn hóa các tài liệu mô tả API dạng bảng 6 cột (`STT | API | System | Mô tả API | Input | Output`) sang chuẩn BA hoàn chỉnh — giữ cấu trúc danh mục quen thuộc, đồng thời bổ sung đầy đủ `Method`, `Endpoint`, `Location`, `Validation`, `Auth/Data Scope`, `Error Mapping`, và **Payload JSON mẫu ngay sau mỗi API**.

---

## 1. BẢNG DANH MỤC API TỔNG HỢP (NÂNG CẤP TỪ BẢNG 6 CỘT)

| STT | API | Method | Endpoint | System | Auth & Data Scope | Mô tả API |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `<Đăng nhập hệ thống>` | `POST` | `/api/v1/auth/login` | `<Auth Service>` | Public (2FA) | `<Xác thực người dùng và cấp token truy cập>` |
| 2 | `<Lấy thông tin người dùng>` | `GET` | `/api/v1/users/{userCode}` | `<User Service>` | Bearer JWT · Own | `<Trả thông tin hồ sơ, vai trò và phạm vi đơn vị>` |
| 3 | `<Tạo chứng từ xử lý>` | `POST` | `/api/v1/documents` | `<Core Service>` | Bearer JWT · Unit Scope | `<Khởi tạo chứng từ mới theo đơn vị và nhóm danh mục>` |
| 4 | `<Ghi nhận chi tiết dòng>` | `POST` | `/api/v1/documents/{documentCode}/items` | `<Core Service>` | Bearer JWT · Unit Scope | `<Kiểm tra mã hợp lệ theo danh mục và ghi nhận số lượng>` |
| 5 | `<Hủy chứng từ>` | `POST` | `/api/v1/documents/{documentCode}:cancel` | `<Core Service>` | Bearer JWT · Unit Scope | `<Chuyển trạng thái chứng từ sang Đã hủy>` |

---

## 2. ĐẶC TẢ CHI TIẾT INPUT / OUTPUT & PAYLOAD MẪU

### API `<STT>`: `<Tên API>` — `<METHOD> <Endpoint>`
- **System:** `<Tên service / thành phần xử lý>`
- **Mô tả:** `<Mô tả ngắn gọn mục đích nghiệp vụ của API>`
- **Auth & Data Scope:** `<Cơ chế xác thực (VD: Bearer JWT)>; Role: <Danh sách Role>; Data Scope: <Own / Unit / Hierarchy / Global (Anti-IDOR)>`
- **Idempotency:** `<Bắt buộc Header Idempotency-Key (UUIDv4) đối với thao tác ghi để chống trùng lặp khi retry>`

#### A. Input (`Request`)
| Location | Name | Type | Mandatory | Validation & Format | Description |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `Header` | `Authorization` | `string` | `Y` | `Bearer <jwt>` | Access token người dùng đang đăng nhập |
| `Header` | `Idempotency-Key` | `string (uuid)` | `Y` | UUID v4 | Khóa chống tạo trùng dữ liệu khi retry |
| `Body` | `createdBy` | `string` | `Y` | 4–20 ký tự | Mã người tạo (server đối chiếu theo token) |
| `Body` | `createdDate` | `string (date-time)` | `N` | ISO 8601 UTC | Thời điểm ghi nhận trên thiết bị (mặc định giờ server) |
| `Body` | `unitCode` | `string` | `Y` | `^[A-Z0-9-]{3,16}$` | Mã đơn vị thực hiện (`BR-01`) |
| `Body` | `categoryCode` | `string` | `Y` | Mã danh mục hợp lệ | Mã danh mục chính áp dụng |
| `Body` | `subCategoryCodes` | `array<string>` | `Y` | Tối thiểu 1 phần tử | Danh sách mã phân nhóm con |

#### B. Output (`Response`)
| Section | Name | Type | Mandatory | Nullable | Description |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `Envelope` | `statusCode` | `string` | `Y` | `N` | Mã kết quả nghiệp vụ (`"201"` khi tạo mới thành công) |
| `Envelope` | `message` | `string` | `Y` | `N` | Thông điệp trạng thái xử lý |
| `data` | `documentCode` | `string` | `Y` | `N` | Mã chứng từ được hệ thống tự sinh |
| `data` | `statusCode` | `string` | `Y` | `N` | Mã trạng thái (`"OPEN"`) |
| `data` | `statusName` | `string` | `Y` | `N` | Tên trạng thái hiển thị (`"Đang mở"`) |
| `data` | `createdBy` | `string` | `Y` | `N` | Mã người tạo |
| `data` | `createdName` | `string` | `Y` | `N` | Họ tên người tạo |
| `data` | `createdDate` | `string (date-time)` | `Y` | `N` | Thời điểm tạo (ISO 8601 UTC) |
| `data` | `categoryCode` | `string` | `Y` | `N` | Mã danh mục chính |
| `data` | `categoryName` | `string` | `Y` | `N` | Tên danh mục chính |
| `data` | `subCategories` | `array<object>` | `Y` | `N` | Danh sách phân nhóm (`subCategoryCode`, `subCategoryName`) |
| `data.subCategories[]` | `subCategoryCode` | `string` | `Y` | `N` | Mã phân nhóm |
| `data.subCategories[]` | `subCategoryName` | `string` | `Y` | `N` | Tên phân nhóm |

#### C. Payload Mẫu Ngay Sau Mô Tả API

**1. Request Payload Mẫu**
```http
POST /api/v1/documents
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json
Idempotency-Key: 91b2c3d4-e5f6-4789-a012-3456789abcde
```
```json
{
  "createdBy": "EMP-1001",
  "createdDate": "2026-01-15T08:30:00Z",
  "unitCode": "UNIT-01",
  "categoryCode": "CAT-A",
  "subCategoryCodes": ["SUB-01", "SUB-02"]
}
```

**2. Success Response Payload Mẫu (`201 Created`)**
```http
HTTP/1.1 201 Created
Location: /api/v1/documents/DOC-2026-0001
Content-Type: application/json
```
```json
{
  "statusCode": "201",
  "message": "Tạo chứng từ thành công",
  "data": {
    "documentCode": "DOC-2026-0001",
    "statusCode": "OPEN",
    "statusName": "Đang mở",
    "createdBy": "EMP-1001",
    "createdName": "Nguyễn Văn A",
    "createdDate": "2026-01-15T08:30:01Z",
    "categoryCode": "CAT-A",
    "categoryName": "Nhóm hàng A",
    "subCategories": [
      { "subCategoryCode": "SUB-01", "subCategoryName": "Phân nhóm 01" },
      { "subCategoryCode": "SUB-02", "subCategoryName": "Phân nhóm 02" }
    ]
  }
}
```

**3. Error Response Payload Mẫu (`403 Forbidden` & `422 Unprocessable Entity`)**
```http
HTTP/1.1 403 Forbidden
Content-Type: application/problem+json
```
```json
{
  "type": "https://api.example.com/errors/forbidden-unit-scope",
  "title": "Không có quyền tạo chứng từ tại đơn vị này",
  "status": 403,
  "detail": "Tài khoản EMP-1001 không thuộc phạm vi phân quyền của đơn vị UNIT-99.",
  "instance": "/api/v1/documents",
  "errorCode": "FORBIDDEN_UNIT_SCOPE",
  "traceId": "00-5aa92f3577b34da6a3ce929d0e0e4710-00f067aa0ba902b7-01"
}
```
```http
HTTP/1.1 422 Unprocessable Entity
Content-Type: application/problem+json
```
```json
{
  "type": "https://api.example.com/errors/active-document-exists",
  "title": "Đã tồn tại chứng từ đang mở",
  "status": 422,
  "detail": "Đơn vị UNIT-01 đang có chứng từ DOC-2026-0000 ở trạng thái Đang mở cho danh mục CAT-A.",
  "instance": "/api/v1/documents",
  "errorCode": "ACTIVE_DOCUMENT_EXISTS",
  "traceId": "00-6bb92f3577b34da6a3ce929d0e0e4722-00f067aa0ba902b7-01"
}
```

#### D. Quy tắc Nghiệp vụ (Business Rules)
| Mã BR | Tên Quy tắc | Mô tả |
| :---: | :--- | :--- |
| `BR-01` | Ràng buộc phạm vi đơn vị | Server chỉ cho phép tạo chứng từ với `unitCode` nằm trong danh sách đơn vị được gán cho tài khoản gọi API (`Anti-IDOR`). |
| `BR-02` | Không mở trùng chứng từ cùng danh mục | Tại cùng một `unitCode`, nếu đã tồn tại chứng từ trạng thái `OPEN` có giao nhau về `categoryCode` và `subCategoryCodes`, hệ thống từ chối tạo mới và trả `422`. |
