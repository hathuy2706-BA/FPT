---
name: api-spec
description: >-
  Kỹ năng viết, chuẩn hóa và kiểm định Đặc tả API (API Specification) chuẩn chỉnh dành cho Business Analyst trong hệ sinh thái FPT (`skill-ba`).
  Tự động kích hoạt bất cứ khi nào người dùng yêu cầu: viết mô tả API, tạo API spec, nâng cấp bảng API Input/Output,
  bổ sung Request/Response Payload mẫu, thiết kế danh sách API cho URD/SRS/PRD/Confluence,
  review hoặc chuẩn hóa tài liệu API hiện có, đặc tả Error Codes (RFC 9457), phân trang, Idempotency hoặc Webhook.
---

# KỸ NĂNG ĐẶC TẢ API CHUẨN BA (`api-spec`)

> **Thuộc bộ kỹ năng**: `skill-ba` (Business Analysis Core)  
> **Chuẩn tham chiếu quốc tế**: OpenAPI 3.1 (JSON Schema 2020-12), Stripe API Reference, Google Cloud API Design Guide (AIP), Microsoft REST API Guidelines, RFC 9457 Problem Details  
> **Chuẩn nội bộ phối hợp**: [`role-permission`](../role-permission/SKILL.md) (Phân quyền & Anti-IDOR), [`ba-it` Playbook 08](../ba-it/playbooks/08_api_spec_sbs.md) (Bảng song song & xuất Google Sheets), [`skill-dev` API Standards](../../skill-dev/rfc9457-madr-standards/references/03-api-technical-documentation.md)

---

## 1. VÌ SAO BA KHÔNG ĐƯỢC CHỈ VIẾT BẢNG `INPUT / OUTPUT` PHẲNG?

Qua rà soát mẫu mô tả API thực tế trên hệ thống nội bộ (ví dụ mẫu bảng 6 cột `STT | API | System | Mô tả API | Input | Output` với bảng con `Name | Type | Mandatory | Description` trên Confluence), cách viết cũ thường gặp **6 lỗ hổng chí mạng** khiến Dev FE/BE và QA hiểu lệch khi triển khai:

1. **Thiếu HTTP Contract**: Không có `Method` (`GET/POST/PUT/PATCH/DELETE`), không có `Endpoint URL`, không phân biệt trường nào nằm ở `Header`, `Path`, `Query` hay `Body`.
2. **Thiếu Payload JSON mẫu sau mô tả**: Bảng trường phẳng ghi `Array` hoặc `Object` (ví dụ `Shop: Array -> ShopCode, ShopName`) mà không có JSON mẫu khiến FE/BE tự đoán cấu trúc lồng nhau, wrapper `data/meta`, hoặc cách biểu diễn `null`.
3. **Thiếu Error Handling & Business Rules**: Không quy định HTTP Status Code (`200/201/400/401/403/404/409/422/500`), không có Error Payload chuẩn, không gắn mã `BR-01, BR-02...`.
4. **Thiếu Bảo mật & Data Scope**: Không nêu cơ chế xác thực (`Bearer JWT`), `Role` được gọi và ràng buộc phạm vi dữ liệu (Anti-IDOR — ví dụ nhân viên shop A không được truyền `shopCode` của shop B).
5. **Thiếu Ràng buộc Vận hành**: API danh sách thiếu `Pagination / Filter / Sort`; API tạo/cập nhật/hủy thiếu `Idempotency-Key`, `State Guardrail` (trạng thái phiếu hợp lệ).
6. **Lỗi dữ liệu & thiếu nhất quán**: Sai kiểu dữ liệu (`String/Int/Datetime/Array/Boolean`), lẫn lộn `camelCase`/`PascalCase`, bỏ trống cột `Mandatory` hoặc `Description`, mô tả `Code` thành `Tên`.

