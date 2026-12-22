# CASE STUDY THỰC TẾ: MẪU MA TRẬN PHÂN QUYỀN APP INVENTORY ICT (FRT CONFLUENCE)

> **Nguồn kiểm chứng trực tiếp**: Confluence FPT Retail Workspace (`ICT` Space → `2. [ICT1] Kiểm kê` → `#Role & Permission - App Inventory ICT`, Page ID: `116021188`).  
> **Phạm vi trích xuất vào skill**: Chỉ giữ lại **phần thiết kế kiến trúc phân quyền tổng quát** (Ma trận `Role × Permission`, quy ước đặt tên quyền, ký hiệu `O/X`, `SoD`, `Data Scope`); không đưa dữ liệu danh sách chức danh/nhân sự riêng của tính năng vào skill.

---

## 1. MẪU THIẾT KẾ MA TRẬN PHÂN QUYỀN (MỤC 1 TRONG TÀI LIỆU GỐC)

### 1.1. Quy ước ký hiệu (Legend)
| Ký hiệu | Ý nghĩa |
| :---: | :--- |
| **`O`** | Người dùng có quyền thực hiện chức năng. |
| **`X`** | Người dùng không có quyền thực hiện chức năng. |

### 1.2. Cấu trúc Ma trận `Permission Name (EN) × Description × Roles × Note`
Tài liệu gốc thiết kế **4 Role** (`ShopEmployee`, `ShopManager`, `KSNB`, `Admin`) và **17 Permission Codes** chia theo 3 nhóm:

- **Quy ước đặt tên Permission (`Domain_Entity_[SubEntity]_Action`)**:
  - **Đăng nhập**: `Inventory_Login`
  - **Phiếu kiểm kê (`Inventory_Slip_*`)**: `Create`, `Detail_Update`, `Search`, `List`, `Detail_View`, `List_Filter`, `Complete` *(Đóng phiếu kiểm kê)*, `Cancel`
  - **Phiếu xử lý chênh lệch (`Inventory_Deviation_Slip_*`)**: `Create`, `Detail_Update`, `Search`, `List`, `Detail_View`, `List_Filter`, `Cancel`, `Complete` *(Hoàn tất xử lý chênh lệch)*

- **2 điểm thiết kế trọng tâm trong Ma trận**:
  1. **Điểm tách biệt nhiệm vụ (SoD / Hierarchy Gate)**: Trong 17 quyền, `ShopEmployee` có 16 quyền `O` và bị chặn duy nhất ở **`Inventory_Deviation_Slip_Complete` (`X`)**, với ghi chú: *"Chỉ có SM được hoàn tất phiếu kiểm kê (Đối với khối shop)"*; trong khi `ShopManager`, `KSNB`, `Admin` đều có `O`.
  2. **Ràng buộc Data Scope (ABAC nhẹ theo đơn vị/shop) ngay tại cột `Note`**:
     - Mọi thao tác tạo/sửa/tìm kiếm/xem/lọc/đóng/hủy đều khóa phạm vi theo shop (*"Load shop theo phân quyền shop của Nhân viên"*, *"Nhân viên thuộc shop nào chỉ thấy/tạo/điều chỉnh/hủy phiếu shop đó"*).
     - Quy định rõ quy tắc cộng tác trong cùng đơn vị tại `Inventory_Slip_Create`: *"Người tạo và người lưu có thể khác nhau nhưng phải thuộc cùng 1 shop"*.

---

## 2. MÔ HÌNH ĐÚC RÚT & ĐIỂM CẦN NÂNG CẤP KHI ÁP DỤNG CHO HỆ THỐNG MỚI

App Inventory ICT đang áp dụng **Hybrid: Constrained RBAC (4 Role × 17 Permission, có SoD ở bước Complete) + Unit-Scoped Data Isolation (theo Shop)**. Khi tham chiếu mẫu này cho hệ thống mới, BA nên bổ sung thêm 4 điểm:

1. **Tách rõ Data Scope cho từng Role**: Tránh viết chung *"Nhân viên thuộc shop nào chỉ thấy phiếu shop đó"* trên dòng mà `KSNB`/`Admin` cũng có quyền `O`; cần tách rõ `ShopEmployee`/`ShopManager` bị giới hạn theo shop quản lý, còn `KSNB`/`Admin` theo cụm/toàn hệ thống.
2. **Bổ sung trạng thái chứng từ (TBAC)**: Chỉ rõ ở trạng thái phiếu nào (`Mở`, `Đang xử lý`, `Đã đóng`, `Hoàn tất`, `Đã hủy`) thì quyền `Update` / `Complete` / `Cancel` mới có hiệu lực.
3. **Bổ sung Contract API & UI khi bị từ chối quyền**: Quy định rõ `HTTP 403 Forbidden` khi user cố gọi API phiếu của shop khác (Anti-IDOR) và hành vi ẩn/disable nút `Hoàn tất xử lý chênh lệch` trên UI đối với `ShopEmployee`.
4. **Quy định Audit Log cho hành động chốt/hủy**: Lưu `actor_id`, `role`, `target_id`, `timestamp` với `Complete`, `Cancel`.
