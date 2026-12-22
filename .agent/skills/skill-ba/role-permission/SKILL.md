---
name: role-permission
description: >-
  Kỹ năng thiết kế, phân tích và đặc tả phân quyền hệ thống (Role & Permission, Access Control, IAM) dành cho Business Analyst trong hệ sinh thái FPT (`skill-ba`). Kích hoạt bắt buộc bất cứ khi nào người dùng nhắc đến: phân quyền, ma trận phân quyền, role permission, RBAC, ABAC, ReBAC, PBAC, ACL, SoD (Segregation of Duties), Data Scope / Row-level permission, Job Title mapping, phân quyền theo cửa hàng/chi nhánh/tenant, kiểm soát truy cập API/UI, whitelist pilot, hoặc khi cần chọn mô hình phân quyền phù hợp cho hệ thống lớn/vừa.
---

# KỸ NĂNG THIẾT KẾ & ĐẶC TẢ PHÂN QUYỀN HỆ THỐNG (`role-permission`)

> **Thuộc bộ kỹ năng**: `skill-ba` (Business Analysis Core)  
> **Tham chiếu thực tế nội bộ**: [`references/ict-app-inventory-case-study.md`](references/ict-app-inventory-case-study.md) *(Confluence FRT — App Inventory ICT)*  
> **Tham chiếu chuẩn quốc tế**: [`references/access-control-models.md`](references/access-control-models.md)  
> **Template đặc tả**: [`templates/role-permission-spec-template.md`](templates/role-permission-spec-template.md)

---

## 1. TẠI SAO BA KHÔNG ĐƯỢC CHỈ VẼ BẢNG `ROLE × CHỨC NĂNG`?

Trong các hệ thống doanh nghiệp (ERP, Retail POS/Inventory, CRM, E-Commerce, Multi-tenant SaaS), việc chỉ liệt kê bảng `Role × Chức năng (O/X)` là **chưa đủ để Dev và QA triển khai an toàn**, vì dễ dẫn đến 4 lỗ hổng phổ biến:

1. **Lỗ hổng IDOR / Cross-Scope Data Leak**: User có quyền gọi chức năng `Xem chi tiết phiếu` (`O`), nhưng có xem được phiếu của **shop khác / chi nhánh khác / tenant khác** không? Nếu thiếu lớp *Data Scope*, Dev dễ bỏ qua kiểm tra ownership ở Backend (rủi ro *Broken Access Control* — nhóm lỗ hổng đứng đầu OWASP Top 10).
2. **Role Explosion (Bùng nổ Role)**: Cứ có thêm ngoại lệ theo phòng ban, cấp duyệt, vùng miền hay trạng thái chứng từ lại tạo thêm một Role mới → hệ thống phình to hàng trăm role không kiểm soát nổi.
3. **Đứt gãy giữa Quyền chức năng và Danh tính HR/IdP**: Tài liệu đặc tả Role tên `ShopEmployee`, nhưng khi vận hành thực tế lại không rõ **ai được gán Role này** (gán thủ công từng User ID, map theo Mã chức danh HR/Inside, hay đồng bộ qua SSO/SCIM), và không phân biệt **DEV/UAT** với **PROD Pilot**.
4. **Vi phạm Tách biệt nhiệm vụ (SoD — Segregation of Duties)**: Một người vừa có quyền tạo/sửa phiếu hoặc giao dịch, vừa tự duyệt/hoàn tất giao dịch đó mà không có chốt chặn kiểm soát rủi ro gian lận.

Vì vậy, một thiết kế phân quyền chuẩn mực do BA chủ trì phải bao phủ đủ **4 lớp**: **Model (Mô hình)** → **Identity Binding (Gán Role/Chủ thể)** → **Function Matrix (Quyền thao tác)** → **Data Scope & Context Guardrails (Phạm vi dữ liệu & Rule)**.

---

## 2. QUY TRÌNH 6 BƯỚC THIẾT KẾ PHÂN QUYỀN CHO BA

### Bước 1: Chọn Mô hình Phân quyền Phù hợp (Model Selection)
Đọc [`references/access-control-models.md`](references/access-control-models.md) khi cần đối chiếu sâu các mô hình. Tóm tắt hướng chọn nhanh theo bài toán:

