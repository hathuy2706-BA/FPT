# Bộ Mẫu Payload JSON & Error Contract Chuẩn Công Nghiệp

Sử dụng các mẫu dưới đây ngay sau phần bảng mô tả Input/Output của từng API. Khi áp dụng cho một tính năng cụ thể, thay thế các giá trị minh họa bằng dữ liệu nghiệp vụ thực tế của tính năng đó (không dùng `"string"`, `0`, hay `"test"`).

---

## 1. MẪU API LẤY DANH SÁCH & PHÂN TRANG (`GET`)

### 1.1. Offset Pagination (Dành cho màn hình bảng tra cứu)
**Request**
```http
GET /api/v1/documents?unitCode=UNIT-01&status=OPEN&pageIndex=1&pageSize=20
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
X-Request-ID: 7d9c2a10-4b3e-4e8a-9f12-112233445566
```

**Response `200 OK`**
```json
{
  "success": true,
  "message": "Success",
  "traceId": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "data": {
    "items": [
      {
        "documentCode": "DOC-2026-0001",
        "unitCode": "UNIT-01",
        "unitName": "Chi nhánh Trung tâm",
        "categoryCode": "CAT-A",
        "categoryName": "Nhóm hàng A",
        "subCategories": [
          {
            "subCategoryCode": "SUB-01",
            "subCategoryName": "Phân nhóm 01"
          }
        ],
        "statusCode": "OPEN",
        "statusName": "Đang mở",
        "createdBy": "EMP-1001",
        "createdByName": "Nguyễn Văn A",
        "createdAt": "2026-01-15T08:15:00Z"
      }
    ],
    "pagination": {
      "pageIndex": 1,
      "pageSize": 20,
      "totalCount": 42,
      "totalPages": 3
    }
  }
}
```

### 1.2. Cursor Pagination (Dành cho tải cuộn liên tục / dữ liệu lớn)
**Request**
```http
GET /api/v1/documents/DOC-2026-0001/items?limit=20&cursor=eyJpZCI6MTAyMH0=
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

**Response `200 OK`**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "itemCode": "ITEM-001",
        "itemName": "Sản phẩm mẫu 01",
        "warehouseCode": "WH-01",
        "warehouseName": "Kho chính",
        "serialNumber": "SN-9988776655",
        "actualQty": 4,
        "expectedQty": 5,
        "varianceQty": -1,
        "reasonCode": "DAMAGED",
        "reasonName": "Hư hỏng trong lưu trữ"
      }
    ],
    "nextCursor": "eyJpZCI6MTA0MH0=",
    "hasMore": true
  }
}
```

---

## 2. MẪU API TẠO MỚI CÓ IDEMPOTENCY (`POST` → `201 Created`)

**Request**
```http
POST /api/v1/documents
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json
Idempotency-Key: 8e6f1234-abcd-4678-ef01-23456789abcd
```
```json
{
  "unitCode": "UNIT-01",
  "categoryCode": "CAT-A",
  "subCategoryCodes": ["SUB-01", "SUB-02"],
  "note": "Tạo phiếu xử lý định kỳ tháng 01/2026"
}
```

**Response `201 Created`**
```http
HTTP/1.1 201 Created
Location: /api/v1/documents/DOC-2026-0002
Content-Type: application/json
Idempotency-Key: 8e6f1234-abcd-4678-ef01-23456789abcd
```
```json
{
  "success": true,
  "message": "Tạo phiếu thành công",
  "traceId": "00-8a12f3577b34da6a3ce929d0e0e4711-00f067aa0ba902b7-01",
  "data": {
    "documentCode": "DOC-2026-0002",
    "unitCode": "UNIT-01",
    "statusCode": "OPEN",
    "statusName": "Đang mở",
    "categoryCode": "CAT-A",
    "categoryName": "Nhóm hàng A",
    "subCategories": [
      { "subCategoryCode": "SUB-01", "subCategoryName": "Phân nhóm 01" },
      { "subCategoryCode": "SUB-02", "subCategoryName": "Phân nhóm 02" }
    ],
    "createdBy": "EMP-1001",
    "createdByName": "Nguyễn Văn A",
    "createdAt": "2026-01-15T09:00:00Z"
  }
}
```

---

## 3. MẪU API HÀNH ĐỘNG CHUYỂN TRẠNG THÁI (`POST ...:cancel` / `PATCH`)

**Request**
```http
POST /api/v1/documents/DOC-2026-0002:cancel
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json
Idempotency-Key: c4f99102-1122-4a88-9c00-556677889900
```
```json
{
  "cancelReason": "Chọn nhầm phân nhóm khi khởi tạo phiếu"
}
```

**Response `200 OK`**
```json
{
  "success": true,
  "message": "Hủy phiếu thành công",
  "data": {
    "documentCode": "DOC-2026-0002",
    "unitCode": "UNIT-01",
    "statusCode": "CANCELLED",
    "statusName": "Đã hủy",
    "updatedBy": "EMP-1001",
    "updatedByName": "Nguyễn Văn A",
    "updatedAt": "2026-01-15T09:12:00Z"
  }
}
```

---

## 4. CHUẨN ERROR PAYLOAD (RFC 9457 PROBLEM DETAILS) & BẢNG ÁNH XẠ LỖI

Mọi phản hồi lỗi `4xx/5xx` trả về `Content-Type: application/problem+json` theo chuẩn RFC 9457, gồm 5 trường gốc (`type`, `title`, `status`, `detail`, `instance`) và các trường mở rộng (`errorCode`, `traceId`, `invalidParams`).

