# TEMPLATE PHÂN QUYỀN: ROLE-PBAC (POLICY-BASED ACCESS CONTROL / POLICY-AS-CODE)

> **Chuẩn tham chiếu**: Policy-as-Code Architecture (**Open Policy Agent / OPA Rego**, **AWS Cedar**, **Cerbos**)  
> **Khi nào dùng**: Hệ thống phân tán/microservices cần tách toàn bộ logic phân quyền ra khỏi mã nguồn ứng dụng thành chính sách khai báo tập trung, quản lý phiên bản qua Git, có unit test và kiểm chứng toán học/tĩnh trước khi phát hành.  
> **Phân biệt với ABAC**: ABAC là *mô hình logic* dùng thuộc tính; PBAC là *kiến trúc triển khai Policy-as-Code* tách rời Policy Lifecycle (viết – test – verify – deploy) khỏi vòng đời code ứng dụng.

---

## PHẦN 1: CÁC BƯỚC THỰC HIỆN PHÂN QUYỀN PBAC (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Xác định Topology Triển khai PDP | Chọn mô hình đặt Policy Engine: *Embedded Library* (nhúng trong service như Cedar Rust), *Sidecar* (OPA container cạnh app), hay *Centralized PDP Service*. |
| **Bước 2** | Định nghĩa Policy Schema (Principal – Action – Resource – Context) | Chuẩn hóa schema đầu vào/đầu ra bắt buộc cho mọi policy để tránh sai khác giữa các microservices. |
| **Bước 3** | Lập Danh mục Policy Statements (`Permit` / `Forbid`) | Đặc tả từng chính sách bằng ngôn ngữ tự nhiên kèm điều kiện chính xác để Dev/Security chuyển sang Rego hoặc Cedar. |
| **Bước 4** | Quy định Luật Kiểm chứng Tĩnh (Static Analysis & Guardrails) | Đặt các bất biến bảo mật phải chứng minh được bằng công cụ trước khi merge (VD: *không policy nào cho phép truy cập public dữ liệu nội bộ*). |
| **Bước 5** | Thiết kế Quy trình Vòng đời Policy (GitOps & Versioning) | Quy định review PR (BA + Security + Dev), bộ unit test policy bắt buộc, chiến lược rollback khi policy mới gây chặn nhầm. |
| **Bước 6** | Đặc tả Hiệu năng, Caching & Audit Decision Log | Đặt SLA độ trễ PDP (P95/P99), chiến lược fallback khi PDP lỗi, và log phiên bản `policy_bundle_version`. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Kiến trúc Policy Engine & Hợp đồng Input/Output (Authorization Contract)
2. **Hạng mục 2**: Schema Thực thể & Hành động Chuẩn hóa
3. **Hạng mục 3**: Danh mục Chính sách (`Permit` / `Forbid` Policy Catalog)
4. **Hạng mục 4**: Bất biến Kiểm chứng Bảo mật (Policy Invariants / Automated Reasoning)
5. **Hạng mục 5**: Quy trình Phát hành Policy & Quy tắc Nghiệp vụ (`BR-01, BR-02...`)
6. **Hạng mục 6**: SLA, Fallback & Decision Audit Log

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Kiến trúc Policy Engine & Hợp đồng Input/Output
- **Engine lựa chọn**: `[OPA (Rego) / AWS Cedar / Cerbos]`
- **Mô hình triển khai**: `[Embedded / Sidecar / Centralized Service]`
- **Authorization Request Contract**:
  - `principal`: `{ type, id, attributes }`
  - `action`: `{ type, id }`
  - `resource`: `{ type, id, attributes }`
  - `context`: `{ request_time, source_ip, risk_score, ... }`
- **Authorization Response Contract**:
  - `decision`: `ALLOW` | `DENY`
  - `determining_policies`: `["POL-ID"]`
  - `reasons / diagnostics`: Mã lý do chuẩn phục vụ debug & audit (không lộ ra user cuối ở production).

---

### Hạng mục 2: Schema Thực thể, Phân cấp (`in`) & Hành động Chuẩn hóa

| Thành phần | Namespace / Type | Thuộc tính bắt buộc | Quan hệ cha (`Parent Hierarchy` cho toán tử `in`) | Hành động hợp lệ (`Actions`) |
| :--- | :--- | :--- | :--- | :--- |
| **Principal** | `App::User` | `id: String`, `role: String`, `unit_id: String`, `is_active: Bool` | `in App::UserGroup` | `—` |
| **Principal** | `App::ServiceAccount` | `client_id: String`, `scopes: Set<String>` | `—` | `—` |
| **Resource** | `App::Folder` | `id: String`, `unit_id: String` | `in App::Workspace` | `view`, `share` |
| **Resource** | `App::Document` | `id: String`, `owner_id: String`, `unit_id: String`, `sensitivity: String` | `in App::Folder` | `view`, `edit`, `share`, `delete`, `export` |

