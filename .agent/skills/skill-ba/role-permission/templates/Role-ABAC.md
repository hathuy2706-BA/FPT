# TEMPLATE PHÂN QUYỀN: ROLE-ABAC (ATTRIBUTE-BASED ACCESS CONTROL)

> **Chuẩn tham chiếu**: NIST SP 800-162 (*Guide to Attribute Based Access Control*) + OASIS XACML  
> **Khi nào dùng**: Quyền phụ thuộc đồng thời nhiều điều kiện ngữ cảnh động (thuộc tính user, loại/mức nhạy cảm dữ liệu, trạng thái nghiệp vụ, thời gian, vị trí/IP, thiết bị, hạn mức giao dịch) mà RBAC thuần gây *Role Explosion*.  
> **Khi nào KHÔNG nên dùng đơn lẻ**: Khi hệ thống nhỏ chỉ cần 3–5 vai trò tĩnh → dùng [`Role-RBAC.md`](Role-RBAC.md).

---

## PHẦN 1: CÁC BƯỚC THỰC HIỆN PHÂN QUYỀN ABAC (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Xác định 4 nhóm Thuộc tính (Attributes) | Liệt kê đầy đủ thuộc tính của **Subject** (Chủ thể), **Resource** (Tài nguyên), **Action** (Hành động) và **Environment** (Môi trường). |
| **Bước 2** | Chuẩn hóa Nguồn dữ liệu Thuộc tính (PIP) | Xác định nguồn tin cậy (Source of Truth) cho từng thuộc tính (IdP/JWT, Database, Asset/MDM, GeoIP/System Clock) và cơ chế đồng bộ. |
| **Bước 3** | Thiết kế Luật Chính sách (ABAC Policy Matrix) | Viết tập quy tắc logic kết hợp các thuộc tính (`IF Subject.X AND Resource.Y AND Env.Z THEN Permit/Deny`). |
| **Bước 4** | Xác định Kết quả Đánh giá & Combining Algorithm | Quy định xử lý đủ 4 trạng thái chuẩn XACML (`Permit`, `Deny`, `NotApplicable`, `Indeterminate`) bằng thuật toán **`Deny-Unless-Permit`** hoặc **`Deny-Overrides`**. |
| **Bước 5** | Đặc tả Kiến trúc Thực thi (PEP / PDP / PIP / PAP) & Obligations | Xác định điểm chặn (PEP), bộ quyết định (PDP), nghĩa vụ bắt buộc (**Obligations**) / khuyến nghị (**Advice**) trả về cho PEP, và xử lý `Indeterminate` (*Fail Closed*). |
| **Bước 6** | Đặc tả Audit, Truy vết Quyết định & Kiểm thử Ma trận | Log rõ thuộc tính nào đã dẫn tới quyết định `Permit`/`Deny`; test các tổ hợp biên. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Kiến trúc Thực thi ABAC (PEP – PDP – PIP – PAP) & Thuật toán Kết hợp Luật
2. **Hạng mục 2**: Từ điển Thuộc tính 4 Chiều (*Subject / Resource / Action / Environment*)
3. **Hạng mục 3**: Bảng Luật Chính sách ABAC (ABAC Policy / Decision Matrix)
4. **Hạng mục 4**: Quy tắc Xử lý Thiếu Thuộc tính & Bảo vệ Biên (`Fail Securely`)
5. **Hạng mục 5**: Quy tắc Nghiệp vụ (`BR-01, BR-02...`) & Hành vi UI/API
6. **Hạng mục 6**: Audit Log Quyết định & Checklist Kiểm thử Tổ hợp

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Kiến trúc Thực thi, 4 Trạng thái Quyết định & Thuật toán Kết hợp (NIST SP 800-162 / XACML)
- **PAP (Policy Administration Point)**: Nơi quản trị viên khai báo/duyệt luật ABAC.
- **PEP (Policy Enforcement Point)**: `[VD: API Gateway / Backend Middleware]` chặn 100% request và thực thi `Obligations`.
- **PDP (Policy Decision Point)**: `[VD: Embedded Policy Engine / Centralized AuthZ Service]` đánh giá luật và trả về 1 trong 4 kết quả chuẩn XACML:
  - **`Permit`**: Thỏa mãn chính sách cho phép.
  - **`Deny`**: Vi phạm chính sách từ chối.
  - **`NotApplicable`**: Không có chính sách nào khớp Target của request.
  - **`Indeterminate`**: Lỗi đánh giá (PIP timeout, thiếu thuộc tính bắt buộc, lỗi hàm).
