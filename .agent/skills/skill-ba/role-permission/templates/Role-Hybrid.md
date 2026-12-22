# TEMPLATE PHÂN QUYỀN: ROLE-HYBRID (KIẾN TRÚC LAI ĐA TẦNG CHO HỆ THỐNG LỚN)

> **Chuẩn tham chiếu**: Enterprise Multi-Layer Authorization (AWS/GCP IAM + Microsoft Entra + Salesforce + Modern B2B SaaS)  
> **Khi nào dùng**: Hệ thống lớn, đa người thuê (Multi-Tenant B2B SaaS) hoặc hệ thống chuỗi nhiều cấp (Tập đoàn → Vùng → Chi nhánh → Cửa hàng) cần kết hợp cả **RBAC** (vai trò công việc), **ABAC/Data Scope** (phạm vi dữ liệu & ngữ cảnh), **SoD** (tách duyệt) và/hoặc **ReBAC** (chia sẻ cộng tác).

---

## PHẦN 1: CÁC BƯỚC THIẾT KẾ PHÂN QUYỀN HYBRID (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Phân tách Trách nhiệm theo 3 Tầng | Quyết định tầng nào xử lý việc gì để tránh chồng chéo: **Tầng 1 (API/Token Gate)**, **Tầng 2 (Functional RBAC + SoD)**, **Tầng 3 (Data Scope / ABAC / ReBAC)**. |
| **Bước 2** | Thiết kế Ranh giới Tenant / Đơn vị (Isolation Boundary) | Xác định khóa cô lập cao nhất (`tenant_id`, `company_code`, `shop_code`) và cơ chế lấy khóa từ session/token đã xác thực. |
| **Bước 3** | Xây Ma trận Chức năng Tầng 2 (`Role × Permission`) | Chuẩn hóa Role và danh sách quyền thao tác `O/X` theo chuẩn [`Role-RBAC.md`](Role-RBAC.md). |
| **Bước 4** | Đặc tả Bộ lọc Dữ liệu & Điều kiện Ngữ cảnh Tầng 3 | Xác định quyền nhìn/sửa ở mức **Bản ghi (Row-level)** và **Trường (Field-level)** qua ABAC hoặc ReBAC. |
| **Bước 5** | Thiết kế Quản trị Ủy quyền (Delegated Admin — nếu đa đơn vị/B2B) | Quy định quyền tự quản trị của Admin từng đơn vị/tenant mà không vượt rào sang tenant khác hay cấu hình toàn cục. |
| **Bước 6** | Đặc tả Thứ tự Đánh giá (Evaluation Pipeline), Fallback & Audit | Chốt luồng request đi qua các tầng, quy tắc *Deny-Overrides*, xử lý lỗi `401`/`403` và Audit Log liên tầng. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Sơ đồ Kiến trúc Phân quyền 3 Tầng (Multi-Layer Authorization Flow)
2. **Hạng mục 2**: Phân công Trách nhiệm giữa Các Mô hình (*Tầng 1 vs Tầng 2 vs Tầng 3*)
3. **Hạng mục 3**: Tầng 1 — Xác thực Token, OAuth2 Scopes & Conditional Access
4. **Hạng mục 4**: Tầng 2 — Functional RBAC Matrix & Ràng buộc SoD
5. **Hạng mục 5**: Tầng 3 — Data Scope (Row/Field-Level), ABAC Conditions & ReBAC Sharing
6. **Hạng mục 6**: Quy tắc Nghiệp vụ (`BR-01, BR-02...`), Delegated Admin & Checklist QA

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Kiến trúc Phân quyền 3 Tầng
```mermaid
flowchart LR
    Req([Request + JWT/Session]) --> L1["Tầng 1: API Gateway / PEP<br/>Verify Token, Scopes & Context"]
    L1 -->|Fail| E401["401 / 403"]
    L1 -->|Pass| L2["Tầng 2: Functional Gate<br/>RBAC (Role x Permission) + SoD"]
    L2 -->|X / Violate SoD| E403A["403 Forbidden"]
    L2 -->|O| L3["Tầng 3: Data & Policy Gate<br/>ABAC / Tenant Scope / ReBAC + Field Mask"]
    L3 -->|Out of Scope| E403B["403 Forbidden (Anti-IDOR)"]
    L3 -->|Allowed| OK([Thực thi nghiệp vụ & Audit Log])
```

---

### Hạng mục 2: Phân công Trách nhiệm giữa Các Mô hình

| Tầng kiểm soát | Mô hình áp dụng | Câu hỏi trả lời | Vị trí thực thi (Enforcement) |
| :--- | :--- | :--- | :--- |
| **Tầng 1 (Perimeter)** | OAuth2 Scopes + Conditional Access (ZTA) | *"Token có hợp lệ, đúng thiết bị/IP an toàn và có scope API này không?"* | API Gateway / IdP |
| **Tầng 2 (Function)** | Constrained RBAC + SoD | *"Vai trò của user có được bấm chức năng này và có vi phạm tách duyệt không?"* | Application Middleware / Service |
| **Tầng 3 (Data & Rule)** | ABAC + Data Scope (+ ReBAC nếu có chia sẻ) | *"User có được chạm vào bản ghi/trường dữ liệu cụ thể này tại thời điểm hiện tại không?"* | Domain Service / PDP / DB Policy (RLS) |

