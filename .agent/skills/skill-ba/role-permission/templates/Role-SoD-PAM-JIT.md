# TEMPLATE PHÂN QUYỀN: ROLE-SOD-PAM-JIT (SEGREGATION OF DUTIES, PAM & JUST-IN-TIME ACCESS)

> **Chuẩn tham chiếu**: Enterprise Governance & Privileged Security (**Constrained RBAC SoD**, **PAM Vaulting/Session Recording**, **JIT Zero Standing Privilege**, **Break-Glass Emergency Access**)  
> **Khi nào dùng**: Hệ thống tài chính, thanh toán, đối soát, kho vận giá trị cao (bắt buộc chống gian lận nội bộ bằng SoD), hoặc phân hệ quản trị hạ tầng/dữ liệu nhạy cảm (`DB Admin`, `Prod Admin`, `Super Config`) cần cơ chế nâng quyền tạm thời JIT.

---

## PHẦN 1: CÁC BƯỚC THỰC HIỆN PHÂN QUYỀN SOD & PAM/JIT (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Nhận diện Quy trình & Tài khoản Đặc quyền Rủi ro cao | Liệt kê các giao dịch nhạy cảm (chi tiền, sửa giá, xuất kho, điều chỉnh công nợ) và tài khoản đặc quyền (`Root`, `DBAdmin`, `ProdOps`). |
| **Bước 2** | Xây dựng Ma trận Xung đột Vai trò (Static SoD Matrix) | Xác định các cặp Role không bao giờ được cấp đồng thời cho cùng 1 người (Toxic Combinations). |
| **Bước 3** | Thiết kế Luật Tách biệt Động (Dynamic SoD / Maker-Checker) | Quy định tách biệt theo từng phiên hoặc từng mã giao dịch (*Người tạo / đề xuất ≠ Người kiểm tra ≠ Người duyệt / giải ngân*). |
| **Bước 4** | Thiết kế Quy trình Nâng quyền Tạm thời (JIT Access Flow) | Loại bỏ quyền cao thường trực (*Zero Standing Privilege*); thiết kế luồng Xin cấp quyền → Duyệt → Cấp tạm có TTL → Tự thu hồi. |
| **Bước 5** | Đặc tả Bảo vệ Phiên Đặc quyền (PAM) & Break-Glass | Quy định lưu khóa trong Vault, truy cập qua Jump Host/Bastion, ghi hình/log toàn bộ câu lệnh và quy trình Khẩn cấp (*Break-Glass*). |
| **Bước 6** | Đặc tả Cảnh báo, Audit Log & Kiểm tra Định kỳ (Access Review) | Ghi nhận không thể chối cãi mọi phiên đặc quyền & cơ chế rà soát quyền định kỳ hàng quý. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Ma trận Xung đột Vai trò (Static SoD — Toxic Combinations)
2. **Hạng mục 2**: Quy trình Kiểm soát Kép theo Giao dịch (Dynamic SoD / Maker-Checker)
3. **Hạng mục 3**: Danh mục Tài khoản Đặc quyền & Chính sách PAM
4. **Hạng mục 4**: Luồng Nghiệp vụ Nâng quyền Tạm thời (JIT Elevation & Auto-Revocation)
5. **Hạng mục 5**: Quy trình Khẩn cấp (Break-Glass) & Quy tắc Nghiệp vụ (`BR-01, BR-02...`)
6. **Hạng mục 6**: Ghi nhận Phiên (Session Recording), Audit Log & Checklist QA

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Ma trận Xung đột Vai trò (Static SoD)
*(Ký hiệu: **`X-CONFLICT`** = Cấm gán đồng thời cho 1 user; **`OK`** = Có thể gán đồng thời nếu nghiệp vụ cho phép)*

