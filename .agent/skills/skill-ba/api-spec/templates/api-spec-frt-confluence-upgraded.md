# TEMPLATE NÂNG CẤP TỪ MẪU MÔ TẢ API CONFLUENCE FRT (6 CỘT + PAYLOAD)

> **Mục đích**: Chuyển đổi và chuẩn hóa các tài liệu mô tả API dạng bảng cũ (`STT | API | System | Mô tả API | Input | Output`) sang chuẩn BA đầy đủ — giữ được cấu trúc danh mục quen thuộc cho team FRT/FPT, đồng thời vá toàn bộ khoảng trống (`Method`, `Endpoint`, `Location`, `Validation`, `Auth/Data Scope`, `Error Mapping`, và **Payload JSON mẫu ngay sau mỗi API**).  
> **Case minh họa**: Chuẩn hóa mẫu từ mục `4. Mô tả API` — *Tài liệu App Kiểm kê (Confluence Page 136560902)*.

---

## 1. BẢNG DANH MỤC API TỔNG HỢP (NÂNG CẤP TỪ BẢNG 6 CỘT CONFLUENCE)

| STT | API | Method | Endpoint | System | Auth & Data Scope | Mô tả API |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | Đăng nhập ứng dụng | `POST` | `/api/v1/auth/login` | `FE / Auth` | Public (OTP 2FA) | Xác thực nhân viên bằng mã Inside, mật khẩu và mã OTP |
| 2 | Lấy thông tin nhân viên & danh sách shop | `GET` | `/api/v1/employees/{insideCode}` | `HRM / Auth` | Bearer JWT · Own | Trả thông tin nhân viên, chức danh và danh sách shop được phân quyền |
| 3 | Tạo phiếu kiểm kê | `POST` | `/api/v1/inventory-slips` | `BE SIM` | Bearer JWT · Shop Scope | Khởi tạo phiếu kiểm kê mới theo shop, ngành hàng, loại hàng |
| 4 | Quét / kiểm tra barcode sản phẩm | `POST` | `/api/v1/inventory-slips/{slipCode}/scan` | `BE SIM` | Bearer JWT · Shop Scope | Kiểm tra barcode/IMEI thuộc ngành hàng phiếu và ghi nhận số lượng quét |
| 5 | Hủy phiếu kiểm kê | `POST` | `/api/v1/inventory-slips/{slipCode}:cancel` | `BE SIM` | Bearer JWT · Shop Scope | Chuyển trạng thái phiếu kiểm kê từ `Mở`/`Đóng` sang `Hủy` |

---

## 2. ĐẶC TẢ CHI TIẾT INPUT / OUTPUT & PAYLOAD MẪU

### API 3: Tạo phiếu kiểm kê — `POST /api/v1/inventory-slips`
- **System:** `BE SIM`
- **Mô tả:** Khởi tạo phiếu kiểm kê mới ở trạng thái `OPEN` (`Mở`) cho cửa hàng theo ngành hàng và danh sách loại hàng đã chọn.
- **Auth & Data Scope:** `Bearer JWT`; `Role`: `ShopEmployee`, `ShopManager`, `KSNB`, `Admin`; `Data Scope`: `shopCode` phải nằm trong danh sách shop được phân quyền của tài khoản gọi API (trừ `KSNB`/`Admin`).
- **Idempotency:** Bắt buộc Header `Idempotency-Key` (`UUIDv4`) để tránh tạo trùng phiếu khi mạng yếu hoặc bấm đúp.

#### A. Input (`Request`)
| Location | Name | Type | Mandatory | Validation & Format | Description |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `Header` | `Authorization` | `string` | `Y` | `Bearer <jwt>` | Access token người dùng đang đăng nhập |
| `Header` | `Idempotency-Key` | `string (uuid)` | `Y` | UUID v4 | Khóa chống tạo trùng phiếu khi retry |
| `Body` | `createdBy` | `string` | `Y` | Mã nhân viên Inside (6–10 ký tự) | Mã nhân viên tạo phiếu (server đối chiếu theo token) |
| `Body` | `createdDate` | `string (date-time)` | `N` | ISO 8601 UTC | Thời điểm ghi nhận trên thiết bị (server dùng giờ server nếu không gửi) |
| `Body` | `shopCode` | `string` | `Y` | `^[A-Z0-9]{3,10}$` | Mã cửa hàng thực hiện kiểm kê (`BR-01`) |
| `Body` | `categoryCode` | `string` | `Y` | Mã ngành hàng tồn tại trong danh mục | Mã ngành hàng cần kiểm kê (VD: `"DT"`) |
| `Body` | `productTypes` | `array<string>` | `Y` | Tối thiểu 1 phần tử | Danh sách mã loại hàng cần kiểm kê (VD: `["IPHONE", "SAMSUNG"]`) |