- **PIP (Policy Information Point)**: Nguồn cung cấp giá trị thuộc tính thời gian thực.
- **Thuật toán giải quyết xung đột (Combining Algorithm)**: **`Deny-Unless-Permit`** *(khuyến nghị)* hoặc **`Deny-Overrides`** — Mọi kết quả `NotApplicable` / `Indeterminate` hoặc có ít nhất 1 luật `Deny` đều phải cho kết quả cuối cùng là **`Deny`** (*Fail Closed*).

---

### Hạng mục 2: Từ điển Thuộc tính 4 Chiều (Attribute Dictionary)

#### 2.1. Subject Attributes (Thuộc tính Chủ thể)
| Tên thuộc tính (`key`) | Kiểu dữ liệu | Giá trị hợp lệ / Ví dụ | Nguồn tin cậy (PIP) | Độ tươi dữ liệu (TTL) |
| :--- | :--- | :--- | :--- | :--- |
| `subject.user_id` | `string` | `"U10289"` | IdP / Access Token | Theo phiên |
| `subject.department` | `string` | `"FINANCE"`, `"RETAIL_OPS"` | HRIS / IdP Claims | Real-time / 15 phút |
| `subject.clearance_level` | `int` | `1` (Public) → `4` (Restricted) | IAM Directory | Real-time |
| `subject.assigned_units` | `string[]` | `["SHOP_HCM_01", "SHOP_HCM_02"]` | User Scope DB | 5 phút |
| `subject.approval_limit` | `decimal` | `50000000` (VND) | Policy DB | Real-time |

#### 2.2. Resource Attributes (Thuộc tính Tài nguyên)
| Tên thuộc tính (`key`) | Kiểu dữ liệu | Giá trị hợp lệ / Ví dụ | Nguồn tin cậy (PIP) |
| :--- | :--- | :--- | :--- |
| `resource.type` | `string` | `"PAYMENT_VOUCHER"`, `"CUSTOMER_PII"` | Resource DB |
| `resource.unit_id` | `string` | `"SHOP_HCM_01"` | Resource DB |
| `resource.owner_id` | `string` | `"U10289"` | Resource DB |
| `resource.classification` | `int` | `1`..`4` | Resource Metadata |
| `resource.status` | `enum` | `DRAFT`, `PENDING_APPROVAL`, `APPROVED`, `LOCKED` | Resource DB |
| `resource.amount` | `decimal` | `35000000` | Resource DB |

#### 2.3. Action & Environment Attributes (Hành động & Môi trường)
| Nhóm | Tên thuộc tính (`key`) | Kiểu dữ liệu | Giá trị hợp lệ / Ví dụ | Nguồn tin cậy |
| :---: | :--- | :--- | :--- | :--- |
| Action | `action.name` | `enum` | `READ`, `CREATE`, `UPDATE`, `APPROVE`, `EXPORT` | API Route Mapping |
| Environment | `env.request_time` | `datetime (UTC+7)` | Giờ hành chính `08:00–18:00` | System Server Clock |
| Environment | `env.network_zone` | `enum` | `CORP_VPN`, `INTERNAL_LAN`, `PUBLIC_INTERNET` | API Gateway / WAF |
| Environment | `env.device_managed` | `boolean` | `true` / `false` | MDM / Device Posture |

---

### Hạng mục 3: Bảng Luật Chính sách ABAC (Policy Matrix)

| Policy ID | Hiệu lực | Action | Điều kiện Subject | Điều kiện Resource | Điều kiện Environment | Mô tả nghiệp vụ |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| **POL-01** | `Permit` | `READ` | `resource.unit_id IN subject.assigned_units` AND `subject.clearance_level >= resource.classification` | `resource.type == "PAYMENT_VOUCHER"` | Bất kỳ | Nhân viên xem phiếu thuộc đơn vị mình và đủ cấp bảo mật. |
| **POL-02** | `Permit` | `UPDATE` | `subject.user_id == resource.owner_id` OR `resource.unit_id IN subject.assigned_units` | `resource.status == "DRAFT"` | `env.network_zone IN ["CORP_VPN", "INTERNAL_LAN"]` | Chỉ cho sửa bản nháp khi kết nối mạng nội bộ/VPN. |
| **POL-03** | `Permit` | `APPROVE` | `subject.department == "FINANCE"` AND `subject.user_id != resource.owner_id` AND `resource.amount <= subject.approval_limit` | `resource.status == "PENDING_APPROVAL"` | `env.device_managed == true` AND `08:00 <= env.request_time <= 18:00` | Duyệt chi trong hạn mức, không tự duyệt, trên thiết bị công ty trong giờ làm việc. |
| **POL-04** | `Deny` | `EXPORT` | Bất kỳ | `resource.classification >= 3` | `env.network_zone == "PUBLIC_INTERNET"` | **Chặn tuyệt đối** xuất dữ liệu nhạy cảm từ mạng công cộng. |

