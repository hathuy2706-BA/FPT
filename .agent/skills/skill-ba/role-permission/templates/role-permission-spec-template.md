# ĐẶC TẢ PHÂN QUYỀN HỆ THỐNG (ROLE & PERMISSION SPECIFICATION)

> **Hệ thống / Module**: `[Tên hệ thống / phân hệ]`  
> **Phiên bản**: `V1.0` | **Ngày cập nhật**: `[DD/MM/YYYY]` | **Người lập**: `[Tên BA]`  
> **Môi trường áp dụng**: `[DEV / UAT / PROD]`

---

## 1. MÔ HÌNH PHÂN QUYỀN & NGUYÊN TẮC KIẾN TRÚC

- **Mô hình áp dụng**: `[VD: Hybrid — RBAC (Functional Matrix) + Data Scope theo Đơn vị/Shop (ABAC nhẹ) + SoD (Tách biệt tạo/duyệt)]`
- **Nguồn định danh & đồng bộ (IdP / HRIS)**: `[VD: Inside HRIS / Keycloak / Microsoft Entra ID / OAuth2 JWT Claims]`
- **Nguyên tắc thực thi bắt buộc**:
  - **Deny by Default**: Mọi endpoint/màn hình mặc định từ chối nếu không khớp quyền hợp lệ.
  - **Server-Side Enforcement & Anti-IDOR**: Backend bắt buộc kiểm tra lại cả *Function Permission* lẫn *Data Scope* trên từng request (`HTTP 401` nếu chưa xác thực, `HTTP 403` nếu không đủ quyền hoặc sai phạm vi dữ liệu).

---

## 2. DANH MỤC VAI TRÒ (ROLE CATALOG) & PHẠM VI DỮ LIỆU (DATA SCOPE)

| STT | Mã Role (`Role Code`) | Tên Role (VI) | Mô tả trách nhiệm chính | Cơ chế gán quyền (`Assignment Source`) | Phạm vi dữ liệu (`Data Scope`) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `[VD: ShopEmployee]` | `[Nhân viên shop]` | `[Thực hiện nghiệp vụ hàng ngày tại shop]` | `[Theo Mã chức danh HR / Inside]` | `[Chỉ dữ liệu thuộc Shop đang công tác]` |
| 2 | `[VD: ShopManager]` | `[Quản lý shop]` | `[Vận hành & xác nhận hoàn tất tại shop]` | `[Theo Mã chức danh HR / Inside]` | `[Các Shop được phân công quản lý]` |
| 3 | `[VD: KSNB]` | `[Kiểm soát nội bộ]` | `[Kiểm tra, giám sát, đối soát]` | `[Theo Mã chức danh HR / Inside]` | `[Theo vùng phụ trách / Toàn quốc]` |
| 4 | `[VD: Admin]` | `[Admin hệ thống]` | `[Hỗ trợ vận hành, cấu hình danh mục]` | `[IAM Group / Phê duyệt quản lý]` | `[Toàn hệ thống (có Masking PII nếu cần)]` |

---

## 3. MAPPING ROLE ↔ CHỨC DANH HR / WHITELIST THEO MÔI TRƯỜNG

### 3.1. Mapping theo Mã chức danh HR (Áp dụng chuẩn / DEV-UAT / PROD ổn định)

| Role Code | Mã chức danh (`Job Title Code`) | Tên chức danh (`Job Title Name`) | Áp dụng từ ngày | Trạng thái | Ghi chú |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `[ShopEmployee]` | `[00013]` | `[NV Bán hàng]` | `[DD/MM/YYYY]` | `Active` | `[Bao gồm mã _APR nếu áp dụng]` |
| `[ShopManager]` | `[00004]` | `[Trưởng quản lý cửa hàng]` | `[DD/MM/YYYY]` | `Active` | — |

### 3.2. Danh sách Pilot / Whitelist đặc biệt (Nếu triển khai cuốn chiếu theo đơn vị)

| Môi trường | Đơn vị / Shop áp dụng | Role Code | Mã nhân viên (`User ID`) | Họ và tên | Hiệu lực (`Từ - Đến`) | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `[PROD]` | `[VD: 376A Nguyễn Thị Thập]` | `[ShopEmployee]` | `[100289]` | `[Họ tên]` | `[DD/MM/YYYY - ...]` | `Active` / `Revoked` |

---

## 4. MA TRẬN PHÂN QUYỀN CHỨC NĂNG (PERMISSION MATRIX)

**Quy ước ký hiệu (Legend):**
- **`O`**: Được phép thực hiện chức năng.
- **`X`**: Không được phép thực hiện chức năng.