| Đặc thù bài toán / Hệ thống | Mô hình khuyến nghị | Lý do & Ví dụ thực tế |
| :--- | :--- | :--- |
| Hệ thống nghiệp vụ chuẩn theo vai trò tổ chức (Admin, CSKH, Kế toán) | **RBAC** *(chuẩn NIST/INCITS 359)* | Đơn giản, dễ audit, bám sát sơ đồ tổ chức. |
| Hệ thống chuỗi cửa hàng / nhiều chi nhánh / nhiều phòng ban (như App Kiểm kê, POS, CRM) | **Hybrid: RBAC + Data Scope (ABAC nhẹ)** | Role quyết định *được làm gì* (`O/X`), thuộc tính *Shop/Chi nhánh/Khu vực* quyết định *trên dữ liệu nào*. |
| Quy tắc động phức tạp (giờ làm việc, hạn mức tiền, phân loại bảo mật, IP/VPN, thiết bị) | **ABAC / PBAC** *(NIST SP 800-162, OPA/Cedar)* | Tách policy ra khỏi code, tránh bùng nổ Role khi nhiều điều kiện giao thoa. |
| Hệ thống cộng tác chia sẻ tài nguyên lồng nhau (Folder/Doc/Project/Workspace nhiều cấp) | **ReBAC** *(Google Zanzibar, OpenFGA, SpiceDB)* | Quyền thừa kế theo đồ thị quan hệ (`User → Team → Folder → File`). |
| Quy trình tài chính, duyệt chi, kho vận cần chống gian lận | **Constrained RBAC + SoD (Maker-Checker)** | Cấm 1 user đồng thời giữ 2 vai trò xung đột hoặc tự duyệt phiếu do mình tạo. |
| Quyền quản trị đặc quyền cao (DB Admin, Prod Deploy, Config giá/chính sách) | **PAM + JIT (Just-In-Time)** | Không cấp quyền thường trực (*Zero Standing Privilege*), cấp tạm theo ticket & ghi log phiên. |
| API mở cho bên thứ 3 / Microservices / SSO | **OAuth 2.0 Scopes + OIDC Claims (JWT)** | Scope kiểm soát quyền ở tầng API delegation; Claims mang thuộc tính vào ABAC/RBAC nội bộ. |

---

### Bước 2: Định nghĩa Danh mục Role & Cơ chế Gán Danh tính (Role Catalog & Identity Binding)
Không chỉ đặt tên Role, BA phải xác định rõ **Nguồn gán Role (Assignment Source)** cho từng nhóm đối tượng:

1. **Danh mục Role chuẩn hóa**:
   - Đặt mã Role tiếng Anh ngắn gọn, nhất quán (`PascalCase` hoặc `UPPER_SNAKE_CASE`), kèm tên tiếng Việt và mô tả trách nhiệm cốt lõi (VD: `ShopEmployee` — Nhân viên shop; `ShopManager` — Quản lý shop; `KSNB` — Kiểm soát nội bộ; `Admin` — Admin hệ thống).
2. **Chọn cơ chế gán Role (Identity Binding)**:
   - **Mapping theo Mã chức danh HR / Inside** *(khuyến nghị cho vận hành quy mô lớn)*: VD `00013 - NV Bán hàng` → `ShopEmployee`; `00004 - Trưởng quản lý cửa hàng` → `ShopManager`. Giảm thao tác cấp tay khi nhân sự luân chuyển.
   - **Gán theo Danh sách User Whitelist / Pilot** *(chỉ dùng cho giai đoạn Pilot giới hạn shop/nhóm user)*: Bắt buộc ghi rõ **phạm vi (Shop/Đơn vị)**, **ngày hiệu lực**, **trạng thái (`Active` / `Revoked`)** — tránh để danh sách nhân viên gạch ngang khó kiểm soát trên wiki.
   - **Gán trực tiếp trên IAM / Admin Portal**: Áp dụng cho `Admin`, `Audit`, tài khoản hệ thống.