#### B. Output (`Response`)
| Section | Name | Type | Mandatory | Nullable | Description |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `Envelope` | `statusCode` | `string` | `Y` | `N` | Mã kết quả nghiệp vụ (`"201"` khi tạo mới thành công) |
| `Envelope` | `message` | `string` | `Y` | `N` | Thông điệp trạng thái xử lý |
| `data` | `simCode` | `string` | `Y` | `N` | Số phiếu kiểm kê được hệ thống tự sinh |
| `data` | `statusCode` | `string` | `Y` | `N` | Mã trạng thái phiếu (`"OPEN"`) |
| `data` | `statusName` | `string` | `Y` | `N` | Tên trạng thái phiếu (`"Mở"`) |
| `data` | `createdBy` | `string` | `Y` | `N` | Mã nhân viên tạo phiếu |
| `data` | `createdName` | `string` | `Y` | `N` | Họ tên nhân viên tạo phiếu |
| `data` | `createdDate` | `string (date-time)` | `Y` | `N` | Thời điểm tạo phiếu (ISO 8601 UTC) |
| `data` | `categoryCode` | `string` | `Y` | `N` | Mã ngành hàng |
| `data` | `categoryName` | `string` | `Y` | `N` | Tên ngành hàng |
| `data` | `productTypes` | `array<object>` | `Y` | `N` | Danh sách loại hàng của phiếu (`typeCode`, `typeName`) |
| `data.productTypes[]` | `typeCode` | `string` | `Y` | `N` | Mã loại hàng |
| `data.productTypes[]` | `typeName` | `string` | `Y` | `N` | Tên loại hàng |

#### C. Payload Mẫu Ngay Sau Mô Tả API

**1. Request Payload Mẫu**
```http
POST /api/v1/inventory-slips
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json
Idempotency-Key: 91b2c3d4-e5f6-4789-a012-3456789abcde
```
```json
{
  "createdBy": "104288",
  "createdDate": "2026-12-22T08:30:00Z",
  "shopCode": "S001",
  "categoryCode": "DT",
  "productTypes": ["IPHONE", "SAMSUNG"]
}
```

**2. Success Response Payload Mẫu (`201 Created`)**
```http
HTTP/1.1 201 Created
Location: /api/v1/inventory-slips/SIM-S001-20261222-001
Content-Type: application/json
```
```json
{
  "statusCode": "201",
  "message": "Tạo phiếu kiểm kê thành công",
  "data": {
    "simCode": "SIM-S001-20261222-001",
    "statusCode": "OPEN",
    "statusName": "Mở",
    "createdBy": "104288",
    "createdName": "Trần Thị Thủy",
    "createdDate": "2026-12-22T08:30:01Z",
    "categoryCode": "DT",
    "categoryName": "Điện thoại",
    "productTypes": [
      { "typeCode": "IPHONE", "typeName": "iPhone" },
      { "typeCode": "SAMSUNG", "typeName": "Samsung" }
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
  "type": "https://api.internal.frt.vn/errors/forbidden-shop-scope",
  "title": "Không có quyền tạo phiếu tại cửa hàng này",
  "status": 403,
  "detail": "Nhân viên 104288 không thuộc phạm vi phân quyền của cửa hàng S099.",
  "instance": "/api/v1/inventory-slips",
  "errorCode": "FORBIDDEN_SHOP_SCOPE",
  "traceId": "00-5aa92f3577b34da6a3ce929d0e0e4710-00f067aa0ba902b7-01"
}
```
```http
HTTP/1.1 422 Unprocessable Entity
Content-Type: application/problem+json
```
```json
{
  "type": "https://api.internal.frt.vn/errors/active-slip-exists",
  "title": "Đã tồn tại phiếu kiểm kê đang mở",
  "status": 422,
  "detail": "Cửa hàng S001 đang có phiếu SIM-S001-20261222-000 ở trạng thái Mở cho ngành hàng DT.",
  "instance": "/api/v1/inventory-slips",
  "errorCode": "ACTIVE_INVENTORY_SLIP_EXISTS",
  "traceId": "00-6bb92f3577b34da6a3ce929d0e0e4722-00f067aa0ba902b7-01"
}
```

#### D. Quy tắc Nghiệp vụ (Business Rules)
| Mã BR | Tên Quy tắc | Mô tả |
| :---: | :--- | :--- |
| `BR-01` | Ràng buộc phạm vi cửa hàng | Server chỉ cho phép tạo phiếu với `shopCode` nằm trong danh sách shop được gán cho tài khoản gọi API (`Anti-IDOR`). |
| `BR-02` | Không mở trùng phiếu cùng ngành hàng | Tại cùng một `shopCode`, nếu đã tồn tại phiếu trạng thái `OPEN` có giao nhau về `categoryCode` và `productTypes`, hệ thống từ chối tạo mới và trả `422`. |