| Permission Name (EN) | Mô tả chức năng (VI) | `[Role 1]` | `[Role 2]` | `[Role 3]` | `[Role 4]` | Ràng buộc Data Scope / Trạng thái / Ghi chú |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `[Domain_Login]` | `[Đăng nhập hệ thống]` | `O` | `O` | `O` | `O` | `[Load danh sách đơn vị theo phân quyền user]` |
| `[Domain_Entity_List]` | `[Xem danh sách & tìm kiếm]` | `O` | `O` | `O` | `O` | `[Theo Data Scope tại Mục 2]` |
| `[Domain_Entity_Create]` | `[Tạo mới phiếu/hồ sơ]` | `O` | `O` | `O` | `O` | `[Chỉ tạo cho đơn vị thuộc quyền]` |
| `[Domain_Entity_Update]` | `[Cập nhật chi tiết]` | `O` | `O` | `O` | `O` | `[Chỉ sửa khi trạng thái = Mở/Nháp]` |
| `[Domain_Entity_Complete]` | `[Xác nhận hoàn tất / Duyệt]` | `X` | `O` | `O` | `O` | `[SoD: Người tạo không tự duyệt nếu...; chỉ SM trở lên]` |
| `[Domain_Config_Manage]` | `[Cấu hình tham số hệ thống]` | `X` | `X` | `X` | `O` | `[Ghi Audit Log bắt buộc]` |

---

## 5. QUY TẮC NGHIỆP VỤ PHÂN QUYỀN, SOD & NGỮ CẢNH (BUSINESS RULES)

*(Lưu ý chuẩn FPT: Đặt mã liên tiếp `BR-01`, `BR-02`... không thêm tiền tố; reset lại từ `BR-01` cho bảng của phân hệ mới.)*

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Cô lập dữ liệu theo đơn vị (Data Scope) | Người dùng thuộc đơn vị/cửa hàng nào chỉ được xem, tạo, chỉnh sửa, đóng/hủy dữ liệu thuộc đơn vị đó (trừ các Role có phạm vi Vùng/Toàn hệ thống như `KSNB`, `Admin`). Backend từ chối mọi truy vấn chéo đơn vị bằng `HTTP 403 Forbidden`. |
| **BR-02** | Cộng tác cùng đơn vị | Trong cùng một đơn vị/shop, người tạo phiếu và người cập nhật/lưu phiếu tiếp theo có thể khác nhau nếu cả hai đều thuộc phạm vi đơn vị đó và có quyền tương ứng. |
| **BR-03** | Tách biệt nhiệm vụ (SoD) & Chốt duyệt | `[Nêu rõ bước nào chỉ cấp quản lý/kiểm soát được hoàn tất hoặc cấm tự tạo – tự duyệt]`. |
| **BR-04** | Ràng buộc theo trạng thái chứng từ (TBAC) | `[VD: Khi phiếu chuyển sang Đã đóng/Hoàn tất/Đã hủy, mọi Role đều bị khóa quyền Chỉnh sửa chi tiết]`. |
| **BR-05** | Đồng bộ vòng đời nhân sự & Thu hồi quyền | Khi nhân sự nghỉ việc hoặc chuyển đơn vị/chức danh trên hệ thống HR (`Inside`), quyền cũ phải được thu hồi/cập nhật tự động theo chu kỳ đồng bộ `[T giây/phút]` và vô hiệu hóa phiên/refresh token liên quan. |

---

## 6. HÀNH VI UI, MÃ LỖI API & AUDIT LOG

| Tình huống | Hành vi UI (FE) | Phản hồi API (BE) | Ghi Audit Log |
| :--- | :--- | :--- | :---: |
| User không có quyền chức năng (`X`) | `[Ẩn nút/menu hoặc Disable kèm tooltip giải thích]` | `HTTP 403 Forbidden` (`ERR_PERMISSION_DENIED`) | Khuyến nghị log cảnh báo nếu gọi trái phép |
| User truy cập bản ghi ngoài `Data Scope` (IDOR) | Hiển thị thông báo: `"Bạn không có quyền truy cập dữ liệu của đơn vị này."` | `HTTP 403 Forbidden` (`ERR_SCOPE_FORBIDDEN`) | **Bắt buộc** |
| Token hết hạn / chưa đăng nhập | Chuyển về màn hình đăng nhập | `HTTP 401 Unauthorized` (`ERR_UNAUTHENTICATED`) | Không / Access log |
| Thực hiện action nhạy cảm (`Complete`, `Approve`, `Cancel`, `Config Role`) | Hiển thị xác nhận / kết quả | `HTTP 200 OK` | **Bắt buộc** (`actor_id`, `role`, `target_id`, `before/after`, `timestamp`) |