---

### Hạng mục 4: Obligations, Advice & Xử lý Thiếu Thuộc tính (`Fail Securely`)

#### 4.1. Obligations (Bắt buộc) & Advice (Tùy chọn) đi kèm Quyết định PDP
| Mã | Loại | Điều kiện kích hoạt | Chỉ thị PEP phải thực thi | Hành vi nếu PEP không thực thi được |
| :---: | :---: | :--- | :--- | :--- |
| **OBL-01** | **Obligation** *(Bắt buộc)* | `POL-03 (Permit APPROVE)` | Ghi bản ghi Audit Log bất biến kèm snapshot `approval_limit` và `device_managed`. | **Bắt buộc hủy quyết định `Permit` → Từ chối (`Deny` / `500`)** theo chuẩn XACML. |
| **OBL-02** | **Obligation** *(Bắt buộc)* | `Permit READ` trên `CUSTOMER_PII` | Mask trường `phone`/`national_id` nếu `subject.clearance_level < 3`. | **Từ chối trả dữ liệu**. |
| **ADV-01** | **Advice** *(Khuyến nghị)* | `Permit READ` ngoài giờ hành chính | Hiển thị banner nhắc nhở bảo mật trên UI. | Vẫn cho phép truy cập (không chặn request). |

#### 4.2. Xử lý `Indeterminate` & Ngoại lệ (`Fail Securely`)
| Tình huống ngoại lệ | Hành vi bắt buộc của PDP/PEP | Mã phản hồi |
| :--- | :--- | :--- |
| PIP timeout / không truy vấn được `subject.approval_limit` hoặc `device_managed` | Trả `Indeterminate` → ép về **`Deny` (`Fail Closed`)** | `HTTP 403` hoặc `503` (kèm cảnh báo ops) |
| Thuộc tính bị `null` hoặc sai kiểu dữ liệu | Không khớp bất kỳ luật `Permit` nào (`NotApplicable`) → ép **`Deny`** | `HTTP 403 Forbidden` |
| Client giả mạo gửi `subject.*` hoặc `env.request_time` trong payload/header | Bỏ qua hoàn toàn; PEP chỉ nhận thuộc tính từ **PIP/Token đã ký số & Server Clock** | Không tin cậy input client |

---

### Hạng mục 5: Quy tắc Nghiệp vụ (Business Rules)

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Ưu tiên từ chối (Deny-Overrides) | Khi nhiều chính sách cùng áp dụng cho một yêu cầu, chỉ cần 1 chính sách trả về `Deny` thì quyết định cuối cùng là `Deny`. |
| **BR-02** | Không suy diễn từ thuộc tính phía Client | Mọi thuộc tính `Subject` và `Environment` (IP, thời gian, đơn vị, hạn mức) phải được xác thực từ nguồn tin cậy phía máy chủ, nghiêm cấm đọc từ request body do trình duyệt/app gửi lên. |
| **BR-03** | Khớp toàn phần điều kiện | Mọi biểu thức trong một Policy ID liên kết bằng `AND` phải đồng thời đúng mới tạo ra kết quả `Permit`. |

---

### Hạng mục 6: Audit Log & Checklist Kiểm thử Tổ hợp

**Trường bắt buộc trong Audit Log**: `request_id`, `decision (PERMIT/DENY)`, `matched_policy_ids`, `subject_snapshot` (masked PII), `resource_id`, `action`, `env_snapshot (ip, time, device_managed)`, `latency_ms`.

**Checklist kiểm thử QA**:
- [ ] Kiểm thử bảng chân trị (Decision Table) cho mọi biên thuộc tính: `amount == limit`, `amount == limit + 1`, ngoài khung giờ, sai VPN.
- [ ] Kiểm thử `Deny-Overrides` / `Deny-Unless-Permit`: Tạo kịch bản vừa khớp `POL-01 (Permit)` vừa khớp `POL-04 (Deny)` → kết quả bắt buộc là `Deny`.
- [ ] Kiểm thử `Indeterminate` (`Fail Closed`): Giả lập dịch vụ PIP trả timeout/null → hệ thống phải từ chối thay vì cho qua.
- [ ] Kiểm thử `Obligation` Enforcement: Giả lập cơ chế ghi Audit Log (`OBL-01`) lỗi → PEP phải chặn không cho `APPROVE` thành công.
