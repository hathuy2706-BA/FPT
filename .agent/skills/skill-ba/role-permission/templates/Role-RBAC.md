# TEMPLATE PHÂN QUYỀN: ROLE-RBAC (ROLE-BASED ACCESS CONTROL)

> **Chuẩn tham chiếu**: **ANSI/INCITS 359-2012** (Core RBAC, Hierarchical RBAC, Static Separation of Duty, Dynamic Separation of Duty) + OWASP Authorization Cheat Sheet  
> **Khi nào dùng**: Hệ thống nghiệp vụ có vai trò công việc ổn định theo chức năng (ERP, CRM, Kho/Kiểm kê, CMS, Back-office).  
> **Khi nào KHÔNG nên dùng đơn lẻ**: Khi phát sinh quá nhiều biến thể theo thuộc tính động (giờ giấc, hạn mức, IP) → chuyển sang [`Role-ABAC.md`](Role-ABAC.md) hoặc [`Role-Hybrid.md`](Role-Hybrid.md).

---

## PHẦN 1: CÁC BƯỚC THỰC HIỆN PHÂN QUYỀN RBAC (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Xác định thành phần RBAC theo ANSI/INCITS 359 | Chọn mức chuẩn: **Core RBAC** (kèm *Session*), **Hierarchical RBAC** (*General* đa kế thừa hay *Limited* cây đơn), **SSD** (Static SoD) và **DSD** (Dynamic SoD theo Session). |
| **Bước 2** | Chuẩn hóa Danh mục Vai trò (Role Catalog) | Gom nhóm trách nhiệm thành các `Role Code` tinh gọn, tránh *Role Explosion* (không tạo role theo tên người hoặc theo từng màn hình nhỏ). |
| **Bước 3** | Thiết kế Phân cấp Kế thừa (Role Hierarchy) | Xác định Role cấp trên có kế thừa quyền Role cấp dưới không; tách riêng các Role kiểm soát nội bộ/duyệt độc lập. |
| **Bước 4** | Chuẩn hóa Mã quyền & Ma trận `Role × Permission` | Đặt mã quyền `<Domain>_<Entity>_[SubEntity]_<Action>`, điền `O/X` và gắn cột `Note / Data Scope` cho từng dòng. |
| **Bước 5** | Thiết lập Ràng buộc SoD & Phạm vi Dữ liệu | Chặn xung đột vai trò (Static/Dynamic SoD) và khóa Data Scope (`Own` / `Unit` / `Hierarchy` / `Global`) để chống IDOR. |
| **Bước 6** | Đặc tả Hành vi UI, API & Audit Trail | Quy định ẩn/disable trên UI, mã `401`/`403` trên Backend, xử lý thu hồi quyền khi đổi role, và ghi Audit Log. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Kiến trúc & Cấp độ RBAC áp dụng
2. **Hạng mục 2**: Danh mục Vai trò & Cây kế thừa (Role Catalog & Hierarchy)
3. **Hạng mục 3**: Danh mục Quyền & Ma trận Phân quyền (`Role × Permission × Data Scope`)
4. **Hạng mục 4**: Bảng Ràng buộc Tách biệt Nhiệm vụ (Constrained RBAC / SoD)
5. **Hạng mục 5**: Quy tắc Nghiệp vụ (`BR-01, BR-02...`) & Ràng buộc Trạng thái
6. **Hạng mục 6**: Hành vi UI, API Enforcement (`401`/`403`), Audit Log & Checklist QA

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Kiến trúc & Thành phần RBAC áp dụng (ANSI/INCITS 359)
- **Hệ thống / Phân hệ**: `[Tên hệ thống]`
- **4 Thành phần chuẩn ANSI/INCITS 359**:
  - `[ ]` **Core RBAC (`RBAC0`)**: `Users ↔ Roles ↔ Permissions` và **`Sessions`** *(mỗi phiên kết nối chỉ kích hoạt tập con các Role được gán theo nguyên tắc Least Privilege)*.
  - `[ ]` **Hierarchical RBAC (`RBAC1`)**: Chọn **`Limited Hierarchy`** *(cây đơn kế thừa)* hoặc **`General Hierarchy`** *(đa kế thừa — partial order)*.
  - `[ ]` **Static Separation of Duty (`SSD` / `RBAC2`)**: Cấm gán đồng thời các Role xung đột cho cùng 1 User.
  - `[ ]` **Dynamic Separation of Duty (`DSD` / `RBAC3`)**: Cấm kích hoạt đồng thời các Role xung đột trong cùng 1 **Session**.
