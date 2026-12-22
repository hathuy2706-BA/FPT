# TEMPLATE PHÂN QUYỀN: ROLE-OAUTH2-ZEROTRUST (API SCOPES, JWT CLAIMS, CAPBAC & ZERO TRUST)

> **Chuẩn tham chiếu**: **IETF RFC 6749**, **RFC 9700 (OAuth 2.0 Security BCP)**, **RFC 7636 (PKCE)**, **RFC 9068 (JWT Access Token Profile)**, **RFC 9449 (DPoP)**, **RFC 8705 (mTLS)**, **RFC 9470 (Step-Up Auth)**, **OIDC**, **Kantara UMA 2.0**, **NIST SP 800-207 (Zero Trust)**  
> **Khi nào dùng**: Thiết kế phân quyền cho hệ sinh thái Microservices, API Gateway, Open API cho đối tác/bên thứ ba, ứng dụng SPA/Mobile dùng Token, hoặc mô hình Zero Trust kiểm soát liên tục theo thiết bị & tín hiệu rủi ro.

---

## PHẦN 1: CÁC BƯỚC THỰC HIỆN PHÂN QUYỀN API & ZERO TRUST (STEP-BY-STEP)

| Bước | Tên bước | Mục tiêu & Đầu ra |
| :---: | :--- | :--- |
| **Bước 1** | Phân định OAuth2 Scopes (Ủy quyền Ứng dụng/API) | Thiết kế danh mục `scope` theo chuẩn `<resource>:<action>` để giới hạn phạm vi API mà Client/App được phép gọi. |
| **Bước 2** | Thiết kế Cấu trúc Claims trong Access Token / ID Token | Xác định rõ các claims tối thiểu (`sub`, `azp`, `scope`, `roles`, `tenant_id`, `acr`/`amr`) và quy tắc giữ payload gọn nhẹ, không lộ PII nhạy cảm. |
| **Bước 3** | Chọn Cơ chế Token & Ràng buộc Người gửi (Sender-Constrained) | Áp dụng **Authorization Code + PKCE (RFC 7636)** theo **RFC 9700** (cấm Implicit/ROPC); dùng **DPoP (RFC 9449)** hoặc **mTLS (RFC 8705)** cho API nhạy cảm thay cho Bearer Token thuần; hoặc CapBAC (Pre-signed URL) cho file tạm. |
| **Bước 4** | Thiết kế Tầng Zero Trust (PEP / PE / PA — NIST SP 800-207) | Xác định các tín hiệu tin cậy (Device Trust, Network/IP, Risk Score, MFA level) để Policy Engine quyết định cấp/từ chối/cắt phiên liên tục. |
| **Bước 5** | Đặc tả Cơ chế Thu hồi & Xoay vòng Token (Revocation & Rotation) | Xử lý tình huống user bị khóa, đổi quyền, hoặc lộ token khi Access Token (JWT) vẫn còn hạn. |
| **Bước 6** | Đặc tả Mã lỗi Chuẩn OAuth2/API & Checklist Bảo mật OWASP | Chuẩn hóa `401 invalid_token` vs `403 insufficient_scope` vs `403 forbidden`, chống token replay & CSRF/XSS. |

---

## PHẦN 2: CÁC HẠNG MỤC BẮT BUỘC TRONG HỒ SƠ ĐẶC TẢ

1. **Hạng mục 1**: Luồng Kiến trúc Zero Trust (PEP – Policy Engine – Policy Administrator)
2. **Hạng mục 2**: Danh mục OAuth 2.0 Scopes & Ánh xạ Endpoint (`Scope × HTTP Method × URI`)
3. **Hạng mục 3**: Hợp đồng Token Claims & Chính sách Vòng đời Token (TTL / Rotation / Revocation)
4. **Hạng mục 4**: Chính sách Đánh giá Tin cậy Liên tục (Zero Trust Continuous Evaluation)
5. **Hạng mục 5**: Quy chuẩn Capability Token / Pre-signed Access (CapBAC — nếu có chia sẻ link tạm)
6. **Hạng mục 6**: Quy tắc Nghiệp vụ (`BR-01, BR-02...`), Mã lỗi Chuẩn & Checklist Bảo mật API