**Nguyên tắc cốt lõi của `api-spec`**: Mọi API do BA đặc tả đều phải đạt chuẩn **Contract-First + Payload-Verified** — đọc xong là Dev FE/BE code được độc lập và QA viết được ngay test case Happy/Negative/Edge/Auth/Idempotency mà không phải hỏi lại.

---

## 2. QUY TRÌNH 6 BƯỚC VIẾT MÔ TẢ API CHUẨN CHỈNH BA

### Bước 1: Định danh API & Thiết kế HTTP Contract
Mỗi tài liệu đặc tả luôn bắt đầu bằng **Bảng Danh mục API Tổng hợp** (giữ nét trực quan của Confluence nội bộ nhưng bổ sung đủ cột kỹ thuật):
- **Các cột chuẩn**: `STT | Mã API | Tên API | Method | Endpoint | System xử lý | Màn hình / Trigger | Mô tả nghiệp vụ | Trạng thái`.
- **Quy chuẩn Endpoint (Google AIP + Microsoft + OpenAPI)**:
  - Dùng danh từ số nhiều, chữ thường, `kebab-case`: `/api/v1/inventory-slips`, `/api/v1/inventory-slips/{slipCode}/items`.
  - Không nhét động từ vào URL CRUD (`/getInventory` → sai; `GET /api/v1/inventory-slips/{slipCode}` → đúng).
  - Với hành động chuyển trạng thái không khớp CRUD thuần (như *đóng phiếu*, *hủy phiếu*, *hoàn tất*), dùng custom action sub-resource hoặc hậu tố `:` rõ ràng: `POST /api/v1/inventory-slips/{slipCode}/cancel` hoặc `POST /api/v1/inventory-slips/{slipCode}:cancel`.
  - Luôn gắn phiên bản API (`/api/v1/...`).

### Bước 2: Xác định Xác thực, Phân quyền & Cơ chế An toàn (Security & Reliability)
Ngay đầu mỗi API chi tiết, khai báo rõ 4 thông số kiểm soát:
1. **Authentication**: `Bearer JWT` / `OAuth 2.0` / `API Key` / `Public`.
2. **Authorization & Data Scope** *(đồng bộ `role-permission`)*: Role nào được gọi? Server phải đối chiếu phạm vi dữ liệu nào (`Own` / `Shop` / `Hierarchy` / `Global`) để chống **IDOR**?
3. **State Precondition (nếu có)**: API chỉ hợp lệ khi thực thể đang ở trạng thái nào (VD: chỉ cho quét barcode khi phiếu ở trạng thái `OPEN`; trả `422` hoặc `409` nếu phiếu đã `CLOSED`/`CANCELLED`).
4. **Idempotency & Rate Limit**: Thao tác tạo/ghi/thanh toán/hủy có yêu cầu header `Idempotency-Key: <UUIDv4>` để chống double-submit và retry trùng không?

### Bước 3: Đặc tả Tham số Đầu vào (`Input Specification`)
Không gộp chung mọi tham số không rõ vị trí. Tách rõ cột **`Location`** (`Header` | `Path` | `Query` | `Body`):

| Location | Field Name | Type | Mandatory | Validation & Format | Business Rule / Description | Example |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `Header` | `Authorization` | `string` | `Y` | `Bearer <jwt>` | Token đăng nhập hợp lệ | `Bearer eyJhbG...` |
| `Path` | `shopCode` | `string` | `Y` | `^[A-Z0-9]{4,10}$` | Mã shop thực hiện (`BR-01`: phải thuộc shop được phân quyền của user) | `"S001"` |
| `Body` | `items[].imei` | `string \| null` | `N` | 15 ký tự số nếu `isImei=true` | Số IMEI thiết bị; bắt buộc khi `isImei=true` | `"356789012345678"` |

