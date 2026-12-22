# TEMPLATE PHÂN QUYỀN: ROLE-MAC-DAC-ACL (CỔ ĐIỂN: MAC, DAC & ACCESS CONTROL LIST)

> **Chuẩn tham chiếu**: **TCSEC ("Orange Book")**, **Bell-LaPadula** (Confidentiality) & **Biba** (Integrity), **NIST SP 800-53 (AC-3)**, **POSIX / NTFS ACL**  
> **Khi nào dùng**:
> - **MAC**: Hệ thống phân loại tài liệu mật cấp chính phủ/quốc phòng, hệ điều hành bảo mật cao (SELinux), hoặc kho dữ liệu phân tầng bảo mật cứng nơi chủ sở hữu KHÔNG được tự hạ cấp hay chia sẻ ra ngoài.
> - **DAC / ACL**: Hệ thống quản lý file, thư mục, hạ tầng mạng/firewall, hoặc tài nguyên mà người tạo toàn quyền quyết định danh sách chia sẻ trực tiếp.

---

## PHẦN 1: CÁC BƯỚC THỰC HIỆN PHÂN QUYỀN MAC / DAC / ACL (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Chọn Mô hình Áp dụng (MAC vs DAC/ACL) | Xác định ai có quyền gán quyền: **Chính sách trung tâm** (MAC — user không đổi được) hay **Chủ sở hữu tài nguyên** (DAC — owner tự chia sẻ). |
| **Bước 2** | *(Nếu MAC)* Thiết lập Thang Nhãn Bảo mật (Security Labels & Compartments) | Định nghĩa thứ bậc độ mật (`Public < Internal < Confidential < Secret < Top Secret`) và ngăn cách lĩnh vực (`Compartments`: Tài chính, Pháp chế, R&D). |
| **Bước 3** | *(Nếu MAC)* Áp dụng Luật Đọc/Ghi & Tranquility | Chốt luật bảo mật **Bell-LaPadula** (*No Read Up, No Write Down*), luật toàn vẹn **Biba** (*No Read Down, No Write Up*), và nguyên tắc **Tranquility** (*Strong* vs *Weak*). |
| **Bước 4** | *(Nếu DAC/ACL)* Định nghĩa Cấu trúc ACL & Thứ tự Đánh giá | Thiết kế bảng `(Resource → Subject/Group → Allow/Deny Rights)`, xử lý quyền kế thừa từ thư mục cha và ưu tiên `Explicit Deny`. |
| **Bước 5** | Quy định Quyền Chuyển giao & Kế thừa (Delegation & Inheritance) | Xác định owner có được chuyển quyền `Owner` hoặc cấp quyền chia sẻ tiếp (*Grant Option*) cho người nhận hay không. |
| **Bước 6** | Đặc tả Bảo vệ Rò rỉ, Audit Log & Kiểm thử | Chặn hạ nhãn trái phép (MAC), chặn chia sẻ nhầm ra `Public/Everyone` (DAC), và ghi log mọi thay đổi nhãn/ACL. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Phân loại Mô hình & Nguyên tắc Kiểm soát *(MAC vs DAC/ACL)*
2. **Hạng mục 2**: *(Nhánh MAC)* Bảng Phân cấp Nhãn Bảo mật & Luật Truy cập Bell-LaPadula / Biba
3. **Hạng mục 3**: *(Nhánh DAC / ACL)* Ma trận Access Control List & Quyền Kế thừa
4. **Hạng mục 4**: Quy tắc Ngăn chặn Rò rỉ & Chuyển giao Quyền
5. **Hạng mục 5**: Quy tắc Nghiệp vụ (`BR-01, BR-02...`) & Checklist Kiểm thử

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Phân loại Mô hình & Thẩm quyền Cấp quyền

| Tiêu chí | Chế độ MAC (Mandatory) | Chế độ DAC / ACL (Discretionary) |
| :--- | :--- | :--- |
| **Ai quyết định quyền?** | Quản trị an ninh trung tâm theo chính sách hệ thống | Chính chủ sở hữu (`Owner`) của tệp/tài nguyên |
| **Người dùng có được chia sẻ tùy ý?** | **Không** — bị chặn bởi nhãn bảo mật | **Có** — trong phạm vi ACL được phép |
| **Cơ chế lưu trữ cốt lõi** | `Subject Clearance` × `Object Classification` | Bảng `ACL Entries` gắn trên từng tài nguyên |

---

### Hạng mục 2: (Nhánh MAC) Bảng Phân cấp Nhãn Bảo mật & Luật Truy cập

#### 2.1. Thang Phân loại Độ mật (`Classification Levels`)
| Cấp độ | Mã nhãn (`Label`) | Mô tả dữ liệu áp dụng | Yêu cầu lưu trữ / Truyền tải |
| :---: | :--- | :--- | :--- |
| `0` | `PUBLIC` | Tài liệu công bố rộng rãi | Tiêu chuẩn |
| `1` | `INTERNAL` | Tài liệu vận hành nội bộ thông thường | Đăng nhập nội bộ |
| `2` | `CONFIDENTIAL` | Dữ liệu khách hàng (PII), hợp đồng đối tác | Mã hóa + Chặn tải ngoài VPN |
| `3` | `SECRET / RESTRICTED` | Bí mật kinh doanh, tài chính, khóa bảo mật | Mã hóa + Không sao chép/hạ nhãn |