3. **Tách biệt theo Môi trường (`DEV / CI / UAT` vs `PROD`)**:
   - Đặc tả riêng bảng mapping tài khoản/chức danh test ở `DEV/UAT` và cấu hình thực tế ở `PROD` để tránh lộ hoặc lẫn quyền test lên môi trường thật.

---

### Bước 3: Chuẩn hóa Quyền & Lập Ma trận Phân quyền (Permission Matrix)
Tuân thủ quy ước nhất quán để FE, BE và QA map trực tiếp được sang code/test case:

1. **Quy ước đặt mã Permission (`Permission Name (EN)`)**:
   - Dùng cấu trúc phân cấp: `<Domain>_<Entity>_[SubEntity]_<Action>` (VD theo chuẩn App Inventory ICT: `Inventory_Login`, `Inventory_Slip_Create`, `Inventory_Slip_Detail_Update`, `Inventory_Deviation_Slip_Complete`).
   - Action chuẩn hóa: `View`, `List`, `Search`, `Filter`, `Detail_View`, `Create`, `Update`, `Delete`, `Complete`, `Approve`, `Reject`, `Cancel`, `Export`, `Import`, `Config`.
2. **Ký hiệu rõ ràng trong Ma trận**:
   - Dùng **`O` (Có quyền)** và **`X` (Không có quyền)** *(theo quy ước FRT ICT)*, hoặc **`Có` / `Không`** (khi nhúng trong URD chuẩn FPT theo `urd-template.md`), kèm bảng **Legend** ở đầu mục.
   - **Bắt buộc có cột `Note` / `Ràng buộc Data Scope & Business Rule`** cạnh bảng ma trận — tuyệt đối không tách rời ràng buộc dữ liệu khỏi permission!
3. **Tỷ lệ cột khi đưa vào tài liệu Word (URD/PRD FPT)**:
   - Canh tổng bề rộng = **100%**, cột mô tả/tên chức năng chiếm tỷ lệ chính (khoảng 40%–55%), mỗi cột Role chia đều phần còn lại (`ba-senior/SKILL.md`).

---

### Bước 4: Đặc tả Phân quyền Dữ liệu, Ngữ cảnh & SoD (Data Scope, ABAC & SoD)
Với mỗi chức năng nhạy cảm hoặc liên quan dữ liệu nhiều đơn vị, BA phải trả lời đủ 4 câu hỏi:

1. **Row-Level / Data Scope**: User thấy và tác động được bản ghi nào?
   - `Own`: Chỉ bản ghi do chính user tạo (`created_by == current_user`).
   - `Unit / Shop`: Tất cả bản ghi thuộc đơn vị/cửa hàng user được phân quyền (`record.shop_code IN user.assigned_shops`). Lưu ý tách rõ trường hợp *người tạo ≠ người sửa/lưu nhưng cùng thuộc 1 shop* (như nghiệp vụ `Inventory_Slip_Create`).
   - `Hierarchy`: Đơn vị hiện tại + các đơn vị con bên dưới (Vùng → Khu vực → Shop).
   - `Global`: Toàn hệ thống (thường chỉ dành cho `KSNB`, `Admin`, `Audit`).
2. **Column / Field-Level Security**: Có trường dữ liệu nhạy cảm nào cần che/ẩn hoặc chỉ cho đọc theo Role không? (VD: giá vốn, chiết khấu nội bộ, số CCCD/tài khoản ngân hàng mask `****4821`, PII).
3. **State-Based / Context Constraints (TBAC/ABAC)**: Quyền có phụ thuộc **trạng thái phiếu** hay điều kiện ngữ cảnh không?
   - VD: Chỉ được `Update`/`Cancel` khi phiếu ở trạng thái `Nháp / Mở`; khi phiếu `Đã đóng` chỉ còn `View`.
4. **Segregation of Duties (SoD)**: Có cặp hành động nào phải tách người thực hiện không?
   - Khai báo thành bảng Business Rules dùng mã **`BR-01`, `BR-02`...** (reset từ `BR-01` cho mỗi phân hệ mới theo Global Rule 23).

---

### Bước 5: Đặc tả Hành vi UI/API, Vòng đời Quyền & Audit Log
Để Dev không tự suy diễn khi triển khai:

