# TEMPLATE PHÂN QUYỀN: ROLE-TBAC-ORBAC (TASK-BASED & ORGANIZATION-BASED ACCESS CONTROL)

> **Chuẩn tham chiếu**: **TBAC** (*Task-Based Access Control* — Roshan K. Thomas & Ravi Sandhu: Authorization Steps, Protection States, Trustee Sets) & **OrBAC** (*Organization-Based Access Control* — Anas Abou El Kalam et al.: *Organization × Role × Activity × View × Context* cùng 4 quy tắc Deontic: Permission, Prohibition, Obligation, Recommendation)  
> **Khi nào dùng**:
> - **TBAC**: Hệ thống quy trình phê duyệt nhiều bước, ticket xử lý sự cố, quy trình khám chữa bệnh/kiểm kê/giao vận nơi quyền chỉ mở ra trong thời gian tác vụ đang hoạt động và tự thu hồi ngay khi chuyển bước.
> - **OrBAC**: Tập đoàn đa công ty con, nhiều bệnh viện/chuỗi bán lẻ độc lập nơi mỗi tổ chức thành viên có biến thể chính sách, vai trò và góc nhìn dữ liệu riêng trên cùng một phần mềm lõi.

---

## PHẦN 1: CÁC BƯỚC THỰC HIỆN PHÂN QUYỀN TBAC / ORBAC (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Mô hình hóa Cấu trúc Tổ chức (OrBAC Organizations) | Liệt kê các `Organization` độc lập và cấu trúc phân nhánh (Công ty con / Bệnh viện / Chi nhánh). |
| **Bước 2** | Trừu tượng hóa Role – Activity – View (OrBAC) | Thay vì gán trực tiếp quyền bảng DB/API, ánh xạ sang: `Role` (ai), `Activity` (nghiệp vụ gì), `View` (tập dữ liệu nào) trong từng Organization. |
| **Bước 3** | Vẽ Máy trạng thái Quy trình (Workflow State Machine — TBAC) | Liệt kê đầy đủ trạng thái của phiếu/tác vụ (`OPEN`, `IN_PROGRESS`, `PENDING_VERIFY`, `CLOSED`, `CANCELLED`). |
| **Bước 4** | Lập Ma trận `Trạng thái Tác vụ × Trustee Set × Hành động` (TBAC) | Xác định **Trustee Sets** (tập người/vai trò được ủy thác theo từng Authorization Step) và **Protection States** (quyền chỉ mở tại bước hợp lệ và tự thu hồi khi xong bước). |
| **Bước 5** | Đặc tả Ngữ cảnh Tổ chức (Context Rules) | Xác định điều kiện kích hoạt theo ca trực, hợp đồng, trạng thái khẩn cấp hoặc vị trí công tác tại từng Organization. |
| **Bước 6** | Đặc tả Hành vi Chuyển trạng thái, Re-open & Checklist QA | Kiểm soát khóa đồng thời (race condition) khi chuyển trạng thái và kiểm thử luồng ngược/thu hồi quyền tức thời. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Khung Trừu tượng OrBAC (*Organization × Role × Activity × View × Context*)
2. **Hạng mục 2**: Sơ đồ Trạng thái Tác vụ (Workflow State Machine — TBAC)
3. **Hạng mục 3**: Ma trận Phân quyền theo Tác vụ & Trạng thái (`State × Role × Action`)
4. **Hạng mục 4**: Bảng Luật Ngữ cảnh Đa Tổ chức (OrBAC Context Policies)
5. **Hạng mục 5**: Quy tắc Nghiệp vụ (`BR-01, BR-02...`) & Checklist Kiểm thử Chuyển bước

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Khung Trừu tượng OrBAC (Tách Chính sách khỏi Hạ tầng Kỹ thuật)

| Organization (`org`) | Abstract Role | Abstract Activity | Data View (`view`) | Concrete API / Objects |
| :--- | :--- | :--- | :--- | :--- |
| `Org_Hospital_A` | `Doctor` | `Diagnose_Patient` | `Assigned_Medical_Records` | `GET/POST /emr/diagnosis` (lọc `org_id = A` & bệnh nhân đang tiếp nhận) |
| `Org_Hospital_B` | `Doctor` | `Export_Report` | `Department_Summary` | Cho phép xuất ở `Org_B`, nhưng cấm ở `Org_A` theo chính sách riêng |
| `Org_Retail_Chain` | `StoreStaff` | `Execute_Stocktake` | `Active_Store_Slips` | `POST /inventory/slips/*` (chỉ trong `store_id` của user) |

---

### Hạng mục 2: Ma trận Phân quyền theo Tác vụ, Protection States & Trustee Sets (TBAC Matrix)

*(Ký hiệu: **`O`** = Cho phép tại trạng thái/bước bảo vệ này | **`X`** = Bị khóa tại trạng thái này)*

