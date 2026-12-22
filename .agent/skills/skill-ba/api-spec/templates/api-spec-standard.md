# TEMPLATE ĐẶC TẢ API CHUẨN BA (API SPECIFICATION STANDARD)

> **Hệ thống / Phân hệ**: `<Tên hệ thống / phân hệ>`  
> **Phiên bản tài liệu**: `<v1.0>` | **Ngày cập nhật**: `<dd/mm/yyyy>`  
> **Người lập (BA)**: `<Họ tên · Vai trò>` | **Base URL**: `https://<domain>/api/v1`  
> **Chuẩn lỗi mặc định**: `RFC 9457 Problem Details (application/problem+json)`

---

## 1. TỔNG QUAN & DANH MỤC API (API CATALOG)

### 1.1. Quy ước chung
- **Định dạng dữ liệu**: `application/json`, mã hóa UTF-8.
- **Thời gian**: ISO 8601 UTC (`YYYY-MM-DDTHH:mm:ssZ`).
- **Quy ước đặt tên trường**: `camelCase` (nhất quán toàn bộ Request/Response).
- **Xác thực mặc định**: `Bearer <JWT_Access_Token>` qua Header `Authorization`.

### 1.2. Danh sách API tổng hợp

| STT | Mã API | Tên API | Method | Endpoint | Service xử lý | Màn hình / Trigger | Mô tả nghiệp vụ | Trạng thái |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | `API-01` | `<Tên nghiệp vụ>` | `GET` | `/api/v1/<resources>` | `<Backend Service>` | `<Màn hình / Hành động>` | `<Mô tả mục đích nghiệp vụ>` | `<Đề xuất mới / Hiện có>` |
| 2 | `API-02` | `<Tên nghiệp vụ>` | `POST` | `/api/v1/<resources>` | `<Backend Service>` | `<Màn hình / Hành động>` | `<Mô tả mục đích nghiệp vụ>` | `<Đề xuất mới / Hiện có>` |

---

## 2. CHI TIẾT ĐẶC TẢ TỪNG API (ENDPOINT + PAYLOAD MẪU)

---

### `[API-01]` `<METHOD> <Endpoint>` — `<Tên API>`

#### 2.1. Thông tin chung & Kiểm soát truy cập
| Hạng mục | Đặc tả chi tiết |
| :--- | :--- |
| **Service xử lý** | `<Tên service / backend>` |
| **Mục đích nghiệp vụ** | `<Mô tả ngắn gọn giá trị nghiệp vụ, luồng liên quan>` |
| **Authentication** | `<Bearer JWT / OAuth 2.0 / Public>` |
| **Role & Data Scope** | `<Danh sách Role được phép gọi + Phạm vi dữ liệu: Own / Unit / Hierarchy / Global (Anti-IDOR)>` |
| **Điều kiện trạng thái** | `<Trạng thái hợp lệ của thực thể trước khi gọi API, hoặc "Không ràng buộc">` |
| **Idempotency** | `<Bắt buộc header Idempotency-Key (UUIDv4) với POST/PATCH nhạy cảm / Không áp dụng với GET>` |
| **Rate Limit / SLA** | `<VD: 60 req/phút/user; P95 <= 500ms; Timeout 10s>` |

#### 2.2. Đặc tả Đầu vào (`Input`)
| Location | Field Name | Type | Mandatory | Validation & Format | Business Rule / Description | Example |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `Header` | `Authorization` | `string` | `Y` | `Bearer <jwt>` | Access token phiên đăng nhập | `Bearer eyJhbGci...` |
| `Header` | `Idempotency-Key` | `string (uuid)` | `Y` *(nếu ghi)* | UUID v4 | Chống trùng lặp khi retry/double-click | `8e6f1234-abcd-4678-ef01-23456789abcd` |
| `Path` | `<pathParam>` | `string` | `Y` | `<Regex / Max length>` | `<Ý nghĩa & ràng buộc>` | `<Giá trị minh họa>` |
| `Query` | `<queryParam>` | `integer` | `N` | `<Min/Max/Default>` | `<Ý nghĩa tham số lọc/phân trang>` | `1` |
| `Body` | `<bodyField>` | `string` | `Y` | `<Enum / Format / Range>` | `<Ý nghĩa & mã BR-xx liên quan>` | `"<Giá trị minh họa>"` |