1. **Hành vi phía UI (Client-side UX)**:
   - Khi Role không có quyền (`X`): **Ẩn hẳn** menu/nút hay **Hiển thị nhưng Disable** kèm tooltip giải thích? (Mặc định: ẩn menu/action với chức năng không thuộc vai trò; disable + thông báo khi bị chặn do trạng thái hoặc phạm vi).
2. **Hành vi phía Backend / API (Server-side Enforcement — Bắt buộc)**:
   - **Deny by Default & Fail Securely**: Mọi API endpoint phải kiểm tra lại cả *Function Permission* lẫn *Data Scope (Anti-IDOR)* ở server, không tin tưởng việc FE đã ẩn nút.
   - Quy định rõ mã trả về: `401 Unauthorized` (chưa đăng nhập / token hết hạn) vs `403 Forbidden` (đã đăng nhập nhưng không đủ quyền hoặc truy cập sai `shop_code`/dữ liệu ngoài phạm vi) kèm message nghiệp vụ chuẩn.
3. **Vòng đời & Vận hành (Lifecycle & Rollout)**:
   - **Joiner / Mover / Leaver**: Nhân sự chuyển shop hoặc đổi chức danh trên Inside/HRIS → hệ thống tự cập nhật hay phải đồng bộ batch/real-time? Token đang sống (JWT TTL) xử lý thu hồi ra sao khi bị hạ quyền?
   - **Audit Trail**: Mọi thay đổi phân quyền (cấp/thu hồi role, sửa mapping chức danh) và các action nhạy cảm (`Approve`, `Complete`, `Cancel`, `Export`) phải ghi log: `who`, `when`, `from_role/to_role`, `target_id`, `ip/device`.

---

### Bước 6: Checklist Tự Kiểm Định (Self-Audit Gate)
Trước khi bàn giao đặc tả phân quyền cho Dev/QA hoặc nhúng vào URD/PRD:

- [ ] Đã chọn đúng mô hình phân quyền (RBAC / Hybrid RBAC+Data Scope / ABAC / ReBAC / PBAC / SoD / PAM-JIT) và giải thích lý do chưa?
- [ ] Mọi Role đều có **nguồn gán rõ ràng** (HR Job Title / IAM Group / Whitelist có ngày hiệu lực) và phân tách **DEV/UAT vs PROD**?
- [ ] Mọi dòng trong Permission Matrix đều gắn **Data Scope** (Own / Shop / Hierarchy / Global) và kiểm tra điều kiện **trạng thái phiếu**?
- [ ] Đã rà soát các điểm **SoD** (tạo vs duyệt/hoàn tất) và đánh mã quy tắc chuẩn **`BR-01, BR-02...`** (không thêm tiền tố)?
- [ ] Đã đặc tả hành vi **UI** (ẩn/disable), **BE Enforcement** (`401`/`403`, Anti-IDOR), **Offboarding/Transfer**, và **Audit Log**?
- [ ] Nếu xuất ra `.doc`/`.docx`/`.xlsx`: đã tuân thủ font `Times New Roman`, bảng ≤ 100% sườn trang, và chạy `audit_deliverable.py` đạt 0 ERROR?

---

## 3. HƯỚNG DẪN SỬ DỤNG TÀI LIỆU THAM KHẢO TRONG SKILL

| Khi bạn cần... | Đọc file này |
| :--- | :--- |
| Tra cứu đầy đủ các mô hình phân quyền ở các hệ thống lớn (NIST, Google Zanzibar, AWS Cedar, OPA, Entra, Salesforce, SAP, Keycloak, OAuth2, SoD, PAM/JIT...) để tư vấn kiến trúc hoặc chọn giải pháp | [`references/access-control-models.md`](references/access-control-models.md) |
| Xem lại phân tích chi tiết mẫu phân quyền thực tế của FPT Retail từ Confluence (`App Inventory ICT`) và các bài học áp dụng | [`references/ict-app-inventory-case-study.md`](references/ict-app-inventory-case-study.md) |
| Soạn nhanh một bản đặc tả Role & Permission đầy đủ theo chuẩn BA để đưa vào Confluence, URD hoặc giao cho Dev/QA | [`templates/role-permission-spec-template.md`](templates/role-permission-spec-template.md) |