---

### Hạng mục 3: Danh mục Chính sách (`Policy Catalog`)

| Policy ID | Loại (`permit` / `forbid`) | Đối tượng (`Principal`) | Hành động (`Action`) | Tài nguyên (`Resource`) | Điều kiện (`when / unless`) | Phiên bản |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| **PBAC-01** | `forbid` | `App::User` | `view`, `edit`, `export` | `App::Document` | `when { principal.is_active == false }` | `v1.0` |
| **PBAC-02** | `permit` | `App::User` | `view` | `App::Document` | `when { principal.unit_id == resource.unit_id }` | `v1.0` |
| **PBAC-03** | `permit` | `App::User` | `edit` | `App::Document` | `when { principal.id == resource.owner_id } unless { resource.sensitivity == "LOCKED" }` | `v1.0` |
| **PBAC-04** | `forbid` | `App::User` | `export` | `App::Document` | `when { resource.sensitivity == "CONFIDENTIAL" && context.is_vpn == false }` | `v1.0` |

#### 3.1. Policy Templates & Template-Linked Policies (Chuẩn AWS Cedar)
Khi cần cấp quyền lặp lại cho nhiều cặp `(User/Group, Resource/Folder)` mà không nhân bản hàng nghìn policy giống nhau:
- **Policy Template**: Chỉ cho phép placeholder ở **`?principal`** và **`?resource`** (không dùng placeholder cho `effect`, `action`, hay `when/unless`), đặt ở vế phải toán tử `==` hoặc `in`.
  ```cedar
  permit (
      principal in ?principal,
      action in [Action::"view", Action::"edit"],
      resource in ?resource
  ) unless {
      resource.sensitivity == "LOCKED"
  };
  ```
  *(Lưu ý ngữ nghĩa: `when { ... }` phải trả `true`; `unless { ... }` phải trả `false` chính sách mới có hiệu lực.)*

---

### Hạng mục 4: Bất biến Kiểm chứng Bảo mật (Policy Invariants)
*(Các quy tắc kiểm định tự động phải PASS 100% trong CI/CD trước khi đẩy bundle policy lên môi trường thật)*

| Mã Invariant | Phát biểu bất biến (Security Guarantee) | Cách kiểm chứng |
| :---: | :--- | :--- |
| **INV-01** | Tài khoản có `is_active == false` **không bao giờ** nhận được quyết định `ALLOW` trên bất kỳ `Resource` hay `Action` nào. | Formal verification (Cedar) / Rego exhaustive test |
| **INV-02** | Mọi `App::Document` có `sensitivity == "CONFIDENTIAL"` không thể được `export` khi `context.is_vpn == false`. | Policy Unit Test + Static Analyzer |
| **INV-03** | Service-to-service (`App::ServiceAccount`) chỉ được gọi các action nằm trong `scopes` được cấp. | Policy Unit Test |

---

### Hạng mục 5: Quy trình Phát hành Policy & Quy tắc Nghiệp vụ

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Ưu tiên `forbid` tuyệt đối | Trong mọi trường hợp, một câu lệnh `forbid` khớp điều kiện luôn ghi đè mọi câu lệnh `permit` (Deny-Overrides). |
| **BR-02** | Tách biệt Policy khỏi App Deploy | Thay đổi quy tắc phân quyền thực hiện qua cập nhật Policy Bundle (có version và chữ ký kiểm tra toàn vẹn), không cần build lại mã nguồn nghiệp vụ. |
| **BR-03** | Bắt buộc kiểm thử trước phát hành | Mỗi thay đổi Policy phải kèm tối thiểu 01 test case `ALLOW` (Happy Path) và 01 test case `DENY` (Boundary/Negative) và pass toàn bộ bộ Invariants. |

---

### Hạng mục 6: SLA, Fallback & Decision Audit Log

- **SLA đánh giá quyết định**: P95 `<= [X] ms`, P99 `<= [Y] ms`.
- **Chiến lược Fallback khi PDP không phản hồi**: **Fail Closed** (trả `DENY` / `HTTP 403` hoặc `503`), không dùng cache stale quá `[T] giây` cho các thao tác ghi/duyệt nhạy cảm.
- **Audit Log bắt buộc**: `decision_id`, `policy_bundle_version`, `principal_id`, `action`, `resource_id`, `decision`, `matched_policy_ids`, `timestamp`.