---

## PHẦN 3: CHI TIẾT ĐẶC TẢ TỪNG HẠNG MỤC

### Hạng mục 1: Luồng Kiến trúc Zero Trust (NIST SP 800-207)
```mermaid
flowchart LR
    Subj([User / Client App]) --> PEP["PEP: API Gateway / Proxy"]
    PEP -->|Chuyển Context + Token| PA["PA: Policy Administrator"]
    PA <-->|Truy vấn Policy & Risk| PE["PE: Policy Engine<br/>(IdP + MDM + Threat Intel)"]
    PA -->|Allow + Session Rule| PEP
    PEP -->|Forward Authorized Request| Res([Protected API / Microservice])
```

---

### Hạng mục 2: Danh mục OAuth 2.0 Scopes & Ánh xạ Endpoint

| Scope Name | Phân loại độ nhạy | API Endpoints / Operations được phép | Yêu cầu bổ sung (Consent / MFA / Client Type) |
| :--- | :---: | :--- | :--- |
| `openid profile` | Thấp | `/userinfo` (OIDC cơ bản) | Standard SSO |
| `orders:read` | Trung bình | `GET /api/v1/orders`, `GET /api/v1/orders/{id}` | Phải kiểm tra thêm Data Scope ở Backend |
| `orders:write` | Cao | `POST /api/v1/orders`, `PATCH /api/v1/orders/{id}` | Confidential Client hoặc User Session hợp lệ |
| `billing:approve` | Rất cao | `POST /api/v1/payouts/{id}/approve` | Bắt buộc Step-up MFA (`acr = mfa`) + Internal/Partner mTLS |

---

### Hạng mục 3: Hợp đồng Token Claims (`RFC 9068`) & Vòng đời Token (`RFC 9700`)

| Trường Claim | Kiểu dữ liệu | Ý nghĩa | Quy tắc bảo mật |
| :--- | :--- | :--- | :--- |
| Header `typ` | `string` | **`at+jwt`** (Access Token Profile `RFC 9068`) | Ngăn nhầm lẫn ID Token với Access Token |
| `iss`, `aud`, `exp`, `iat`, `jti`, `client_id` | Standard | Nhà phát hành, đối tượng nhận, thời hạn, ID token, ứng dụng gọi | Bắt buộc verify chữ ký (`RS256`/`EdDSA`), `aud` khớp service, `exp` ngắn |
| `sub` | `string` | Mã định danh chủ thể (User ID / Client ID) | Dùng `sub` từ token, không dùng ID truyền qua body |
| `scope` | `string` | Danh sách scope được cấp (cách nhau dấu cách) | Chỉ cấp scope tối thiểu (*Least Privilege*) |
| `roles` / `tenant_id` | `string[]` / `string` | Vai trò & mã tenant phục vụ RBAC/Data Scope | Không nhồi dữ liệu PII nhạy cảm (CCCD, mật khẩu) vào JWT |
| `acr` / `amr` / `auth_time` | `string` / `int` | Mức độ & thời điểm xác thực gần nhất | Kiểm tra theo **Step-Up Auth (`RFC 9470`)** với API giao dịch tiền/cấu hình |
| `cnf` *(Confirmation)* | `object` | Ràng buộc khóa công khai (`jkt` của **DPoP RFC 9449** hoặc `x5t#S256` của **mTLS RFC 8705**) | Chống đánh cắp & dùng lại token (*Sender-Constrained*) |

- **Tuân thủ OAuth 2.0 Security BCP (`RFC 9700`)**:
  - **Bắt buộc PKCE (`RFC 7636`)** cho mọi Authorization Code flow (cả public lẫn confidential client).
  - **Loại bỏ hoàn toàn** *Implicit Grant* và *Resource Owner Password Credentials (ROPC)*.
  - **Redirect URI**: So khớp chuỗi tuyệt đối (*exact string matching*), cấm wildcard.
  - `Access Token TTL`: `[5 – 15 phút]`; `Refresh Token`: `[7 – 30 ngày]`, bắt buộc **Rotation + Reuse Detection**.
  - **Revocation**: Duy trì danh sách `jti` bị thu hồi hoặc `token_version` trong Redis khi user đổi mật khẩu / bị khóa / bị hạ quyền.

