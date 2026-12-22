# Bộ Mẫu Payload JSON & Error Contract Chuẩn Công Nghiệp

Sử dụng các mẫu dưới đây ngay sau phần bảng mô tả Input/Output của từng API. Thay thế dữ liệu giả định bằng giá trị nghiệp vụ thực tế của tính năng đang đặc tả (tuyệt đối không để `"string"`, `0`, hay `"example"` chung chung).

---

## 1. MẪU API LẤY DANH SÁCH & PHÂN TRANG (`GET`)

### 1.1. Offset Pagination (Dành cho Web Admin / Bảng tra cứu)
**Request**
```http
GET /api/v1/inventory-slips?shopCode=S001&status=OPEN&pageIndex=1&pageSize=20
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
        "slipCode": "KK-S001-20261222-001",
        "shopCode": "S001",
        "shopName": "FPT Shop 202 Nguyễn Thị Minh Khai",
        "categoryCode": "DT",
        "categoryName": "Điện thoại",
        "productTypes": [
          {
            "typeCode": "IPHONE",
            "typeName": "iPhone"
          }
        ],
        "statusCode": "OPEN",
        "statusName": "Mở",
        "createdBy": "123456",
        "createdByName": "Nguyễn Văn A",
        "createdAt": "2026-12-22T08:15:00Z"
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

### 1.2. Cursor Pagination (Dành cho Mobile App / Infinite Scroll / Dữ liệu lớn)
**Request**
```http
GET /api/v1/inventory-slips/KK-S001-20261222-001/discrepancies?limit=20&cursor=eyJpZCI6MTAyMH0=
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

