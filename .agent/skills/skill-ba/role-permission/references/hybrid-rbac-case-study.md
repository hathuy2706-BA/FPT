# MẪU THIẾT KẾ MA TRẬN PHÂN QUYỀN HYBRID (RBAC + DATA SCOPE + SoD)

> **Phạm vi tài liệu**: Mẫu minh họa thiết kế kiến trúc phân quyền kết hợp cho hệ thống quản lý chứng từ đa đơn vị (`RBAC` + `SoD` + `Unit Data Scope`). Không gắn với bất kỳ doanh nghiệp hay dự án cụ thể nào.

---

## 1. MẪU THIẾT KẾ MA TRẬN PHÂN QUYỀN

### 1.1. Quy ước ký hiệu (Legend)
| Ký hiệu | Ý nghĩa |
| :---: | :--- |
| **`O`** | Người dùng có quyền thực hiện chức năng. |
| **`X`** | Người dùng không có quyền thực hiện chức năng. |

### 1.2. Cấu trúc Ma trận `Permission Name (EN) × Description × Roles × Note`
Thiết kế mẫu gồm **4 Role** (`UnitStaff`, `UnitManager`, `InternalAudit`, `SystemAdmin`) và tập Permission Codes chia theo nhóm nghiệp vụ:

- **Quy ước đặt tên Permission (`Domain_Entity_[SubEntity]_Action`)**:
  - **Đăng nhập**: `Core_Login`
  - **Chứng từ chính (`Document_Slip_*`)**: `Create`, `Detail_Update`, `Search`, `List`, `Detail_View`, `List_Filter`, `Complete`, `Cancel`
  - **Chứng từ xử lý bổ sung (`Document_Review_Slip_*`)**: `Create`, `Detail_Update`, `Search`, `List`, `Detail_View`, `List_Filter`, `Cancel`, `Complete`

- **2 điểm thiết kế trọng tâm trong Ma trận**:
  1. **Điểm tách biệt nhiệm vụ (SoD / Hierarchy Gate)**: `UnitStaff` được gán các quyền thao tác thường ngày (`O`) và bị chặn duy nhất ở **`Document_Review_Slip_Complete` (`X`)**, chỉ `UnitManager`, `InternalAudit`, `SystemAdmin` mới có quyền `O`.
  2. **Ràng buộc Data Scope (ABAC nhẹ theo đơn vị) ngay tại cột `Note`**:
     - Mọi thao tác tạo/sửa/tìm kiếm/xem/lọc/đóng/hủy đều khóa phạm vi theo đơn vị mà tài khoản được phân quyền (`record.unit_code IN user.assigned_units`).
     - Quy định rõ quy tắc cộng tác trong cùng đơn vị tại `Document_Slip_Create`: *"Người tạo và người lưu có thể khác nhau nhưng phải thuộc cùng 1 đơn vị"*.

---

## 2. ĐIỂM CẦN ĐẢM BẢO KHI ÁP DỤNG CHO HỆ THỐNG MỚI

Mô hình trên áp dụng **Hybrid: Constrained RBAC (có SoD ở bước Complete) + Unit-Scoped Data Isolation (theo đơn vị)**. Khi áp dụng mẫu này, BA cần bổ sung đủ 4 điểm:

1. **Tách rõ Data Scope cho từng Role**: Phân tách minh bạch `UnitStaff`/`UnitManager` bị giới hạn theo đơn vị được gán, còn `InternalAudit`/`SystemAdmin` theo vùng hoặc toàn hệ thống.
2. **Bổ sung trạng thái chứng từ (TBAC)**: Chỉ rõ ở trạng thái nào (`OPEN`, `IN_REVIEW`, `CLOSED`, `COMPLETED`, `CANCELLED`) thì quyền `Update` / `Complete` / `Cancel` mới có hiệu lực.
3. **Bổ sung Contract API & UI khi bị từ chối quyền**: Quy định rõ `HTTP 403 Forbidden` khi user cố gọi API chứng từ của đơn vị khác (Anti-IDOR) và hành vi ẩn/disable nút `Hoàn tất` trên UI đối với `UnitStaff`.
4. **Quy định Audit Log cho hành động chốt/hủy**: Lưu `actor_id`, `role`, `target_id`, `timestamp` với `Complete`, `Cancel`.