#### 2.3. Đặc tả Đầu ra (`Output`)
| Section | Field Name | Type | Nullable | Description | Example |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `Envelope` | `success` | `boolean` | `N` | `true` nếu xử lý thành công | `true` |
| `Envelope` | `message` | `string` | `N` | Thông điệp kết quả ngắn gọn | `"Thành công"` |
| `Envelope` | `traceId` | `string` | `N` | Mã truy vết log xuyên suốt các service | `"00-4bf92f35...-01"` |
| `data` | `<field1>` | `string` | `N` | `<Mô tả ý nghĩa nghiệp vụ>` | `"<Giá trị minh họa>"` |
| `data.items[]` | `<nestedField>` | `string \| null` | `Y` | `<Mô tả phần tử trong mảng>` | `"<Giá trị minh họa>"` |

#### 2.4. Payload Mẫu Sau Mô Tả API *(BẮT BUỘC)*

**A. Request Payload Mẫu**
```http
<METHOD> <Endpoint>?<query_example>
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json
Idempotency-Key: 8e6f1234-abcd-4678-ef01-23456789abcd
```
```json
{
  "<field1>": "<giá_trị_minh_họa>",
  "<nestedArray>": [
    {
      "<itemField>": "<giá_trị_minh_họa>"
    }
  ]
}
```

**B. Response Thành Công Mẫu (`200 OK` / `201 Created`)**
```http
HTTP/1.1 200 OK
Content-Type: application/json
```
```json
{
  "success": true,
  "message": "Thành công",
  "traceId": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "data": {
    "<field1>": "<giá_trị_minh_họa>"
  }
}
```

**C. Bảng Ánh Xạ Lỗi & Error Payload Mẫu (`4xx / 5xx`)**

| HTTP Status | Error Code | Điều kiện kích hoạt | Hành vi UI / Thông báo đề xuất |
| :---: | :--- | :--- | :--- |
| `400` | `VALIDATION_ERROR` | Thiếu field bắt buộc hoặc sai định dạng | Viền đỏ field lỗi theo `invalidParams[]` |
| `401` | `UNAUTHENTICATED` | Token hết hạn hoặc không hợp lệ | Điều hướng về màn hình đăng nhập / làm mới token |
| `403` | `FORBIDDEN_SCOPE` | Không đủ Role hoặc truy cập ngoài Data Scope | Hiển thị cảnh báo *"Bạn không có quyền thao tác dữ liệu này"* |
| `404` | `RESOURCE_NOT_FOUND` | Không tìm thấy mã đối tượng | Hiển thị thông báo không tìm thấy dữ liệu |
| `409` | `CONFLICT_IDEMPOTENCY` | Trùng `Idempotency-Key` hoặc xung đột trạng thái đồng thời | Không tạo trùng; thông báo dữ liệu đã thay đổi, tải lại dữ liệu |
| `422` | `<BUSINESS_ERROR_CODE>` | Vi phạm quy tắc nghiệp vụ (`BR-01`, `BR-02`...) | Hiển thị popup/toast nguyên nhân chi tiết từ `detail` |
| `500` | `INTERNAL_ERROR` | Lỗi hệ thống không mong đợi | Hiển thị thông báo chung + nút Thử lại, ghi `traceId` |

*Mẫu Error Payload (`422 Unprocessable Entity` — chuẩn RFC 9457):*
```http
HTTP/1.1 422 Unprocessable Entity
Content-Type: application/problem+json
```
```json
{
  "type": "https://api.example.com/errors/<error-slug>",
  "title": "<Tiêu đề lỗi ngắn gọn>",
  "status": 422,
  "detail": "<Mô tả cụ thể lý do vi phạm nghiệp vụ để FE/QA đối chiếu>",
  "instance": "<Endpoint gây lỗi>",
  "errorCode": "<BUSINESS_ERROR_CODE>",
  "traceId": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01"
}
```

#### 2.5. Quy tắc Nghiệp vụ & Ràng buộc Kỹ thuật (Business Rules)
| Mã Quy tắc | Tên Quy tắc | Mô tả chi tiết |
| :---: | :--- | :--- |
| `BR-01` | `<Tên quy tắc 1>` | `<Mô tả điều kiện, phép tính, ràng buộc dữ liệu chính xác>` |
| `BR-02` | `<Tên quy tắc 2>` | `<Mô tả xử lý xung đột, fallback hoặc quyền hạn>` |