**Response `200 OK`**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "itemCode": "SP000123",
        "itemName": "iPhone 15 Pro Max 256GB Titan Đen",
        "whsCode": "K01",
        "whsName": "Kho chính S001",
        "imei": "356789012345678",
        "countedQty": 4,
        "systemQty": 5,
        "deviationQty": -1,
        "explainedQty": 1,
        "reasonCode": "LOST_DISPLAY",
        "reasonName": "Thất thoát hàng trưng bày"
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
POST /api/v1/inventory-slips
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json
Idempotency-Key: 8e6f1234-abcd-4678-ef01-23456789abcd
```
```json
{
  "shopCode": "S001",
  "categoryCode": "DT",
  "productTypeCodes": ["IPHONE", "SAMSUNG"],
  "note": "Kiểm kê định kỳ tháng 12/2026"
}
```

**Response `201 Created`**
```http
HTTP/1.1 201 Created
Location: /api/v1/inventory-slips/KK-S001-20261222-002
Content-Type: application/json
Idempotency-Key: 8e6f1234-abcd-4678-ef01-23456789abcd
```
```json
{
  "success": true,
  "message": "Tạo phiếu kiểm kê thành công",
  "traceId": "00-8a12f3577b34da6a3ce929d0e0e4711-00f067aa0ba902b7-01",
  "data": {
    "slipCode": "KK-S001-20261222-002",
    "shopCode": "S001",
    "statusCode": "OPEN",
    "statusName": "Mở",
    "categoryCode": "DT",
    "categoryName": "Điện thoại",
    "productTypes": [
      { "typeCode": "IPHONE", "typeName": "iPhone" },
      { "typeCode": "SAMSUNG", "typeName": "Samsung" }
    ],
    "createdBy": "123456",
    "createdByName": "Nguyễn Văn A",
    "createdAt": "2026-12-22T09:00:00Z"
  }
}
```

---

## 3. MẪU API HÀNH ĐỘNG CHUYỂN TRẠNG THÁI (`POST ...:cancel` / `PATCH`)

**Request**
```http
POST /api/v1/inventory-slips/KK-S001-20261222-002:cancel
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Type: application/json
Idempotency-Key: c4f99102-1122-4a88-9c00-556677889900
```
```json
{
  "cancelReason": "Chọn nhầm ngành hàng khi khởi tạo phiếu"
}
```

**Response `200 OK`**
```json
{
  "success": true,
  "message": "Hủy phiếu kiểm kê thành công",
  "data": {
    "slipCode": "KK-S001-20261222-002",
    "shopCode": "S001",
    "statusCode": "CANCELLED",
    "statusName": "Đã hủy",
    "updatedBy": "123456",
    "updatedByName": "Nguyễn Văn A",
    "updatedAt": "2026-12-22T09:12:00Z"
  }
}
```

---

## 4. CHUẨN ERROR PAYLOAD (RFC 9457 PROBLEM DETAILS) & BẢNG ÁNH XẠ LỖI

Mọi phản hồi lỗi `4xx/5xx` trả về `Content-Type: application/problem+json` theo chuẩn RFC 9457, giữ nguyên 5 trường gốc (`type`, `title`, `status`, `detail`, `instance`) kèm 3 trường mở rộng nghiệp vụ (`errorCode`, `traceId`, `invalidParams`).

### 4.1. Bảng ánh xạ HTTP Status ↔ Canonical Code ↔ Tình huống BA
| HTTP Status | Canonical Code (Google AIP) | Khi nào trả về? |
| :---: | :--- | :--- |
| `400` | `INVALID_ARGUMENT` | Sai kiểu dữ liệu, JSON sai cú pháp, thiếu Header `Idempotency-Key` hoặc tham số bắt buộc |
| `401` | `UNAUTHENTICATED` | Thiếu Bearer Token, token hết hạn hoặc chữ ký token không hợp lệ |
| `403` | `PERMISSION_DENIED` | User không có Role/Permission thực hiện action (SoD) hoặc truy cập `shopCode` ngoài phạm vi phân quyền (Anti-IDOR) |
| `404` | `NOT_FOUND` | Không tìm thấy `slipCode`, `itemCode` hoặc `barcode` trong hệ thống |
| `409` | `ALREADY_EXISTS` / `ABORTED` | Trùng khóa `Idempotency-Key` đang xử lý hoặc tái sử dụng với payload khác; xung đột cập nhật đồng thời (Optimistic Lock) |
| `422` | `FAILED_PRECONDITION` | Payload đúng cú pháp nhưng vi phạm quy tắc nghiệp vụ (phiếu đã `CLOSED`, sản phẩm không thuộc ngành hàng của phiếu, IMEI đã quét trước đó) |
| `429` | `RESOURCE_EXHAUSTED` | Vượt giới hạn Rate Limit (trả kèm header `Retry-After`) |
| `500` / `503` | `INTERNAL` / `UNAVAILABLE` | Lỗi hệ thống nội bộ hoặc mất kết nối hệ thống tích hợp (ERP/PIM); tuyệt đối không lộ StackTrace |

### 4.2. Mẫu Error Payload `400 Bad Request` (Lỗi validation theo từng field)
```http
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json
```
```json
{
  "type": "https://api.internal.frt.vn/errors/validation-failed",
  "title": "Dữ liệu đầu vào không hợp lệ",
  "status": 400,
  "detail": "Một hoặc nhiều trường dữ liệu không đúng định dạng yêu cầu.",
  "instance": "/api/v1/inventory-slips",
  "errorCode": "VALIDATION_ERROR",
  "traceId": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "invalidParams": [
    {
      "field": "shopCode",
      "reason": "shopCode là trường bắt buộc và phải có độ dài từ 4 đến 10 ký tự."
    },
    {
      "field": "productTypeCodes",
      "reason": "Phải chọn ít nhất 1 mã loại hàng."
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
  "type": "https://api.internal.frt.vn/errors/forbidden-shop-scope",
  "title": "Không có quyền truy cập dữ liệu cửa hàng",
  "status": 403,
  "detail": "Tài khoản không được phân quyền thao tác trên phiếu kiểm kê của cửa hàng S002.",
  "instance": "/api/v1/inventory-slips/KK-S002-20261222-001",
  "errorCode": "FORBIDDEN_SHOP_SCOPE",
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
  "type": "https://api.internal.frt.vn/errors/invalid-category-item",
  "title": "Sản phẩm không thuộc ngành hàng kiểm kê",
  "status": 422,
  "detail": "Mã sản phẩm SP000999 (ngành hàng PK) không nằm trong ngành hàng DT của phiếu KK-S001-20261222-001.",
  "instance": "/api/v1/inventory-slips/KK-S001-20261222-001/scan",
  "errorCode": "ITEM_CATEGORY_MISMATCH",
  "traceId": "00-77c2f3577b34da6a3ce929d0e0e4799-00f067aa0ba902b7-01"
}
```

---

## 5. MẪU WEBHOOK / ASYNC CALLBACK PAYLOAD (KHI CÓ ĐỒNG BỘ BẤT ĐỒNG BỘ)

Khi hệ thống nguồn đẩy kết quả bất đồng bộ sang hệ thống đích (ví dụ: chốt phiếu kiểm kê sang ERP):

**Webhook Request (`POST` từ hệ thống gửi sang endpoint nhận)**
```http
POST https://erp.internal.frt.vn/webhooks/inventory-completed
Content-Type: application/json
X-Event-Id: evt_01JFX99887766
X-Signature-SHA256: t=1766394000,v1=5257a869e7ecebeda32affa62cdca3fa51cad7e77a0e56ff536d0ce8e108d8bd
```
```json
{
  "eventId": "evt_01JFX99887766",
  "eventType": "inventory.deviation_slip.completed",
  "occurredAt": "2026-12-22T09:40:00Z",
  "apiVersion": "v1",
  "data": {
    "deviationSlipCode": "XL-S001-20261222-001",
    "slipCode": "KK-S001-20261222-001",
    "shopCode": "S001",
    "completedBy": "998877",
    "completedAt": "2026-12-22T09:39:58Z"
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
> **Quy định retry webhook (nếu có)**: Hệ thống nhận trả về HTTP ngoài `2xx` hoặc timeout > `5s` → hệ thống gửi tự động retry theo Exponential Backoff (`1m`, `5m`, `15m`, `1h`), tối đa 5 lần trước khi đẩy vào Dead-Letter Queue (DLQ).