**Quy chuẩn bắt buộc cho bảng Input:**
- **Đặt tên nhất quán**: Thống nhất `camelCase` cho JSON payload và query param (hoặc giữ `PascalCase` *chỉ khi* hệ thống legacy hiện hữu đang dùng toàn bộ `PascalCase` — tuyệt đối không trộn lẫn `ItemCode` và `itemName` trong cùng 1 API).
- **Kiểu dữ liệu chuẩn OpenAPI / JSON Schema**: Chỉ dùng `string`, `integer`, `number (decimal)`, `boolean`, `array<T>`, `object`, `string (date-time ISO 8601)`, `string (uuid)`, hoặc union `string | null`. Không viết sai chính tả (`Aray`, `Sting`).
- **Tường minh mảng & object lồng**: Dùng ký pháp `object.field` hoặc `array[].field` (hoặc cấp `Field level 1 / 2` khi làm bảng song song).
- **Không bỏ trống `Mandatory` và `Description`**: Mọi dòng đều phải ghi rõ `Y` hoặc `N` (hoặc `C` — Conditional kèm điều kiện).

### Bước 4: Đặc tả Dữ liệu Đầu ra (`Output Specification`)
Phân tách rõ **Envelope chuẩn** (`success`/`statusCode`, `message`, `traceId`, `meta` phân trang) và **`data` payload**:
- Với API trả danh sách (`GET` search/list): Bắt buộc đặc tả cấu trúc **Pagination** (Offset `pageIndex/pageSize/totalCount` cho màn hình bảng Admin, hoặc Cursor `nextCursor/hasMore/limit` cho Infinite Scroll/Mobile App).
- Nếu API nâng cấp từ hệ thống cũ hoặc có tích hợp đa hệ thống, gắn thêm cột `Trạng thái` (`Hiện có` | `Cần mở rộng` | `Đề xuất mới`) để Dev biết phần nào đã chạy, phần nào cần code thêm.

### Bước 5: Bổ sung Payload Mẫu Đầy Đủ Ngay Sau Mô Tả API *(BẮT BUỘC)*
**Sau mỗi phần bảng mô tả Input/Output của một API, BẮT BUỘC phải xuất ngay khối `Payload Mẫu` gồm đủ 3 nhóm** (tham khảo chi tiết mẫu JSON tại [`references/payload-and-error-patterns.md`](references/payload-and-error-patterns.md)):

1. **Request Payload Sample**:
   - Ghi rõ dòng `METHOD /endpoint?query=...` + Headers quan trọng + Body JSON hoàn chỉnh, dữ liệu mẫu **có ngữ cảnh thật** (không dùng `"string"`, `0`, `"test"`).
2. **Success Response Payload Sample**:
   - Ghi rõ HTTP Status (`200 OK`, `201 Created` kèm `Location` header, hoặc `204 No Content`) + Body JSON đầy đủ khớp 100% với bảng Output (kể cả cấu trúc object/array lồng nhau và `null` nếu có).
3. **Error Mapping Table & Error Payload Samples**:
   - Bảng ánh xạ tối thiểu các kịch bản lỗi nghiệp vụ & kỹ thuật: `HTTP Status | Error Code | Điều kiện kích hoạt | Thông báo gợi ý UI`.
   - Kèm tối thiểu **1–2 Error Payload mẫu chuẩn RFC 9457 (`application/problem+json`)** (hoặc Error Envelope chuẩn của dự án nếu là hệ thống legacy đang cố định envelope) cho các lỗi điển hình như `400/422` (validation / sai trạng thái) và `403/404/409` (không đủ quyền shop / không tìm thấy / trùng idempotency).
4. **Webhook / Async Callback Payload** *(nếu API xử lý bất đồng bộ)*:
   - Nêu rõ `eventId`, `eventType`, `timestamp`, `data`, cơ chế chữ ký xác thực (`X-Signature`) và retry policy.

