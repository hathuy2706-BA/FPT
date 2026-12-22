# CASE STUDY THỰC TẾ: PHÂN QUYỀN APP INVENTORY ICT (FRT CONFLUENCE)

> **Nguồn kiểm chứng trực tiếp**: Confluence FPT Retail Workspace (`ICT` Space → `2. [ICT1] Kiểm kê` → `#Role & Permission - App Inventory ICT`, Page ID: `116021188`, cập nhật lần cuối: `Mar 13, 2023`).  
> **Mục đích**: Làm tư liệu tham chiếu chuẩn nội bộ về cách đặc tả phân quyền cho các ứng dụng vận hành chuỗi cửa hàng/kho và rút ra các nguyên tắc nâng cấp cho hệ thống mới.

---

## 1. CẤU TRÚC TÀI LIỆU GỐC TRÊN CONFLUENCE

Tài liệu gốc được tổ chức thành **1 bảng Quy ước** và **4 Mục chính**:

### 1.1. Quy ước ký hiệu (Legend)
| Ký hiệu | Ý nghĩa |
| :---: | :--- |
| **`O`** | Người dùng có quyền thực hiện chức năng. |
| **`X`** | Người dùng không có quyền thực hiện chức năng. |

### 1.2. Mục 1 — Ma trận Phân quyền Chức năng (`Role × Permission Name × Note`)
Tài liệu định nghĩa **4 Role** và **17 Permission Codes** chia làm 3 nhóm:

- **4 Role nghiệp vụ**:
  1. `ShopEmployee` — Nhân viên shop
  2. `ShopManager` — Quản lý shop
  3. `KSNB` — Kiểm soát nội bộ
  4. `Admin` — Admin hệ thống

- **Quy ước đặt tên Permission (`Domain_Entity_[SubEntity]_Action`)**:
  - **Đăng nhập**: `Inventory_Login`
  - **Nhóm Phiếu kiểm kê (`Inventory_Slip_*`)**: `Create`, `Detail_Update`, `Search`, `List`, `Detail_View`, `List_Filter`, `Complete` *(Đóng phiếu kiểm kê)*, `Cancel`
  - **Nhóm Phiếu xử lý chênh lệch (`Inventory_Deviation_Slip_*`)**: `Create`, `Detail_Update`, `Search`, `List`, `Detail_View`, `List_Filter`, `Cancel`, `Complete` *(Hoàn tất xử lý chênh lệch)*

- **2 điểm kiến trúc quan trọng ẩn trong Ma trận**:
  1. **Điểm tách biệt nhiệm vụ (SoD / Hierarchy Gate)**: Trong toàn bộ 17 quyền, `ShopEmployee` có 16 quyền `O` và **duy nhất 1 quyền `X` tại `Inventory_Deviation_Slip_Complete`** (*Hoàn tất xử lý chênh lệch*), với ghi chú: *"Chỉ có SM được hoàn tất phiếu kiểm kê (Đối với khối shop)"*. Trong khi `ShopManager`, `KSNB`, `Admin` đều có quyền `O`.
  2. **Ràng buộc Data Scope (ABAC nhẹ theo `Shop`) tại cột `Note`**:
     - Mọi thao tác tạo/sửa/tìm kiếm/xem/lọc/đóng/hủy đều bị khóa phạm vi theo cửa hàng: *"Load shop theo phân quyền shop của Nhân viên"*, *"Nhân viên thuộc shop nào chỉ thấy/tạo/điều chỉnh/hủy phiếu shop đó"*.
     - **Business Rule cộng tác cùng shop**: Tại `Inventory_Slip_Create` ghi rõ: *"Người tạo và người lưu có thể khác nhau nhưng phải thuộc cùng 1 shop"*.

### 1.3. Mục 2, 3, 4 — Mapping Danh tính gán Role theo Môi trường & Giai đoạn Rollout
Đây là điểm rất thực tế của hệ thống doanh nghiệp lớn tích hợp HRIS (`Inside`):