#### 2.2. Ma trận Kiểm tra MAC (Bell-LaPadula — Bảo mật, Biba — Toàn vẹn & Tranquility)
- **Simple Security Property (*No Read Up*)**: Subject có mức `Clearance = L` **chỉ được ĐỌC** Object có `Classification <= L`.
- **Star Property `(*)` (*No Write Down*)**: Subject đang đọc dữ liệu ở mức `L` **không được GHI** xuống Object có mức `< L` (ngăn người có quyền cao copy dữ liệu mật sang file công khai).
- **Khoang cách ly (`Compartments`)**: Ngoài cấp bậc số, Subject phải sở hữu **tập hợp Compartments chứa toàn bộ Compartments của Object** (VD: `Clearance = Level 3 [FINANCE]` không đọc được file `Level 2 [HR]`).
- **Biba Integrity Model (Bảo vệ tính toàn vẹn dữ liệu)**:
  - **Simple Integrity Axiom (*No Read Down*)**: Subject có mức tin cậy `Integrity = I` **không được ĐỌC** dữ liệu từ nguồn có `Integrity < I` (tránh nhiễm dữ liệu kém tin cậy).
  - **`*`-Integrity Axiom (*No Write Up*)**: Subject mức `Integrity = I` **không được GHI** đè lên Object có `Integrity > I` (ngăn nguồn kém tin cậy làm sai lệch dữ liệu chuẩn).
- **Tranquility Principle**:
  - *Strong Tranquility*: Nhãn độ mật/toàn vẹn của Subject và Object **không bao giờ thay đổi** trong suốt quá trình thực thi.
  - *Weak Tranquility*: Chỉ cho phép nâng/đổi nhãn theo quy tắc kiểm soát chặt chẽ sao cho không vi phạm chính sách bảo mật đang chạy.

---

### Hạng mục 3: (Nhánh DAC / ACL) Ma trận Access Control List

| Tài nguyên (`Object`) | Chủ sở hữu (`Owner`) | Chủ thể được cấp (`Principal`) | Quyền (`Read / Write / Execute / Delete / Share`) | Loại (`Allow / Deny`) | Kế thừa từ Cha |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `/folder/contracts` | `user:legal_lead` | `group:legal_team` | `Read, Write` | `Allow` | `Yes` |
| `/folder/contracts` | `user:legal_lead` | `group:interns` | `Read, Write, Share` | **`Deny`** | `Yes` |
| `/folder/contracts/mna_2026.pdf` | `user:legal_lead` | `user:cfo` | `Read` (Không `Share`) | `Allow` | `Broken (Override)` |

- **Thứ tự ưu tiên đánh giá ACL**: `Explicit Deny` → `Explicit Allow` → `Inherited Deny` → `Inherited Allow` → `Implicit Deny (Default)`.

---

### Hạng mục 4: Quy tắc Nghiệp vụ (Business Rules)

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Bất biến hạ nhãn (MAC) | Chủ sở hữu tài liệu không được phép tự hạ cấp nhãn bảo mật (VD: từ `SECRET` xuống `INTERNAL`); việc hạ nhãn bắt buộc qua quy trình phê duyệt của bộ phận An ninh thông tin và ghi Audit Log. |
| **BR-02** | Ưu tiên Explicit Deny (ACL) | Trong mọi bảng ACL, quy tắc `Deny` tường minh luôn thắng mọi quy tắc `Allow` kế thừa từ nhóm hoặc thư mục cha. |
| **BR-03** | Kiểm soát quyền Chia sẻ tiếp (DAC) | Người được cấp quyền `Read/Write` không mặc định có quyền chia sẻ tài nguyên cho người thứ ba trừ khi được gán tường minh quyền `Share` (hoặc `Owner`). |
| **BR-04** | Chống mồ côi khi Owner nghỉ việc (DAC) | Hệ thống phải hỗ trợ cơ chế chuyển giao quyền `Owner` tài nguyên sang quản lý trực tiếp hoặc tài khoản lưu trữ khi chủ sở hữu ban đầu ngừng hoạt động. |

---

### Hạng mục 5: Audit Log & Checklist QA

- **Sự kiện bắt buộc ghi log**: Thay đổi nhãn độ mật (MAC), thêm/sửa/xóa mục ACL, bẻ khóa kế thừa thư mục (`Break Inheritance`), từ chối truy cập trái nhãn (`MAC Violation`).
- **Checklist QA**:
  - [ ] *(MAC)* Test *No Read Up*: User cấp `1 (INTERNAL)` mở tài liệu cấp `2 (CONFIDENTIAL)` → bị chặn `403`.
  - [ ] *(MAC)* Test *No Write Down*: Tài khoản đang giữ phiên mức `3 (SECRET)` thử ghi nội dung ra tài liệu mức `0/1` → bị chặn.
  - [ ] *(MAC — Biba)* Test *No Read Down / No Write Up*: Tài khoản/tiến trình mức toàn vẹn thấp thử ghi vào dữ liệu toàn vẹn cao → bị chặn.
  - [ ] *(DAC/ACL)* Test xung đột nhóm: User thuộc đồng thời 1 nhóm `Allow` và 1 nhóm `Deny` → kết quả bắt buộc là `Deny`.
  - [ ] *(DAC/ACL)* Test ngắt kế thừa: Sửa ACL ở file con khi tắt kế thừa không làm ảnh hưởng quyền các file anh em khác.