| Trạng thái Phiếu / Protection State (`State`) | Hành động (`Activity / Action`) | Trustee: `Creator / Assignee` | Trustee: `Supervisor / Manager` | Trustee: `Auditor` | Điều kiện Authorization Step & Thu hồi tự động |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`DRAFT / OPEN`** | Xem, Quét/Nhập liệu, Lưu nháp | `O` | `O` | `X` | Quyền mở khi tác vụ được gán cho đơn vị thực hiện. |
| **`DRAFT / OPEN`** | Hủy phiếu | `O` | `O` | `X` | Bắt buộc nhập lý do hủy; sau hủy khóa toàn bộ sửa đổi. |
| **`DRAFT / OPEN`** | Đóng tác vụ bước 1 (`Submit/Close`) | `O` | `O` | `X` | Chuyển trạng thái sang `PENDING_VERIFY`. |
| **`PENDING_VERIFY`** | Chỉnh sửa dữ liệu kiểm đếm gốc | **`X`** | **`X`** | `X` | **Tự động thu hồi** quyền sửa ngay khi chuyển sang bước chờ duyệt. |
| **`PENDING_VERIFY`** | Xử lý chênh lệch / Xác nhận hoàn tất | `X` *(Chỉnh sửa)* | **`O`** *(Hoàn tất)* | `O` *(Kiểm tra)* | Quyền `Complete` chỉ mở khi phiếu ở trạng thái `PENDING_VERIFY`. |
| **`COMPLETED / CLOSED`** | Xem chi tiết & Lịch sử | `O` | `O` | `O` | Chỉ đọc (`READ-ONLY`) với mọi vai trò; không cho sửa/hủy. |
| **`CANCELLED`** | Xem chi tiết (trạng thái Đã hủy) | `O` | `O` | `O` | Khóa toàn bộ hành động ghi. |

---

### Hạng mục 3: Bảng Luật Ngữ cảnh Đa Tổ chức (OrBAC Context Rules)

| Rule ID | Organization áp dụng | Loại Rule (`Permission` / `Prohibition` / `Obligation` / `Recommendation`) | Nội dung chính sách |
| :---: | :--- | :---: | :--- |
| `ORB-01` | `Org_A` | `Permission` | `Doctor` được `View` hồ sơ bệnh án ngoài khoa khi Context = `EMERGENCY_SHIFT` (có ghi log bắt buộc). |
| `ORB-02` | `Org_A`, `Org_B` | `Prohibition` | Nghiêm cấm `Trainee` thực hiện `Approve_Prescription` trong mọi Context. |
| `ORB-03` | `Org_A` | `Obligation` | Khi truy cập hồ sơ ở Context = `EMERGENCY_SHIFT`, hệ thống/user **bắt buộc** ghi lý do khẩn cấp và gửi cảnh báo trưởng khoa. |
| `ORB-04` | `Org_Retail` | `Recommendation` | Khuyến nghị `StoreStaff` đối soát chênh lệch trước `17:00` khi Context = `END_OF_SHIFT`. |

---

### Hạng mục 4: Quy tắc Nghiệp vụ (Business Rules)

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Thu hồi quyền tức thời theo chuyển trạng thái | Ngay khi tác vụ chuyển từ trạng thái cho phép sửa sang trạng thái khóa (`PENDING_VERIFY`, `COMPLETED`, `CANCELLED`), mọi quyền thao tác chỉnh sửa ở bước trước phải bị vô hiệu hóa ngay ở tầng API (không phụ thuộc UI chưa tải lại). |
| **BR-02** | Chống xung đột chuyển bước đồng thời | Khi hai người cùng thao tác chuyển trạng thái trên 1 tác vụ, Backend sử dụng khóa lạc quan/bi quan (*Optimistic Lock / Version Check*); yêu cầu đến sau nhận `HTTP 409 Conflict` hoặc `403` thay vì thực thi lặp. |
| **BR-03** | Cô lập chính sách theo Organization | Chính sách riêng của `Organization A` không được rò rỉ hoặc ghi đè chính sách của `Organization B` khi dùng chung hệ thống lõi. |

---

### Hạng mục 5: Checklist Kiểm thử QA (TBAC & OrBAC)

- [ ] Test thu hồi quyền theo bước: Mở 2 tab ở trạng thái `OPEN`, Tab 1 bấm `Submit` sang `PENDING_VERIFY`, Tab 2 bấm `Update` dữ liệu → Backend phải chặn ngay lập tức.
- [ ] Test mở lại quy trình (nếu có Re-open): Xác nhận quyền chỉnh sửa chỉ mở lại đúng cho vai trò được phép khi quay về `OPEN`.
- [ ] Test đa tổ chức (OrBAC): Dùng tài khoản cùng chức danh `Doctor` hoặc `Manager` ở `Org_A` và `Org_B` gọi cùng 1 API có chính sách khác nhau → hành vi phải phản ánh đúng chính sách của từng `Org`.