- **Nguyên tắc mặc định**: *Deny by Default* — Mọi quyền không được gán tường minh `O` đều mặc định là `X` (từ chối).

---

### Hạng mục 2: Danh mục Vai trò & Cây kế thừa (Role Catalog & Hierarchy)

| STT | Mã Role (`Role Code`) | Tên Role (VI) | Kế thừa từ Role (`Inherits From`) | Mô tả trách nhiệm nghiệp vụ | Phạm vi dữ liệu mặc định (`Data Scope`) |
| :---: | :--- | :--- | :---: | :--- | :--- |
| 1 | `[VD: Staff]` | `[Nhân viên thao tác]` | `—` | `[Tạo, cập nhật, xem dữ liệu nghiệp vụ hàng ngày]` | `[Unit / Shop]` |
| 2 | `[VD: Manager]` | `[Quản lý đơn vị]` | `[Staff]` | `[Kế thừa thao tác + Duyệt/Hoàn tất cấp đơn vị]` | `[Assigned Units]` |
| 3 | `[VD: Auditor]` | `[Kiểm soát nội bộ]` | `—` *(Độc lập)* | `[Chỉ xem, kiểm tra, đối soát, xuất báo cáo kiểm toán]` | `[Region / Global]` |
| 4 | `[VD: SysAdmin]` | `[Admin hệ thống]` | `—` *(Độc lập)* | `[Quản trị cấu hình, phân quyền; không can thiệp nghiệp vụ duyệt tiền/kho]` | `[Global (Config only)]` |

---

### Hạng mục 3: Ma trận Phân quyền Chức năng (`Permission Matrix`)

**Quy ước ký hiệu**: **`O`** = Có quyền thực hiện | **`X`** = Không có quyền thực hiện.

| STT | Permission Code (`Domain_Entity_Action`) | Mô tả chức năng (VI) | `[Staff]` | `[Manager]` | `[Auditor]` | `[SysAdmin]` | Data Scope & Ràng buộc chi tiết (`Note`) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | `[Domain_System_Login]` | `[Đăng nhập hệ thống]` | `O` | `O` | `O` | `O` | `[Load danh sách đơn vị theo phân quyền user]` |
| 2 | `[Domain_Record_List]` | `[Xem danh sách & lọc]` | `O` | `O` | `O` | `X` | `[Staff/Manager chỉ thấy dữ liệu đơn vị mình; Auditor thấy theo vùng]` |
| 3 | `[Domain_Record_Detail_View]` | `[Xem chi tiết bản ghi]` | `O` | `O` | `O` | `X` | `[Backend kiểm tra ownership/unit chống IDOR]` |
| 4 | `[Domain_Record_Create]` | `[Tạo mới bản ghi]` | `O` | `O` | `X` | `X` | `[Chỉ tạo cho đơn vị user thuộc quyền]` |
| 5 | `[Domain_Record_Update]` | `[Chỉnh sửa bản ghi]` | `O` | `O` | `X` | `X` | `[Chỉ sửa khi bản ghi ở trạng thái Nháp/Mở]` |
| 6 | `[Domain_Record_Approve]` | `[Duyệt / Hoàn tất]` | `X` | `O` | `X` | `X` | `[Chỉ Manager trở lên; áp dụng SoD không tự duyệt bản ghi mình tạo]` |
| 7 | `[Domain_Record_Cancel]` | `[Hủy bản ghi]` | `O` | `O` | `X` | `X` | `[Chỉ hủy trước khi Duyệt/Hoàn tất; bắt buộc nhập lý do]` |
| 8 | `[Domain_Role_Config]` | `[Quản trị Role & Quyền]` | `X` | `X` | `X` | `O` | `[Ghi Audit Log bắt buộc; không tự nâng quyền chính mình]` |

---

