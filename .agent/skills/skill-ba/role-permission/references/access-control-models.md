# TỔNG HỢP CÁC MÔ HÌNH & LOẠI PHÂN QUYỀN HỆ THỐNG CHUẨN QUỐC TẾ (ENTERPRISE ACCESS CONTROL)

> Tài liệu này tổng hợp các mô hình phân quyền (Access Control Models), cơ chế thực thi (Enforcement Mechanisms) và chuẩn vận hành (Governance/IAM) đang được áp dụng tại các hệ thống lớn, đối chiếu theo các tiêu chuẩn chính thức của **NIST**, **TCSEC**, **OWASP**, **IETF OAuth 2.0** và kiến trúc của các nền tảng lớn (**AWS IAM, Google Zanzibar/Cloud IAM, Microsoft Entra ID, Salesforce, SAP, Keycloak, OPA, AWS Cedar**).

---

## MỤC LỤC NHANH
1. [Nhóm 1: Các mô hình kiểm soát truy cập nền tảng (Core Models)](#1-nhóm-1-các-mô-hình-kiểm-soát-truy-cập-nền-tảng)
2. [Nhóm 2: Các mô hình phân quyền doanh nghiệp hiện đại (Enterprise & Fine-Grained Models)](#2-nhóm-2-các-mô-hình-phân-quyền-doanh-nghiệp-hiện-đại)
3. [Nhóm 3: Cơ chế phân quyền dựa trên Token, Giao thức & Khả năng (Protocol & Token Mechanisms)](#3-nhóm-3-cơ-chế-phân-quyền-dựa-trên-token-giao-thức--khả-năng)
4. [Nhóm 4: Kiểm soát quản trị, Tuân thủ & Đặc quyền (Governance, Compliance & Zero Trust)](#4-nhóm-4-kiểm-soát-quản-trị-tuân-thủ--đặc-quyền)
5. [Bảng so sánh áp dụng tại các Hệ thống Lớn thực tế](#5-bảng-so-sánh-áp-dụng-tại-các-hệ-thống-lớn-thực-tế)
6. [Khuyến nghị Kiến trúc Lai (Hybrid) cho BA/SA](#6-khuyến-nghị-kiến-trúc-lai-hybrid-cho-basa)

---

## 1. NHÓM 1: CÁC MÔ HÌNH KIỂM SOÁT TRUY CẬP NỀN TẢNG

### 1.1. DAC — Discretionary Access Control (Kiểm soát truy cập tùy ý)
- **Chuẩn tham chiếu**: TCSEC ("Orange Book"), POSIX file permissions, Windows NTFS ACL, NIST SP 800-53.
- **Cơ chế**: Chủ sở hữu tài nguyên (Owner) toàn quyền quyết định ai được truy cập tài nguyên đó và với quyền gì (Đọc/Ghi/Thực thi).
- **Ưu điểm**: Linh hoạt tối đa cho người dùng cuối (VD: tự chia sẻ file/thư mục cá nhân).
- **Nhược điểm**: Dễ mất kiểm soát quyền lan rộng (*permission sprawl*), khó kiểm toán tập trung, rủi ro lộ dữ liệu nếu user chia sẻ nhầm.
- **Ứng dụng thực tế**: Hệ điều hành (Linux/Windows file system), chia sẻ tài liệu cá nhân.

### 1.2. MAC — Mandatory Access Control (Kiểm soát truy cập bắt buộc)
- **Chuẩn tham chiếu**: TCSEC ("Orange Book"), mô hình toán học **Bell-LaPadula** (bảo mật: *no read up, no write down*), **Biba** (toàn vẹn: *no read down, no write up*), nguyên tắc **Tranquility** (*Strong/Weak*), NIST SP 800-53 (AC-3).
- **Cơ chế**: Quyền truy cập do **cơ quan/chính sách trung tâm** cưỡng chế bằng nhãn bảo mật (*Security Labels/Clearance*: Public, Confidential, Secret, Top Secret). Chủ sở hữu dữ liệu **không thể tự ý thay đổi** quyền chia sẻ.
- **Ưu điểm**: Độ an toàn cao nhất, chống rò rỉ dữ liệu có hệ thống.
- **Nhược điểm**: Cứng nhắc, chi phí quản trị và gán nhãn dữ liệu rất cao.
- **Ứng dụng thực tế**: Quốc phòng, tình báo, hệ điều hành bảo mật cao (**SELinux**), hệ thống phân loại dữ liệu mật cấp chính phủ.

### 1.3. ACL — Access Control List (Danh sách kiểm soát truy cập)
- **Cơ chế**: Là cấu trúc dữ liệu gắn trực tiếp lên từng đối tượng tài nguyên (file, bảng, bản ghi, API route), liệt kê tường minh cặp `(Subject/User/Group → Allowed Operations)`.
- **Ưu điểm**: Dễ hiểu ở mức thấp, kiểm tra trực tiếp trên tài nguyên.
- **Nhược điểm**: Khó bảo trì khi số lượng user và resource lên đến hàng triệu; khó trả lời câu hỏi *"User A hiện có quyền trên những tài nguyên nào?"*.
- **Ứng dụng thực tế**: Network Firewall / Router ACL, POSIX/NTFS ACL, S3 Bucket ACL (đang được AWS khuyến nghị chuyển sang Policy-based).

---

## 2. NHÓM 2: CÁC MÔ HÌNH PHÂN QUYỀN DOANH NGHIỆP HIỆN ĐẠI

### 2.1. RBAC — Role-Based Access Control (Phân quyền theo Vai trò)
- **Chuẩn tham chiếu**: **ANSI/INCITS 359-2012 [R2022]** (chuẩn chính thức phát triển từ mô hình NIST).
- **Cơ chế**: Quyền (Permissions) được gom vào Vai trò (Roles); Người dùng (Users) được gán vào Roles (`UA`), và trong mỗi **`Session`** user chỉ kích hoạt tập con các Role cần thiết (*Least Privilege*).
- **4 thành phần chính thức của chuẩn ANSI/INCITS 359**:
  1. **Core RBAC (`RBAC0`)**: Tập nền tảng bắt buộc gồm `Users`, `Roles`, `Objects`, `Operations`, `Permissions`, `UA`, `PA` và **`Sessions`**.
  2. **Hierarchical RBAC (`RBAC1`)**: Hỗ trợ kế thừa vai trò gồm **General Hierarchy** (đa kế thừa) và **Limited Hierarchy** (cây đơn kế thừa).
  3. **Static Separation of Duty (`SSD` / `RBAC2`)**: Cấm gán đồng thời các Role xung đột cho cùng 1 User.
  4. **Dynamic Separation of Duty (`DSD` / `RBAC3`)**: Cấm kích hoạt đồng thời các Role xung đột trong cùng 1 **Session**.
- **Ưu điểm**: Khớp tự nhiên với cơ cấu tổ chức doanh nghiệp, dễ kiểm toán tuân thủ (SOX, ISO 27001, PCI-DSS).
- **Nhược điểm**: Dễ gặp hiện tượng **Role Explosion (Bùng nổ Role)** khi phát sinh quá nhiều biến thể quyền theo chi nhánh, hạn mức, thời gian hoặc ngoại lệ cá nhân.
- **Ứng dụng thực tế**: Hầu hết hệ thống ERP, CRM, Back-office doanh nghiệp, Kubernetes RBAC, App nội bộ (như App Inventory ICT của FRT).

### 2.2. ABAC — Attribute-Based Access Control (Phân quyền theo Thuộc tính)
- **Chuẩn tham chiếu**: **NIST SP 800-162** (*Guide to Attribute Based Access Control*), **OASIS XACML**.
- **Cơ chế**: Quyết định truy cập được tính toán động tại thời điểm yêu cầu (real-time) dựa trên tổ hợp 4 nhóm thuộc tính (*Subject, Resource, Action, Environment*), trả về 1 trong 4 kết quả chuẩn XACML (**`Permit`**, **`Deny`**, **`NotApplicable`**, **`Indeterminate`**) thông qua các Combining Algorithms (như `Deny-Unless-Permit`, `Deny-Overrides`), và có thể kèm **`Obligations`** (bắt buộc PEP thực thi) hoặc **`Advice`** (khuyến nghị).
- **Ưu điểm**: Cực kỳ linh hoạt và chi tiết (*fine-grained*), giải quyết triệt để bài toán *Role Explosion* và phân quyền theo ngữ cảnh/dữ liệu (*Row-Level Security / Data Scope*).
- **Nhược điểm**: Khó trực quan hóa toàn cục ("Ai xem được cái gì?"), cần chuẩn hóa dữ liệu thuộc tính từ nhiều nguồn (HR, MDM, Asset).
- **Ứng dụng thực tế**: AWS IAM Conditions, Google Cloud IAM Conditions, Microsoft Entra Conditional Access, hệ thống Zero Trust.

### 2.3. PBAC — Policy-Based Access Control (Phân quyền dựa trên Chính sách / Policy-as-Code)
- **Cơ chế**: Một bước tiến hóa triển khai của ABAC, trong đó toàn bộ quy tắc phân quyền được viết thành **chính sách khai báo độc lập (Policy-as-Code)** tách khỏi mã nguồn ứng dụng, đánh giá tập trung bởi **PDP (Policy Decision Point)** thông qua **PEP (Policy Enforcement Point)**.
- **Công cụ chuẩn công nghiệp**: **Open Policy Agent (OPA / ngôn ngữ Rego)**, **AWS Cedar** (hỗ trợ `permit`/`forbid`, `when`/`unless`, phân cấp `in`, `Template-linked policies` và kiểm chứng toán học *automated reasoning*), **Cerbos**.
- **Ưu điểm**: Tập trung hóa logic phân quyền cho nhiều microservices; dễ review như code (Git PR, unit test policy); chứng minh hình thức không hở quyền.
- **Nhược điểm**: Tăng độ phức tạp hạ tầng khi phải đồng bộ dữ liệu ngữ cảnh vào Policy Engine.

### 2.4. ReBAC — Relationship-Based Access Control (Phân quyền theo Quan hệ Đồ thị)
- **Chuẩn tham chiếu**: **Google Zanzibar** (*USENIX ATC '19*), **OpenFGA (CNCF)**, **SpiceDB (AuthZed)**.
- **Cơ chế**: Quyền truy cập được quyết định dựa trên **đồ thị quan hệ (Relationship Graph)** giữa Chủ thể và Tài nguyên thông qua các bộ ba (*relation tuples*): `object#relation@subject`.
- **Đặc điểm kỹ thuật nổi bật (Zanzibar)**:
  - **Userset Rewrites**: Gồm `_this`, *Computed Userset*, *Tuple-to-Userset (`->`)* cùng 3 phép toán tập hợp: **Union (`OR`)**, **Intersection (`AND`)**, và **Exclusion (`BUT NOT`)**.
  - **Causal Consistency (`Zookie` / `ZedToken`)**: Snapshot token giải quyết triệt để lỗi phân tán (*New Enemy Problem*) khi vừa thu hồi quyền chia sẻ xong nhưng read-replica chưa kịp đồng bộ.
- **Ưu điểm**: Mạnh nhất cho hệ thống có cấu trúc lồng nhau sâu (Workspace → Folder → Document) và chia sẻ cộng tác linh hoạt.
- **Nhược điểm**: Không tối ưu cho các biểu thức toán học/ngữ cảnh động thuần túy (VD: hạn mức duyệt tiền `amount < 50_000_000` hay kiểm tra giờ làm việc).

### 2.5. TBAC — Task-Based Access Control (Phân quyền theo Tác vụ / Trạng thái Quy trình)
- **Chuẩn tham chiếu**: **Roshan K. Thomas & Ravi Sandhu**.
- **Cơ chế**: Quản lý ủy quyền chủ động (*active security*) theo từng bước công việc (*Authorization Steps*), các trạng thái bảo vệ (*Protection States*) và tập người được ủy thác (*Trustee Sets*), tự động cấp và thu hồi quyền khi tác vụ chuyển trạng thái.
- **Ví dụ thực tế**: Nhân viên chỉ có quyền chỉnh sửa phiếu kiểm kê khi phiếu ở trạng thái `Mở`; khi phiếu chuyển sang `Đã đóng` hoặc `Hoàn tất`, quyền sửa tự động mất.

### 2.6. OrBAC — Organization-Based Access Control (Phân quyền theo Cấu trúc Tổ chức)
- **Chuẩn tham chiếu**: **Anas Abou El Kalam et al.**.
- **Cơ chế**: Trừu tượng hóa chính sách phân quyền tách biệt khỏi kiến trúc kỹ thuật, ánh xạ theo **từng Tổ chức (`Organization`)**: `Role` (chủ thể), `Activity` (hành động nghiệp vụ), `View` (góc nhìn dữ liệu) và `Context` thông qua 4 quy tắc Deontic: **Permission**, **Prohibition**, **Obligation**, và **Recommendation**. Phù hợp với tập đoàn đa công ty con / đa bệnh viện / đa đơn vị độc lập.

---

## 3. NHÓM 3: CƠ CHẾ PHÂN QUYỀN DỰA TRÊN TOKEN, GIAO THỨC & KHẢ NĂNG

### 3.1. OAuth 2.0 Scopes & Claims-Based Access Control (OIDC / JWT / SAML)
- **Chuẩn tham chiếu**: **RFC 6749**, **RFC 9700 (OAuth 2.0 Security BCP)**, **RFC 7636 (PKCE)**, **RFC 9068 (JWT Access Token `typ: at+jwt`)**, **RFC 9449 (DPoP)**, **RFC 8705 (mTLS)**, **RFC 9470 (Step-Up Auth)**, **OIDC**.
- **Cơ chế**:
  - **OAuth 2.0 Scopes**: Chuỗi quyền thô gắn trong Access Token (VD: `read:orders`, `write:inventory`), giải quyết bài toán **ủy quyền API (API Delegation)**. Scopes **không đủ** để phân quyền chi tiết ở mức bản ghi.
  - **Claims-Based (`RFC 9068` / JWT / SAML)**: Các cặp key-value đã ký số trong token (`sub`, `scope`, `roles`, `tenant_id`, `acr`, `cnf`) làm đầu vào cho RBAC/ABAC và gắn kết khóa người gửi (*Sender-Constrained Tokens*: **DPoP / mTLS**) theo **RFC 9700**.

### 3.2. CapBAC — Capability-Based Access Control (Phân quyền theo Token Năng lực)
- **Cơ chế**: Thay vì kiểm tra danh sách quyền tại server theo danh tính người gọi, hệ thống cấp một **Capability Token không thể giả mạo** chứa sẵn tham chiếu tới tài nguyên + quyền hạn được phép (VD: Pre-signed URL của AWS S3, Macaroons, UCAN). Ai sở hữu token hợp lệ thì được thực hiện đúng hành động ghi trong token cho đến khi hết hạn.

### 3.3. UMA — User-Managed Access
- **Chuẩn tham chiếu**: Kantara Initiative UMA 2.0 (mở rộng trên OAuth 2.0), được hỗ trợ trong **Keycloak Authorization Services**.
- **Cơ chế**: Cho phép chính chủ sở hữu tài nguyên quản lý tập trung chính sách chia sẻ dữ liệu của mình cho bên thứ ba thông qua một Authorization Server độc lập.

---

## 4. NHÓM 4: KIỂM SOÁT QUẢN TRỊ, TUÂN THỦ & ĐẶC QUYỀN

### 4.1. SoD — Segregation / Separation of Duties (Tách biệt Nhiệm vụ)
- **Mục tiêu**: Ngăn gian lận, xung đột lợi ích và sai sót nghiêm trọng bằng nguyên tắc **không một cá nhân nào nắm trọn quyền kiểm soát toàn bộ một quy trình rủi ro cao** (Maker-Checker / Four-Eyes Principle).
- **2 dạng chính**:
  - **Static SoD (SSoD)**: Không cho phép gán đồng thời 2 vai trò xung đột cho cùng 1 người (VD: không thể vừa là `Developer` vừa là `Production Deployer` trực tiếp).
  - **Dynamic SoD (DSoD)**: Một người có thể giữ cả 2 role ở mức lý thuyết, nhưng trong cùng một giao dịch/phiếu cụ thể, người đã `Tạo / Đề xuất` không được phép `Phê duyệt / Hoàn tất` chính giao dịch đó.

### 4.2. PAM & JIT — Privileged Access Management & Just-In-Time Access
- **Mục tiêu**: Kiểm soát tài khoản đặc quyền cao (`root`, `DB Superuser`, `Prod Admin`, `Service Account`) theo nguyên tắc **Zero Standing Privilege** (không giữ quyền cao thường trực).
- **Cơ chế**:
  - **Vaulting & Credential Rotation**: Lưu mật khẩu/key trong két sắt mã hóa, tự xoay vòng sau mỗi lần sử dụng.
  - **JIT / On-Demand Elevation**: Bình thường user chạy ở quyền thấp; khi cần xử lý sự cố (hoặc theo ticket Jira/ITSM), xin nâng quyền tạm trong cửa sổ thời gian cố định (VD: 1 giờ), hết giờ tự động thu hồi.
  - **Session Isolation & Recording**: Kết nối qua Bastion/Jump Host có ghi hình và log toàn bộ câu lệnh.

### 4.3. Multi-Tenant Isolation & Delegated Administration
- **Cơ chế bắt buộc cho B2B SaaS & Tập đoàn đa đơn vị**:
  - **Tenant Isolation**: Mọi truy vấn API/DB phải ép `tenant_id` lấy từ token/session đã xác thực (không bao giờ tin `tenant_id` do client truyền tùy tiện để chống IDOR).
  - **Delegated Admin**: Cho phép Admin của từng Tenant/Đơn vị tự quản lý user, tạo custom role và phân quyền **bên trong ranh giới tenant của họ**, mà không cần can thiệp từ IT/Support trung tâm.

### 4.4. Zero Trust Architecture (ZTA) — PDP / PEP
- **Chuẩn tham chiếu**: **NIST SP 800-207** (*Zero Trust Architecture*).
- **Cấu trúc tách lớp thực thi**:
  - **PEP (Policy Enforcement Point)**: Nằm trên đường đi dữ liệu (API Gateway, Proxy, App Middleware), chặn mọi request và chuyển thông tin sang bộ quyết định.
  - **PDP (Policy Decision Point)** gồm **Policy Engine (PE)** *(tính toán Allow/Deny dựa trên policy, danh tính, thiết bị, mối đe dọa)* và **Policy Administrator (PA)** *(mở hoặc cắt phiên làm việc tức thời khi độ tin cậy thay đổi)*.
- **Nguyên tắc OWASP bắt buộc đi kèm**: *Deny by Default*, *Fail Securely*, *Server-Side Enforcement*, *Least Privilege (PoLP)*, *Anti-IDOR*.

---

## 5. BẢNG SO SÁNH ÁP DỤNG TẠI CÁC HỆ THỐNG LỚN THỰC TẾ

| Hệ thống / Nền tảng | Mô hình cốt lõi | Điểm đặc trưng kiến trúc phân quyền | Bài học cho BA |
| :--- | :--- | :--- | :--- |
| **AWS IAM & Verified Permissions** | **Hybrid: RBAC + ABAC + PBAC** | Policy JSON gồm `Principal + Action + Resource + Condition` (ABAC); **AWS Cedar** dùng kiểm chứng toán học cho policy ứng dụng. | Tách rõ điều kiện ngữ cảnh (`Condition`) thay vì tạo quá nhiều Role. |
| **Google Cloud IAM** | **Hierarchical RBAC + IAM Conditions (ABAC)** | Thừa kế quyền theo cây tài nguyên `Organization → Folder → Project → Resource`; hỗ trợ điều kiện hết hạn tạm thời (JIT). | Thiết kế cây đơn vị kế thừa giúp giảm công gán quyền từng cấp. |
| **Google Drive / YouTube / GitHub** | **ReBAC (Zanzibar / OpenFGA)** | Mô hình hóa quyền thành đồ thị quan hệ (`Owner`, `Editor`, `Viewer` kế thừa từ Folder/Org) + token nhất quán `ZedToken`. | Phù hợp cho hệ thống tài liệu, workspace chia sẻ chéo phức tạp. |
| **Microsoft Entra ID** | **RBAC + Conditional Access (ABAC) + PIM (JIT)** | Đánh giá tín hiệu rủi ro, thiết bị, vị trí *trước khi cấp token*; hỗ trợ **PIM** nâng quyền JIT. | Kiểm soát quyền từ tầng Identity Provider trước khi vào App. |
| **Salesforce CRM** | **Layered: Profiles + Permission Sets (RBAC) + Role Hierarchy + Sharing Rules (ABAC/ReBAC)** | Phân tách *Object/Field-level* (Profile/Permission Set) với *Record-level* (Org-Wide Defaults, Role Hierarchy, Sharing Rules). | Không gộp quyền chức năng với quyền nhìn thấy bản ghi vào một chỗ. |
| **SAP S/4HANA** | **Authorization Objects + PFCG Roles + SoD** | Gắn chặt Role với Transaction Code, Organizational Units (Company Code, Plant) và bộ kiểm soát **SoD** nghiêm ngặt. | Với hệ thống tài chính/kho, phải gắn quyền theo đơn vị hạch toán & SoD. |
| **Keycloak (Open Source IAM)** | **OIDC/OAuth2 + RBAC + ABAC + UMA** | Hỗ trợ Token Claims, Fine-Grained Authorization Services và tích hợp chuẩn doanh nghiệp không khóa chặt vendor. | Phù hợp làm nền tảng IdP + Authorization tập trung nội bộ. |

---

## 6. KHUYẾN NGHỊ KIẾN TRÚC LAI (HYBRID) CHO BA/SA

Các hệ thống lớn hiện đại **hiếm khi chỉ dùng 1 mô hình đơn lẻ**. Kiến trúc thực chiến tối ưu thường kết hợp **3 tầng**:

1. **Tầng Cổng & Danh tính (IdP / API Gateway)**: Dùng **OIDC / OAuth 2.0 Scopes + Claims** và **Conditional Access (ZTA)** để xác thực danh tính, thiết bị và phạm vi API thô.
2. **Tầng Nghiệp vụ Chức năng (Coarse-Grained)**: Dùng **RBAC** để xác định *Vai trò công việc* được thao tác màn hình/hành động nào (`O/X`), kèm **SoD** ở các bước duyệt/hoàn tất.
3. **Tầng Dữ liệu & Ngữ cảnh (Fine-Grained)**: Dùng **ABAC / Data Scope** (ràng buộc theo `shop_code`, `branch_id`, `tenant_id`, `status`) hoặc **ReBAC** (nếu có chia sẻ đồ thị phức tạp) tại Backend/Database để triệt tiêu IDOR.