| Môi trường / Phiên bản | Cách gán cho `ShopEmployee` & `ShopManager` | Cách gán cho `KSNB` & `Admin` |
| :--- | :--- | :--- |
| **Mục 2: `DEV - CI - UAT`** | Map theo **Mã chức danh HR (`Job Title`)** — VD `ShopEmployee` gồm `00934`, `00010`, `00444`, `00013`, `00675`, `00446`, `00098`, `00101`, `00445`, `00007`, `00449`; `ShopManager` gồm `00671`, `00005`, `00448`, `00004`, `00447` (bao gồm cả mã thử việc/học việc `_APR`). | Map theo **Mã chức danh HR (`Job Title`)** — VD `KSNB`: `00292`, `00358`, `00375`; `Admin`: `00820`, `00841`, `00269`, `00262`, `00676`, `00845`. |
| **Mục 3: `PROD (14/02/2023)`** | **Pilot Whitelist theo Mã nhân viên (Inside User ID)** — liệt kê đích danh các nhân sự thử nghiệm đầu tiên. | Giữ nguyên map theo **Mã chức danh (`Job Title`)**. |
| **Mục 4: `PROD (14/03/2023)`** | **Pilot mở rộng theo từng Shop (`NVShop: <Tên shop>`, `QLShop: <Tên shop>`)** cho 11 cửa hàng khu vực HCM; một số nhóm cũ bị gạch ngang (thu hồi/thay thế). | Giữ nguyên map theo **Mã chức danh (`Job Title`)**, bổ sung thêm `01061 - Phó phòng Tổng đài 87333` cho `Admin`. |

---

## 2. PHÂN TÍCH MÔ HÌNH THỰC TẾ ĐANG DÙNG TRONG TÀI LIỆU

Từ cấu trúc trên, App Inventory ICT đang áp dụng **Kiến trúc lai 3 lớp**:
1. **Flat + Constrained RBAC**: 4 Role × 17 Permission (`O/X`), tách bước chốt hoàn tất chênh lệch cho `ShopManager` trở lên.
2. **HR Attribute-Driven Role Assignment**: Gán Role tự động thông qua thuộc tính `Job Title` (mã chức danh Inside) và `Shop` (chi nhánh công tác).
3. **Shop-Scoped Data Isolation + Feature Pilot Whitelist**: Ràng buộc dữ liệu theo từng shop (`Note`) và dùng whitelist theo `User ID + Shop` để rollout từng đợt trên PROD.

---

## 3. ĐIỂM CẦN NÂNG CẤP KHI BA ÁP DỤNG CHO HỆ THỐNG MỚI

Khi tham chiếu mẫu App Inventory ICT để viết đặc tả cho dự án mới, BA nên bổ sung thêm 5 điểm còn thiếu trong tài liệu gốc:

1. **Làm rõ Data Scope cho `KSNB` và `Admin`**: Tài liệu gốc ghi *"Nhân viên thuộc shop nào chỉ thấy phiếu shop đó"* cho cả dòng có `O` ở `KSNB`/`Admin` — dễ gây hiểu nhầm `KSNB` có xem được **tất cả các shop trong khu vực phụ trách** hay không. Cần tách cột/mục **Data Scope theo từng Role** (`ShopEmployee`: chỉ shop mình; `ShopManager`: các shop quản lý; `KSNB`: cụm/toàn hệ thống; `Admin`: toàn hệ thống).
2. **Thay "gạch ngang trên Wiki" bằng bảng Lịch sử Cấp/Thu hồi quyền có cấu trúc**: Ghi rõ `Trạng thái (Active/Revoked)`, `Ngày hiệu lực`, `Lý do`, thay vì định dạng gạch ngang hoặc tô màu đỏ/xanh dễ bị mất khi copy/export.
3. **Đưa danh sách User Pilot về bảng cấu hình động / IAM**: Không hardcode hàng trăm dòng nhân sự trong tài liệu đặc tả nghiệp vụ; tài liệu BA chỉ nên quy định **Cơ chế cấu hình (Rule & Nguồn đồng bộ Inside)** và dẫn link tới cấu hình/file vận hành.
4. **Bổ sung trạng thái chứng từ (TBAC)**: Chỉ rõ ở trạng thái phiếu nào (`Mở`, `Đang xử lý`, `Đã đóng`, `Hoàn tất`, `Đã hủy`) thì nút `Update` / `Complete` / `Cancel` mới có hiệu lực.
5. **Bổ sung Contract API & UI khi bị từ chối quyền**: Quy định rõ HTTP `403 Forbidden` khi user cố gọi API phiếu của shop khác (Anti-IDOR) và hành vi ẩn/disable nút `Hoàn tất xử lý chênh lệch` trên app đối với `ShopEmployee`.