| Role A \ Role B | `Developer` | `Prod_Deployer` | `Finance_Maker` | `Finance_Approver` | `System_Auditor` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Developer` | `—` | **`X-CONFLICT`** | **`X-CONFLICT`** | **`X-CONFLICT`** | **`X-CONFLICT`** |
| `Prod_Deployer` | **`X-CONFLICT`** | `—` | **`X-CONFLICT`** | **`X-CONFLICT`** | **`X-CONFLICT`** |
| `Finance_Maker` | **`X-CONFLICT`** | **`X-CONFLICT`** | `—` | **`X-CONFLICT`** | **`X-CONFLICT`** |
| `Finance_Approver` | **`X-CONFLICT`** | **`X-CONFLICT`** | **`X-CONFLICT`** | `—` | **`X-CONFLICT`** |
| `System_Auditor` | **`X-CONFLICT`** | **`X-CONFLICT`** | **`X-CONFLICT`** | **`X-CONFLICT`** | `—` |

---

### Hạng mục 2: Quy trình Kiểm soát Kép theo Giao dịch (Dynamic SoD / Maker-Checker)

| Nghiệp vụ nhạy cảm | Bước 1 (Maker) | Bước 2 (Checker / Approver) | Ràng buộc Dynamic SoD bắt buộc |
| :--- | :--- | :--- | :--- |
| Điều chỉnh công nợ / hoàn tiền | `Finance_Ops` tạo yêu cầu | `Chief_Accountant` duyệt | `approver_id != creator_id` AND `approver_id != last_editor_id` |
| Thay đổi cấu hình giá/khuyến mãi | `Marketing_Exec` nhập cấu hình | `Pricing_Manager` kích hoạt | Người nhập không thể tự kích hoạt áp dụng lên Production |
| Đóng/chốt xử lý chênh lệch chứng từ | `UnitStaff` tạo & cập nhật | `UnitManager` / `InternalAudit` hoàn tất | Nhân viên tạo/cập nhật không được tự bấm hoàn tất |

---

### Hạng mục 3: Danh mục Tài khoản Đặc quyền & Chính sách PAM

| Loại Đặc quyền | Quyền thường trực | Cơ chế truy cập bắt buộc | Yêu cầu phê duyệt | Thời hạn tối đa (TTL) |
| :--- | :---: | :--- | :--- | :---: |
| `Prod_DB_ReadOnly` | **Không (0)** | JIT qua Bastion/PAM Portal | Trưởng nhóm + Ticket sự cố | `60 phút` |
| `Prod_DB_Write` | **Không (0)** | JIT + Vault xoay mật khẩu sau phiên | Quản lý bộ phận + Security | `30 phút` |
| `IAM_SuperAdmin` | **Không (0)** | JIT + MFA cứng + Ghi log từng thao tác | Dual Approval (2 người duyệt) | `30 phút` |

---

### Hạng mục 4: Luồng Nâng quyền Tạm thời (JIT Access Flow)
1. **Request**: User đang ở quyền chuẩn (Low-Privilege) tạo yêu cầu nâng quyền tạm trên cổng IAM/PAM, bắt buộc nhập: `Role cần nâng`, `Ticket ID / Lý do`, `Thời lượng yêu cầu` (`<= Max TTL`).
2. **Validate SoD**: Hệ thống tự động kiểm tra Role xin nâng có vi phạm Static SoD với Role hiện tại hoặc quyền xung đột khác không.
3. **Approve**: Người phê duyệt độc lập (không phải người xin) xác nhận bằng MFA.
4. **Provision & Auto-Revoke**: Hệ thống kích hoạt quyền tạm kèm bộ đếm thời gian (`expires_at`). Khi hết TTL (hoặc khi ticket đóng), quyền tự động thu hồi và cắt phiên kết nối đang mở.

---

### Hạng mục 5: Quy trình Break-Glass & Quy tắc Nghiệp vụ

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Không giữ đặc quyền thường trực | Tài khoản quản trị sản phẩm/hạ tầng mặc định ở trạng thái quyền tối thiểu; chỉ được nâng quyền tạm thời qua luồng JIT có hạn mức thời gian (TTL). |
| **BR-02** | Bất biến tách biệt Maker-Checker | Trên cùng một mã phiếu/giao dịch nhạy cảm, hệ thống kiểm tra `actor_id` tại Backend để đảm bảo người phê duyệt/hoàn tất khác với người tạo và người chỉnh sửa cuối. |
| **BR-03** | Kiểm soát khẩn cấp (Break-Glass) | Tài khoản Break-Glass chỉ dùng khi hệ thống IdP/duyệt gặp sự cố toàn phần; mật khẩu/khóa chia tách lưu Vault, khi kích hoạt tự động gửi cảnh báo tức thời đến Security & Ban giám đốc và bắt buộc giải trình sau sự cố trong vòng `[24 giờ]`. |
| **BR-04** | Chống tự phê duyệt & tự hủy dấu vết | Không tài khoản nào (kể cả `SuperAdmin`) được phép tự duyệt yêu cầu JIT của chính mình hoặc xóa/sửa bản ghi Audit Log. |

---

### Hạng mục 6: Session Recording, Audit Log & Checklist QA

- **Dữ liệu ghi nhận bắt buộc**: `jit_request_id`, `requester_id`, `approver_id`, `ticket_id`, `elevated_role`, `granted_at`, `revoked_at`, `session_recording_uri` / `command_logs`.
- **Checklist kiểm thử QA**:
  - [ ] Test Static SoD: Cố gán 2 Role nằm ở ô `X-CONFLICT` cho cùng 1 user → hệ thống phải chặn và báo lỗi rõ.
  - [ ] Test Dynamic SoD: Dùng User A tạo giao dịch, thử dùng chính User A (dù có quyền Approver) bấm duyệt qua API → phải trả `HTTP 403`.
  - [ ] Test JIT Expiration: Xin quyền JIT TTL = 5 phút, đợi qua phút thứ 6 thực hiện lại thao tác đặc quyền → phiên phải bị ngắt và trả `403`.
  - [ ] Test Break-Glass Alert: Kích hoạt tài khoản khẩn cấp → kiểm tra cảnh báo bảo mật được bắn ngay lập tức và Audit Log ghi đủ thông tin.