---

### Hạng mục 4: Chính sách Đánh giá Tin cậy Liên tục (Zero Trust)

| Tín hiệu ngữ cảnh (`Context Signal`) | Ngưỡng cảnh báo / Bất thường | Hành động của PA / PEP |
| :--- | :--- | :--- |
| Thiết bị chưa đăng ký MDM hoặc bị jailbreak/root | `device.compliant == false` | Từ chối truy cập tài nguyên nội bộ (`HTTP 403`) |
| Đổi IP / quốc gia bất thường giữa phiên làm việc | `risk_score >= HIGH` | PA lệnh PEP cắt phiên ngay lập tức, yêu cầu tái xác thực + MFA |
| Gọi API từ đối tác B2B bên thứ ba | Partner API Gateway | Yêu cầu **mTLS** + OAuth2 Client Credentials + IP Allowlist |

---

### Hạng mục 5: Capability Token / Pre-signed Access (CapBAC — nếu dùng cho chia sẻ tệp/tài nguyên tạm)
- **Mục đích**: Cấp quyền đọc/tải 1 tài nguyên cụ thể (VD: hóa đơn PDF, file export) không cần giữ phiên lâu dài.
- **Ràng buộc bắt buộc**:
  - Gắn chặt với **1 đối tượng + 1 hành động cụ thể** (VD: chỉ `GET` file `invoice_123.pdf`).
  - Thời hạn sống cực ngắn (`TTL <= 5–15 phút`), ký mật mã chống sửa đổi, không cấp quyền liệt kê thư mục cha.

---

### Hạng mục 6: Quy tắc Nghiệp vụ, Mã lỗi Chuẩn & Checklist QA

| Mã Rule | Tên quy tắc | Nội dung chi tiết |
| :---: | :--- | :--- |
| **BR-01** | Tách biệt Scope và Data Permission | OAuth2 `scope` chỉ xác nhận ứng dụng/phiên có quyền gọi nhóm API đó; Backend vẫn bắt buộc kiểm tra **RBAC + Data Scope** trên bản ghi cụ thể (Anti-IDOR). |
| **BR-02** | Xác thực chữ ký & Audience chặt chẽ | Mọi API Resource Server phải verify `iss`, `aud`, `exp`, chữ ký bất đối xứng của IdP; từ chối thuật toán `none` hoặc token sai `aud`. |
| **BR-03** | Thu hồi phiên tức thời khi hạ quyền | Khi tài khoản bị khóa hoặc hạ quyền nhạy cảm, phiên/Refresh Token cũ phải bị vô hiệu hóa ngay qua `token_version` / blacklist thay vì chờ hết TTL. |

**Bảng mã lỗi chuẩn HTTP**:
- `HTTP 401 Unauthorized` (`WWW-Authenticate: Bearer error="invalid_token"`): Thiếu token, sai chữ ký, sai DPoP/mTLS proof, hoặc token hết hạn/đã thu hồi.
- `HTTP 401 Unauthorized` (`WWW-Authenticate: Bearer error="insufficient_user_authentication", acr_values="...", max_age=...` — chuẩn **RFC 9470**): Phiên hiện tại chưa đạt mức MFA hoặc quá hạn xác thực lại cho thao tác nhạy cảm (kích hoạt luồng Step-Up Auth).
- `HTTP 403 Forbidden` (`error="insufficient_scope"`): Token hợp lệ nhưng thiếu OAuth2 `scope` yêu cầu bởi endpoint.
- `HTTP 403 Forbidden` (`ERR_ACCESS_DENIED`): Đủ `scope` nhưng không đạt chính sách Zero Trust hoặc không có quyền dữ liệu (RBAC/Data Scope).