---

### Hạng mục 3: Tầng 1 — Token Claims & Conditional Context
- **Claims bắt buộc trong Access Token**: `sub` (`user_id`), `tenant_id` / `org_id`, `roles[]`, `unit_ids[]`, `scopes[]`, `auth_level` (MFA/SSO).
- **Điều kiện Perimeter**: `[VD: Các API quản trị/xuất dữ liệu tài chính yêu cầu MFA + IP nội bộ/VPN]`.

---

### Hạng mục 4: Tầng 2 — Functional RBAC & SoD Matrix

| Permission Code | Mô tả chức năng | `[TenantAdmin]` | `[UnitManager]` | `[Operator]` | `[Auditor]` | Ràng buộc Tầng 2 (SoD / Trạng thái) |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `[Sys_User_Manage]` | `[Quản lý user nội bộ tenant]` | `O` | `X` | `X` | `X` | `[Delegated Admin: chỉ quản lý user thuộc tenant mình]` |
| `[Biz_Order_Create]` | `[Tạo giao dịch / phiếu]` | `X` | `O` | `O` | `X` | `[—]` |
| `[Biz_Order_Approve]` | `[Duyệt giao dịch / phiếu]` | `X` | `O` | `X` | `X` | `[SoD: Người tạo != Người duyệt]` |
| `[Biz_Report_Export]` | `[Xuất báo cáo chi tiết]` | `O` | `O` | `X` | `O` | `[Ghi Audit Log bắt buộc]` |

---

### Hạng mục 5: Tầng 3 — Data Scope (Row/Field-Level) & ABAC/ReBAC

#### 5.1. Row-Level Data Scope (Cô lập Bản ghi)
| Role | Điều kiện lọc bản ghi bắt buộc tại Backend / DB | Phạm vi ngoại lệ (Chia sẻ ReBAC nếu có) |
| :--- | :--- | :--- |
| `TenantAdmin` | `record.tenant_id == token.tenant_id` | Toàn tenant, không thấy dữ liệu tenant khác |
| `UnitManager` | `record.tenant_id == token.tenant_id AND record.unit_id IN token.unit_ids` | Có thể xem bản ghi được chia sẻ qua ReBAC nếu có |
| `Operator` | `record.tenant_id == token.tenant_id AND record.unit_id IN token.unit_ids` | Hoặc `record.owner_id == token.sub` nếu chế độ Own |
| `Auditor` | `record.tenant_id == token.tenant_id` | Chỉ đọc (`READ-ONLY`), không sửa/xóa |

#### 5.2. Field-Level Security (Phân quyền Trường dữ liệu)
| Tài nguyên | Trường nhạy cảm | `[TenantAdmin]` | `[UnitManager]` | `[Operator]` | `[Auditor]` |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `Customer` | `phone`, `national_id` | Mask (`***789`) | Full | Mask (`***789`) | Mask (`***789`) |
| `Order` | `cost_price` (giá vốn) | Full | Ẩn (`null`) | Ẩn (`null`) | Full |

---

### Hạng mục 6: Quy tắc Nghiệp vụ & Checklist QA

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Thứ tự đánh giá Fail-Fast | Request bắt buộc qua đủ 3 tầng theo thứ tự Tầng 1 → Tầng 2 → Tầng 3; từ chối ngay ở tầng đầu tiên không thỏa mãn. |
| **BR-02** | Bất biến cô lập Tenant | `tenant_id` luôn trích xuất từ Token/Session đã xác thực ở máy chủ; mọi tham số `tenant_id` truyền từ query/body trái với Token bị từ chối `HTTP 403`. |
| **BR-03** | Ranh giới Delegated Admin | `TenantAdmin` chỉ được cấp các Role thuộc phạm vi tenant; không thể tự cấp quyền `PlatformSuperAdmin` hay xem dữ liệu tenant khác. |

**Checklist kiểm thử QA**:
- [ ] Test xuyên tầng: User có đúng Scope Tầng 1 và Role Tầng 2 (`O`), nhưng truy cập ID thuộc `tenant_id` hoặc `unit_id` khác ở Tầng 3 → phải trả `403`.
- [ ] Test Field-level leakage: Kiểm tra JSON Response thực tế của API khi đăng nhập bằng `Operator` → các trường `cost_price` không được tồn tại hoặc bị mask đúng quy định (không chỉ ẩn trên giao diện).
- [ ] Test Delegated Admin Escalation: `TenantAdmin` của Tenant A thử gọi API sửa user hoặc gán role cho Tenant B → phải bị chặn `403`.
