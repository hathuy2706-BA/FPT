# TEMPLATE PHÂN QUYỀN: ROLE-REBAC (RELATIONSHIP-BASED ACCESS CONTROL)

> **Chuẩn tham chiếu**: **Google Zanzibar** (*Google's Consistent, Global Authorization System*), **OpenFGA (CNCF)**, **SpiceDB (AuthZed)**  
> **Khi nào dùng**: Hệ thống cộng tác, quản lý tài nguyên phân cấp lồng nhau nhiều tầng (Organization → Workspace → Folder → Document/Project/Ticket) hoặc có chia sẻ ngang hàng linh hoạt giữa người dùng/nhóm.  
> **Khi nào KHÔNG nên dùng đơn lẻ**: Khi quy tắc phụ thuộc chủ yếu biểu thức toán học động (VD: hạn mức tiền, giờ hành chính) → kết hợp cùng ABAC/PBAC tại [`Role-Hybrid.md`](Role-Hybrid.md).

---

## PHẦN 1: CÁC BƯỚC THỰC HIỆN PHÂN QUYỀN REBAC (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Mô hình hóa Các Thực thể Tài nguyên (Entity Types) | Vẽ cây phân cấp thực thể (`user`, `group`, `org`, `folder`, `document`) và quan hệ chứa (*parent-child*). |
| **Bước 2** | Định nghĩa Quan hệ Trực tiếp & Quyền Suy diễn (Schema / Namespace) | Khai báo các `relation` trực tiếp (`owner`, `editor`, `viewer`, `member`) và luật thừa kế (`permission = relation OR parent->relation`). |
| **Bước 3** | Thiết kế Cấu trúc Relationship Tuples | Chuẩn hóa bộ ba `<object>#<relation>@<subject>` để lưu và đồng bộ khi tạo, chia sẻ, hoặc xóa tài nguyên. |
| **Bước 4** | Quy định Luật Đồng bộ Vòng đời Tuple (Lifecycle Sync) | Xác định rõ hành động nghiệp vụ nào (tạo folder, chuyển thư mục cha, rời nhóm) sẽ sinh/xóa Tuple nào. |
| **Bước 5** | Xử lý Tính Nhất quán Nhân quả (Causal Consistency / ZedToken) | Ngăn lỗi "vừa thu hồi chia sẻ nhưng user vẫn đọc được trong vài giây" bằng cơ chế token nhất quán. |
| **Bước 6** | Đặc tả Truy vấn Ngược (`ListObjects` / `Check`) & Chống Rò rỉ Đồ thị | Quy định hành vi kiểm tra quyền xem danh sách (tránh N+1 query) và thông báo `403/404` không làm lộ sự tồn tại tài nguyên bí mật. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Sơ đồ Đồ thị Quan hệ Thực thể (Authorization Graph Model)
2. **Hạng mục 2**: Schema Định nghĩa Loại & Luật Kế thừa (Namespace / Model Definition)
3. **Hạng mục 3**: Bảng Vòng đời Relationship Tuples (`Write` / `Delete` Events)
4. **Hạng mục 4**: Chính sách Nhất quán Phân tán (Consistency Token / Anti-Stale-Read)
5. **Hạng mục 5**: Quy tắc Nghiệp vụ (`BR-01, BR-02...`) & Xử lý Truy vấn Danh sách (`ListObjects`)
6. **Hạng mục 6**: Hành vi UI/API, Chống Lộ Tài nguyên & Checklist QA

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Sơ đồ Đồ thị Quan hệ Thực thể
```mermaid
flowchart LR
    U[user] -->|member| G[group]
    U -->|admin / member| O[organization]
    G -->|member| O
    O -->|org| F[folder]
    F -->|parent| F
    F -->|parent| D[document]
    U -->|owner / editor / viewer| D
    G -->|editor / viewer| F
```

---

### Hạng mục 2: Schema Định nghĩa Loại & Luật Kế thừa (Kiểu OpenFGA / Zanzibar)

| Object Type | Relation / Permission | Chủ thể hợp lệ (`Allowed Subjects`) | Luật suy diễn / Kế thừa (`Rewrite Rule`) | Ý nghĩa nghiệp vụ |
| :--- | :--- | :--- | :--- | :--- |
| `group` | `member` | `user`, `group#member` | Trực tiếp (hỗ trợ nhóm lồng nhóm có giới hạn độ sâu) | Thành viên của nhóm. |
| `folder` | `parent` | `folder` | Trực tiếp | Thư mục cha chứa thư mục hiện tại. |
| `folder` | `editor` | `user`, `group#member` | `direct_editor OR parent->editor` | Sửa được thư mục và kế thừa cho thư mục con. |
| `folder` | `viewer` | `user`, `group#member` | `direct_viewer OR editor OR parent->viewer` | Xem được thư mục (kế thừa từ quyền `editor` hoặc cha). |
| `document` | `parent` | `folder` | Trực tiếp | Thư mục chứa tài liệu. |
| `document` | `owner` | `user` | Trực tiếp | Chủ sở hữu tài liệu (toàn quyền xóa & chia sẻ). |
| `document` | `editor` | `user`, `group#member` | `direct_editor OR owner OR parent->editor` | Chỉnh sửa tài liệu. |
| `document` | `viewer` | `user`, `group#member` | `direct_viewer OR editor OR parent->viewer` | Xem tài liệu. |
| `document` | `can_delete` | `—` *(Computed)* | `owner` | Chỉ chủ sở hữu trực tiếp được xóa tài liệu. |

---

### Hạng mục 3: Bảng Vòng đời Relationship Tuples (`Write` / `Delete` Events)

| Sự kiện nghiệp vụ | Thao tác Tuple | Tuple mẫu (`object#relation@subject`) | Điều kiện đồng bộ (Transaction) |
| :--- | :---: | :--- | :--- |
| User A tạo `document:D1` trong `folder:F1` | **Write** | `document:D1#owner@user:A`<br>`document:D1#parent@folder:F1` | Ghi atomic cùng giao dịch tạo document (hoặc Outbox). |
| User A chia sẻ `folder:F1` cho `group:G1` quyền sửa | **Write** | `folder:F1#editor@group:G1#member` | Kiểm tra User A có quyền `share/owner` trước khi ghi. |
| Di chuyển `document:D1` từ `folder:F1` sang `folder:F2` | **Delete + Write** | Xóa `document:D1#parent@folder:F1`<br>Ghi `document:D1#parent@folder:F2` | Phải thực hiện trong 1 transaction để không mất hoặc thừa quyền. |
| Thu hồi quyền xem của `user:B` trên `document:D1` | **Delete** | Xóa `document:D1#viewer@user:B` | Sinh ngay **Consistency Token** mới cho resource `D1`. |
| Xóa `document:D1` | **Delete All** | Xóa toàn bộ tuple có `object = document:D1` | Tránh *orphan tuples* (tuple mồ côi) trong đồ thị. |

---

### Hạng mục 4: Chính sách Nhất quán Phân tán (Causal Consistency)
- **Vấn đề (New Enemy Problem)**: Khi User A vừa thu hồi quyền của User B trên `document:D1` và cập nhật nội dung mới, nếu hệ thống đọc cache/replica cũ của ReBAC, User B có thể vẫn xem được nội dung mới trong thời gian trễ đồng bộ.
- **Cơ chế bắt buộc**:
  - Mỗi lần ghi/xóa Tuple thành công, Authorization Engine trả về một `consistency_token` (tương đương *ZedToken* trong Zanzibar / SpiceDB).
  - Lưu `consistency_token` mới nhất gắn với `resource_id` trong Metadata DB.
  - Khi gọi `Check(user, permission, resource)`, truyền kèm `consistency_token` tối thiểu phải đạt (*at_least_as_fresh*) — không bao giờ dùng cache cũ hơn token này cho thao tác nhạy cảm.

---

### Hạng mục 5: Quy tắc Nghiệp vụ (Business Rules)

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Giới hạn độ sâu lồng nhau | Độ sâu lồng ghép nhóm (`group#member@group#member`) và cây thư mục không vượt quá `[N, VD: 10]` tầng; hệ thống phải từ chối tạo vòng lặp (*cycle detection*). |
| **BR-02** | Bảo toàn nguyên tắc xóa hoàn toàn | Khi xóa một thực thể (`group`, `folder`, `document`), mọi Tuple liên quan (cả chiều đi và chiều đến) phải được dọn sạch để tránh cấp quyền nhầm nếu ID bị tái sử dụng. |
| **BR-03** | Chống lộ sự tồn tại tài nguyên | Khi user chưa có bất kỳ quyền xem nào trên một `document` riêng tư, API truy cập trực tiếp ID đó trả về `HTTP 403` hoặc `404` nhất quán, không trả tên tài liệu trong thông báo lỗi. |

---

### Hạng mục 6: Hành vi UI/API & Checklist QA

- **Hiển thị danh sách (`ListObjects`)**: Khi người dùng mở màn hình danh sách hàng nghìn tài liệu, Backend sử dụng API `ListObjects` / Reverse-Expand kết hợp lọc DB (không lặp gọi `Check` từng dòng gây N+1).
- **Giải thích nguồn quyền trên UI ("Why does user have access?")**: Nên hỗ trợ hiển thị đường dẫn kế thừa (VD: *"Có quyền Sửa vì thuộc Nhóm Engineering được chia sẻ Thư mục Cha"*).

**Checklist kiểm thử QA**:
- [ ] Test kế thừa đa cấp: Cấp quyền `editor` ở `folder:Cha` → kiểm tra tự động có quyền `viewer` và `editor` ở `document:Con`.
- [ ] Test thu hồi tức thời (Consistency): Thu hồi quyền của User B trên `document:D1`, ngay lập tức dùng User B gọi `GET /documents/D1` → bắt buộc trả `403/404`.
- [ ] Test chống vòng lặp: Thử gán `group:A` là thành viên của `group:B` và `group:B` là thành viên của `group:A` → hệ thống phải chặn hoặc đánh giá không bị treo/infinite loop.
- [ ] Test di chuyển thư mục: Chuyển `document` từ thư mục công khai sang thư mục mật → quyền kế thừa cũ phải mất ngay lập tức.