### 4.1. Bảng ánh xạ HTTP Status ↔ Canonical Code ↔ Tình huống BA
| HTTP Status | Canonical Code | Khi nào trả về? |
| :---: | :--- | :--- |
| `400` | `INVALID_ARGUMENT` | Sai kiểu dữ liệu, JSON sai cú pháp, thiếu Header `Idempotency-Key` hoặc tham số bắt buộc |
| `401` | `UNAUTHENTICATED` | Thiếu Bearer Token, token hết hạn hoặc chữ ký token không hợp lệ |
| `403` | `PERMISSION_DENIED` | Tài khoản không có Role/Permission thực hiện action hoặc truy cập ngoài phạm vi đơn vị (Anti-IDOR) |
| `404` | `NOT_FOUND` | Không tìm thấy mã tài nguyên hoặc bản ghi trong hệ thống |
| `409` | `ALREADY_EXISTS` / `ABORTED` | Trùng `Idempotency-Key` đang xử lý hoặc tái sử dụng với payload khác; xung đột cập nhật đồng thời |
| `422` | `FAILED_PRECONDITION` | Payload đúng cú pháp nhưng vi phạm quy tắc nghiệp vụ (trạng thái không hợp lệ, dữ liệu không khớp điều kiện) |
| `429` | `RESOURCE_EXHAUSTED` | Vượt giới hạn Rate Limit (trả kèm header `Retry-After`) |
| `500` / `503` | `INTERNAL` / `UNAVAILABLE` | Lỗi hệ thống nội bộ hoặc gián đoạn dịch vụ phụ thuộc; tuyệt đối không lộ chi tiết nội bộ/StackTrace |

### 4.2. Mẫu Error Payload `400 Bad Request` (Lỗi validation theo từng field)
```http
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json
```
```json
{
  "type": "https://api.example.com/errors/validation-failed",
  "title": "Dữ liệu đầu vào không hợp lệ",
  "status": 400,
  "detail": "Một hoặc nhiều trường dữ liệu không đúng định dạng yêu cầu.",
  "instance": "/api/v1/documents",
  "errorCode": "VALIDATION_ERROR",
  "traceId": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "invalidParams": [
    {
      "field": "unitCode",
      "reason": "unitCode là trường bắt buộc và phải có độ dài từ 4 đến 16 ký tự."
    },
    {
      "field": "subCategoryCodes",
      "reason": "Phải chọn ít nhất 1 phân nhóm hợp lệ."
    }
  ]
}
```

### 4.3. Mẫu Error Payload `403 Forbidden` (Lỗi phân quyền / Anti-IDOR)
```http
HTTP/1.1 403 Forbidden
Content-Type: application/problem+json
```
```json
{
  "type": "https://api.example.com/errors/forbidden-unit-scope",
  "title": "Không có quyền truy cập dữ liệu đơn vị",
  "status": 403,
  "detail": "Tài khoản không được phân quyền thao tác trên dữ liệu của đơn vị UNIT-02.",
  "instance": "/api/v1/documents/DOC-2026-0001",
  "errorCode": "FORBIDDEN_UNIT_SCOPE",
  "traceId": "00-91a3f3577b34da6a3ce929d0e0e4788-00f067aa0ba902b7-01"
}
```

### 4.4. Mẫu Error Payload `422 Unprocessable Entity` (Vi phạm Business Rule)
```http
HTTP/1.1 422 Unprocessable Entity
Content-Type: application/problem+json
```
```json
{
  "type": "https://api.example.com/errors/invalid-business-state",
  "title": "Trạng thái chứng từ không hợp lệ",
  "status": 422,
  "detail": "Phiếu DOC-2026-0001 đã ở trạng thái CLOSED nên không thể ghi nhận thêm dữ liệu.",
  "instance": "/api/v1/documents/DOC-2026-0001/items",
  "errorCode": "DOCUMENT_ALREADY_CLOSED",
  "traceId": "00-77c2f3577b34da6a3ce929d0e0e4799-00f067aa0ba902b7-01"
}
```

---

## 5. MẪU WEBHOOK / ASYNC CALLBACK PAYLOAD (XỬ LÝ BẤT ĐỒNG BỘ)

Khi hệ thống gửi đẩy sự kiện bất đồng bộ sang hệ thống nhận:

**Webhook Request (`POST` từ hệ thống gửi sang endpoint nhận)**
```http
POST https://partner.example.com/webhooks/document-completed
Content-Type: application/json
X-Event-Id: evt_01JFX99887766
X-Signature-SHA256: t=1766394000,v1=5257a869e7ecebeda32affa62cdca3fa51cad7e77a0e56ff536d0ce8e108d8bd
```
```json
{
  "eventId": "evt_01JFX99887766",
  "eventType": "document.completed",
  "occurredAt": "2026-01-15T09:40:00Z",
  "apiVersion": "v1",
  "data": {
    "documentCode": "DOC-2026-0001",
    "unitCode": "UNIT-01",
    "completedBy": "EMP-2001",
    "completedAt": "2026-01-15T09:39:58Z"
  }
}
```

**Expected Receiver Ack (`200 OK`)**
```json
{
  "received": true,
  "eventId": "evt_01JFX99887766"
}
```
> **Quy định retry webhook**: Nếu hệ thống nhận trả về HTTP ngoài `2xx` hoặc timeout > `5s`, hệ thống gửi tự động retry theo Exponential Backoff (`1m`, `5m`, `15m`, `1h`), tối đa 5 lần trước khi đưa vào hàng đợi lỗi (DLQ).