### Bước 6: Quy tắc Nghiệp vụ, Non-Functional & Tự Kiểm Định (Self-Audit Gate)
- **Business Rules**: Liệt kê dưới dạng bảng hoặc danh sách dùng đúng định dạng **`BR-01`, `BR-02`, ...** (không gắn tiền tố, reset lại từ `BR-01` cho mỗi tính năng/API độc lập).
- **Non-Functional & Edge Cases**: Timeout SLA, Retry & Exponential Backoff, Giới hạn kích thước/tần suất (Rate Limit), Offline/Sync queue (nếu là Mobile App).
- **Checklist kiểm định trước khi bàn giao**:
  - [ ] Mọi API đều có đủ `Method`, `Endpoint`, `System`, `Auth/Role/Data Scope`?
  - [ ] Bảng `Input` tách rõ `Header / Path / Query / Body` và không bỏ trống `Mandatory`, `Type`, `Description`?
  - [ ] Kiểu dữ liệu và naming convention (`camelCase` hoặc chuẩn hệ thống) nhất quán 100%, không lỗi chính tả?
  - [ ] Ngay sau phần mô tả bảng của mỗi API đều có **Request Payload + Success Response Payload + Error Payloads** khớp từng field với bảng mô tả?
  - [ ] Đã kiểm tra Anti-IDOR, Idempotency cho lệnh ghi, Pagination cho lệnh danh sách, và chuẩn lỗi RFC 9457?
  - [ ] Nếu xuất ra `.doc`/`.docx`: tuân thủ font `Times New Roman` (`13pt` nội dung/bảng, `16/15/14pt Bold` tiêu đề, bảng ≤ 100% chiều rộng trang) và chạy `audit_deliverable.py` đạt 0 lỗi?

---

## 3. ĐIỀU PHỐI TEMPLATE & TÀI LIỆU THAM KHẢO

Chọn đúng template/tài liệu theo nhu cầu đầu ra của người dùng:

| Tình huống sử dụng | Tài liệu cần đọc & áp dụng | Ghi chú phối hợp |
| :--- | :--- | :--- |
| **Viết API Spec chuẩn cho tính năng mới / SRS / Tech Spec / Confluence** | [`templates/api-spec-standard.md`](templates/api-spec-standard.md) | Đầy đủ nhất: Danh mục + Auth/Scope + Bảng Input/Output + Payload Request/Success/Error + BR + NFR |
| **Nâng cấp từ bảng mô tả API kiểu cũ (6 cột FRT Confluence)** | [`templates/api-spec-frt-confluence-upgraded.md`](templates/api-spec-frt-confluence-upgraded.md) | Giữ cấu trúc bảng quen thuộc cho team FRT, vá đủ Method/Endpoint/Validation/Payload JSON & Error |
| **Tra cứu chuẩn quốc tế & quy tắc thiết kế (OpenAPI 3.1, Stripe, Google AIP, Microsoft)** | [`references/enterprise-api-standards.md`](references/enterprise-api-standards.md) | Dùng khi cần giải thích lý do chuẩn hóa hoặc chọn pattern cho hệ thống lớn |
| **Lấy mẫu Payload JSON (Pagination, Idempotency, RFC 9457 Error, Webhook)** | [`references/payload-and-error-patterns.md`](references/payload-and-error-patterns.md) | Copy-paste & tùy biến payload chuẩn, tránh sai cấu trúc JSON |
| **Cần bảng Request \| Response song song & đẩy lên Google Sheets** | [`../ba-it/playbooks/08_api_spec_sbs.md`](../ba-it/playbooks/08_api_spec_sbs.md) | Chuyển sang `ba-it` Playbook 08 & `gsheets_sbs_api_builder.py` khi xuất Google Sheets |
| **Cần nhúng mục Đặc tả API vào URD/PRD `.doc` chuẩn FPT** | [`../ba-senior/SKILL.md`](../ba-senior/SKILL.md) | Giữ layout/CSS gốc, `Times New Roman`, chạy `audit_deliverable.py` sau khi xuất |