### Hạng mục 4: Bảng Ràng buộc Tách biệt Nhiệm vụ (SSD / DSD) & Giới hạn Số lượng (Cardinality)

| Mã ràng buộc | Loại chuẩn | Đối tượng / Cặp Role xung đột | Cơ chế kiểm soát |
| :---: | :--- | :--- | :--- |
| **SOD-01** | **Static SoD (SSD)** | `[SysAdmin]` vs `[Manager / Kế toán duyệt chi]` | Hệ thống cấm gán đồng thời 2 Role này cho cùng 1 tài khoản. |
| **SOD-02** | **Dynamic SoD (DSD — Session)** | `[Cashier_Role]` vs `[Shift_Auditor_Role]` | User có thể được gán cả 2 Role, nhưng trong **cùng 1 Session** chỉ được kích hoạt tối đa 1 Role; muốn đổi phải mở phiên mới / ghi nhận chuyển ngữ cảnh. |
| **SOD-03** | **Transactional SoD (Maker-Checker)** | `[Domain_Record_Create]` vs `[Domain_Record_Approve]` | Trong cùng 1 giao dịch/phiếu, tài khoản đã tạo hoặc sửa cuối không được tự bấm duyệt/hoàn tất. |
| **CARD-01** | **Cardinality Constraint** | `[SysAdmin]` | Giới hạn tối đa `[N, VD: 3]` tài khoản được gán Role này đồng thời trên hệ thống. |

---

### Hạng mục 5: Quy tắc Nghiệp vụ (Business Rules)

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Cô lập phạm vi đơn vị | Người dùng chỉ được truy vấn và thao tác bản ghi thuộc `unit_id` được gán trong phiên làm việc (trừ Role có phạm vi Vùng/Toàn quốc). |
| **BR-02** | Khóa quyền theo trạng thái | Khi bản ghi chuyển sang trạng thái `Hoàn tất` hoặc `Đã hủy`, mọi quyền `Update` / `Cancel` tự động bị khóa trên cả UI lẫn API. |
| **BR-03** | Nguyên tắc Least Privilege | Role mới tạo mặc định có quyền tối thiểu (`X` toàn bộ); chỉ cấp `O` cho chức năng phục vụ đúng nhiệm vụ được duyệt. |

---

### Hạng mục 6: Hành vi UI, API Enforcement, Audit Log & Checklist QA

| Tình huống | Hành vi UI (FE) | Phản hồi API (BE) | Audit Log |
| :--- | :--- | :--- | :---: |
| Role không có quyền (`X`) | Ẩn menu/nút chức năng | `HTTP 403 Forbidden` (`ERR_ROLE_FORBIDDEN`) | Cảnh báo truy cập trái phép |
| Có quyền (`O`) nhưng sai `Data Scope` | Hiển thị lỗi `"Bạn không có quyền truy cập dữ liệu đơn vị này."` | `HTTP 403 Forbidden` (`ERR_SCOPE_FORBIDDEN`) | **Bắt buộc** |
| Chưa xác thực / Token hết hạn | Điều hướng đăng nhập | `HTTP 401 Unauthorized` (`ERR_UNAUTHENTICATED`) | Access Log |
| Thay đổi gán Role / Thao tác `Approve` | Hiển thị thông báo kết quả | `HTTP 200 OK` | **Bắt buộc** (`actor`, `role`, `target`, `timestamp`) |

**Checklist kiểm thử QA bắt buộc**:
- [ ] Test từng Role với toàn bộ quyền `O` và `X` trực tiếp qua API (không chỉ kiểm tra ẩn nút trên UI).
- [ ] Test IDOR: Dùng tài khoản `Staff` thuộc Unit A gọi API xem/sửa/hủy bản ghi của Unit B → phải trả `403`.
- [ ] Test Session & DSD: User có 2 Role xung đột DSD thử kích hoạt đồng thời cả 2 trong cùng 1 Session → phải bị chặn.
- [ ] Test Transactional SoD: Tạo phiếu bằng User X rồi dùng chính User X gọi API duyệt → phải bị chặn.
- [ ] Test Cache/Token Refresh: Thu hồi Role của User đang đăng nhập và xác nhận quyền mới có hiệu lực theo đúng SLA bảo mật.
