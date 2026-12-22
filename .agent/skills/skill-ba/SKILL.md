---
name: skill-ba
description: Bộ kỹ năng toàn diện dành cho Business Analyst (BA) chuyên nghiệp tại FPT Telecom. Hợp nhất các năng lực cốt lõi: Khám phá & Đặc tả yêu cầu (URD/SRS/BRD), Viết User Story & Acceptance Criteria chuẩn INVEST/Gherkin, Thiết kế sơ đồ luồng nghiệp vụ chuẩn nền trắng (Flowchart, BPMN, Sequence), và Xuất sơ đồ sang Figma board (figma-bpmn-exporter).
---

# BỘ KỸ NĂNG BUSINESS ANALYST (SKILL-BA)

> **Mã hiệu vai trò**: `BA-CORE-FTEL`  
> **Dự án**: Hệ sinh thái FPT Telecom (fpt.vn, CRM, Billing, Customer Portal)  
> **Font chuẩn tài liệu**: `Times New Roman` (Tiêu chuẩn hành chính FPT)  
> **Bộ nhận diện chuẩn**: 3 màu logo FPT (Xanh dương `#0054A6` · Cam `#F26522` · Xanh lá `#009E49`)

---

## 1. CẤU TRÚC PHÂN LOẠI NĂNG LỰC TRONG `skill-ba`

Toàn bộ các kỹ năng nghiệp vụ BA được gom tập trung và phân loại ngăn nắp tại thư mục này:

```
skill-ba/
├── SKILL.md                          # Tài liệu cổng điều phối toàn diện vai trò BA
├── product-discovery/                # (Mới) Ask Why Elicitation: Intent, 5 tầng BABOK, chống Solution Bias
│   ├── SKILL.md
│   ├── references/
│   └── templates/
├── ba-it/                            # (Mới - Bổ trợ kỹ thuật IT BA) Decision Table, State Matrix, API Mapping, CR Impact, 3-Lens Audit
│   ├── SKILL.md
│   ├── playbooks/
│   ├── templates/
│   └── scripts/
├── ba-senior/                        # Kỹ năng BA Senior: Khám phá bài toán, URD, SRS, giải pháp
│   ├── SKILL.md
│   ├── templates/                    # Mẫu URD, US template, PRD template
│   └── skillfow/
├── doc-writer/                       # Bộ skill viết & chuẩn hóa tài liệu BA (PRD, URD, BRD) theo template .md & bộ rule
│   ├── SKILL.md                      # Cổng điều phối chọn đúng loại tài liệu & chuẩn kiểm định
│   ├── prd-writer/SKILL.md           # Viết & xuất PRD (khớp vỏ prd_new.docx)
│   ├── urd-writer/SKILL.md           # Viết & xuất URD (HTML-Word A4 Portrait)
│   ├── brd-writer/SKILL.md           # Viết & xuất BRD (HTML-Word A4 Portrait)
│   └── templates/                    # Bộ template .md chuẩn (prd-template.md, urd-template.md, brd-template.md)
├── user-story-ac-writer/             # Viết User Story chuẩn INVEST & AC chuẩn Gherkin Given-When-Then
│   ├── SKILL.md
│   ├── templates/
│   └── _ checklists/
├── diagram-drawer/                   # Vẽ sơ đồ luồng Flowchart, BPMN, Sequence diagram chuẩn nền trắng
│   ├── SKILL.md
│   └── templates/
├── role-permission/                  # Thiết kế & đặc tả phân quyền hệ thống (RBAC, ABAC, ReBAC, PBAC, Data Scope, SoD)
│   ├── SKILL.md
│   ├── references/
│   └── templates/
├── api-spec/                         # Viết & chuẩn hóa đặc tả API chuẩn BA (Input/Output + Payload Request/Response/Error)
│   ├── SKILL.md
│   ├── references/
│   └── templates/
├── figma-bpmn-exporter/              # Xuất sơ đồ BPMN từ SVG sang vector native trên Figma board
│   ├── SKILL.md
│   ├── plugin/
│   └── scripts/
```

---


### ⚠️ QUY CHUẨN LƯU TRỮ HÌNH ẢNH SƠ ĐỒ BA
- **Thư mục lưu trữ duy nhất**:
  - Sơ đồ & ảnh nghiệp vụ BA (Flowchart, BPMN 2.0, Sequence Diagram, State Machine) khi render ra `.png`, `.svg` **BẮT BUỘC lưu vào `thuyttdoc/pic-ba/`** (nền trắng `bgcolor="white"`).
  - Toàn bộ tài liệu đặc tả nghiệp vụ (`BRD_*.doc`, `prd_*.doc`, `urd_*.doc`, Tech Spec) **BẮT BUỘC lưu vào `thuyttdoc/doc/`** (hoặc cập nhật trực tiếp file gốc theo yêu cầu, không tạo file bản sao dư thừa).
- Không lưu ảnh hoặc tài liệu rải rác ngoài thư mục gốc hay thư mục khác.

### 🛡️ CỔNG KIỂM SOÁT TRƯỚC & SAU KHI LÀM VIỆC (BẮT BUỘC)
1. **Trước khi chạm vào file**: Đọc `~/.gemini/GEMINI.md`, `CLAUDE.md`, xác định rõ chế độ yêu cầu & **luồng template**:
   - *Chế độ A — Chỉ sửa nội dung*: GIỮ NGUYÊN 100% layout/CSS/style gốc của tài liệu.
   - *Chế độ B — Chỉ sửa format/layout*: GIỮ NGUYÊN 100% nội dung câu chữ gốc.
   - *Chế độ C — Tạo mới theo template (Tách biệt 2 luồng, không lẫn lộn)*:
     - **Luồng doanh nghiệp hiện hữu (mặc định FPT / dùng template cũ)**: Khi người dùng cần giữ nhận diện/logo FPT hoặc không chỉ định dùng `doc-writer`, BẮT BUỘC đọc đúng skill `ba-senior` và bộ template gốc tại `ba-senior/templates/` (`prd_new.docx`, `urd-template.md`, `urd.docx`, `templateus.doc`, `us-template.md`).
     - **Luồng dự án khác / trung lập thương hiệu (`doc-writer`)**: CHỈ sử dụng `doc-writer/` (`templates/prd-template.md`, `templates/urd-template.md`, `templates/brd-template.md`) khi người dùng **chỉ định rõ** dùng `doc-writer` hoặc viết cho dự án khác; tuyệt đối không trộn lẫn logo/tên doanh nghiệp FPT vào tài liệu dự án khác và ngược lại.
2. **Sau khi xuất/sửa file**: Bắt buộc chạy `python3 .agent/scripts/audit_deliverable.py <đường_dẫn_file>` để kiểm tra font (`Times New Roman`), giãn dòng (`line-spacing 1.15`), cỡ chữ (`13pt` detail, `16/15/14pt Bold` tiêu đề), độ rộng bảng, mã `BR-01`, TOC và loại bỏ mọi lỗi trước khi báo cáo kết quả.

## 2. BẢN ĐỒ KỸ NĂNG & QUY TRÌNH BA STEP-BY-STEP

```
[0. Discovery & Ask Why] ──► [1. Phân Tích Hệ Thống & Audit] ──► [2. Viết URD/SRS] ──► [3. Vẽ Sơ Đồ BPMN/Flow] ──► [4. Viết User Story & AC] ──► [5. Xuất Sơ Đồ Figma]
   (product-discovery)                (ba-it: bổ trợ)               (ba-senior)            (diagram-drawer)           (user-story-ac-writer)        (figma-bpmn-exporter)
```

### Bước 0: Khai Thác Yêu Cầu Đầu Vào (`product-discovery` — `ask-why-ba`)
- **Tài liệu hướng dẫn**: [`product-discovery/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/product-discovery/SKILL.md)
- **Khi nào dùng**: Yêu cầu từ stakeholder còn mơ hồ, có dấu hiệu *Solution Bias*, hoặc cần rà soát đủ 5 tầng BABOK + bảng Known/Unknown trước khi viết URD/PRD.
- **Nguyên tắc**: Chỉ làm khâu Discovery/Elicitation (3–5 câu hỏi/lượt), không tự sinh BRD/URD hay ghi đè template FPT.

### Bước 1 (Bổ trợ kỹ thuật IT BA): Phân Tích Chuyên Sâu, Impact & Spec Audit (`ba-it`)
- **Tài liệu hướng dẫn**: [`ba-it/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/ba-it/SKILL.md)
- **Khi nào dùng**: Cần lập **Decision Table**, **State Transition Matrix**, **Data Dictionary**, **Cross-System API Field Mapping**, **Đặc tả chi tiết API Song Song (`Request | Response` động theo depth JSON & xuất Google Sheets qua `08_api_spec_sbs.md`)**, phát hiện `[CODE-DRIFT]`, đánh giá tác động **Change Request 6 chiều**, kiểm định spec qua **3-Lens Adversarial Audit**, đặc tả **AI/LLM feature**, hoặc chạy `scripts/check_traceability.py --strict` / `scripts/financial_case_calc.py` / `scripts/gsheets_sbs_api_builder.py`.
- **Nguyên tắc cô lập**: Không thay thế template `.doc`/`.docx` của `ba-senior`, `diagram-drawer`, `user-story-ac-writer`, `skill-po`, `skill-qc`.

### Bước 2: Khám Phá Bài Toán & Đặc Tả Nghiệp Vụ Chuẩn FPT (`ba-senior`)
- **Tài liệu hướng dẫn**: [`ba-senior/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/ba-senior/SKILL.md)
- **Nội dung thực thi**:
  - Khám phá vấn đề kinh doanh thực sự (Root Cause), không chỉ nghe theo yêu cầu bề nổi.
  - Viết tài liệu URD (User Requirements Document) chuẩn hành chính FPT:
    - Bìa chuẩn logo FPT Telecom dạng base64 `docs/images/logoftel.png`.
    - Đánh số quy tắc nghiệp vụ: Bắt đầu mỗi phân hệ/tính năng mới là reset từ `BR-01`, `BR-02` (Tuân thủ User Rule 23).
    - Toàn bộ nội dung sử dụng font `Times New Roman` (Tiêu đề 1 size 16 Bold, Tiêu đề 2 size 15 Bold, Tiêu đề 3 size 14 Bold, Nội dung size 13 Regular) theo User Rule 19.
    - Cố định bảng và mục lục trong sườn tài liệu, không tràn viền (User Rule 21).

### Bước 3: Thiết Kế Sơ Đồ Nghiệp Vụ (`diagram-drawer`)
- **Tài liệu hướng dẫn**: [`diagram-drawer/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/diagram-drawer/SKILL.md)
- **Quy chuẩn bắt buộc (User Rule 16)**:
  - Tất cả các sơ đồ (Flowchart, BPMN 2.0, Sequence Diagram, State Machine) **bắt buộc phải sử dụng nền trắng (White background)**.
  - Phân định rõ các Swimlane (Khách hàng, Frontend fpt.vn, Backend API, CRM, Billing, Cổng thanh toán).

### Bước 4: Viết User Story & Acceptance Criteria (`user-story-ac-writer`)
- **Tài liệu hướng dẫn**: [`user-story-ac-writer/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/user-story-ac-writer/SKILL.md)
- **Quy chuẩn bắt buộc**:
  - Đảm bảo 6 tiêu chí **INVEST**: Independent (Độc lập), Negotiable (Có thể thương lượng), Valuable (Có giá trị), Estimable (Ước lượng được), Small (Vừa vặn trong sprint), Testable (Kiểm thử được).
  - Format Acceptance Criteria theo cú pháp Gherkin: `Given - When - Then` rõ ràng, có đầy đủ Happy Path, Edge Cases và Error Handling.

### Bước 5: Xuất Sơ Đồ Lên Figma Board (`figma-bpmn-exporter`)
- **Tài liệu hướng dẫn**: [`figma-bpmn-exporter/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/figma-bpmn-exporter/SKILL.md)
- **Nội dung thực thi**:
  - Chạy script: `python3 .agent/skills/skill-ba/figma-bpmn-exporter/scripts/build_plugin.py`
  - Load plugin vào Figma Desktop để chuyển đổi file SVG thành vector native editable trực tiếp trên Figma board của dự án.

### Bổ Trợ Chuyên Đề: Thiết Kế & Đặc Tả Phân Quyền Hệ Thống (`role-permission`)
- **Tài liệu hướng dẫn**: [`role-permission/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/role-permission/SKILL.md)
- **Khi nào dùng**: Cần chọn mô hình phân quyền (RBAC, ABAC, ReBAC, PBAC, SoD, PAM/JIT, OAuth2 Scopes), thiết kế ma trận `Role × Permission`, tách `Data Scope` theo Shop/Đơn vị/Tenant, đặc tả hành vi UI/API & SoD, hoặc chuẩn hóa đặc tả phân quyền trước khi đưa vào URD/PRD/User Story.
- **Tham chiếu chuẩn**: [`references/access-control-models.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/role-permission/references/access-control-models.md) & [`references/hybrid-rbac-case-study.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/role-permission/references/hybrid-rbac-case-study.md).

### Bổ Trợ Chuyên Đề: Đặc Tả API & Payload Chuẩn BA (`api-spec`)
- **Tài liệu hướng dẫn**: [`api-spec/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/api-spec/SKILL.md)
- **Khi nào dùng**: Viết mục Mô tả API trong tài liệu đặc tả nghiệp vụ/kỹ thuật, nâng cấp bảng API Input/Output dạng phẳng lên chuẩn Contract-First (đủ `Method`, `Endpoint`, `Location`, `Auth/Data Scope`, `Validation`, `Error Mapping RFC 9457`), và **bắt buộc đính kèm JSON Payload mẫu (Request, Success Response, Error Responses)** ngay sau phần mô tả từng API.
- **Tham chiếu & Template chuẩn**: [`references/enterprise-api-standards.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/api-spec/references/enterprise-api-standards.md), [`references/payload-and-error-patterns.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/api-spec/references/payload-and-error-patterns.md), [`templates/api-spec-standard.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/api-spec/templates/api-spec-standard.md) & [`templates/api-spec-table-upgraded.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/api-spec/templates/api-spec-table-upgraded.md). *(Khi cần bảng đặc tả Request | Response song song nhiều cấp lồng nhau, phối hợp [`ba-it/playbooks/08_api_spec_sbs.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/ba-it/playbooks/08_api_spec_sbs.md)).*

### Bổ Trợ Chuyên Đề: Bộ Skill Viết Tài Liệu BA Cho Dự Án Khác / Trung Lập (`doc-writer`)
> **Quy tắc kích hoạt tách biệt**: CHỈ sử dụng `doc-writer` khi người dùng **chỉ định rõ** skill này hoặc yêu cầu viết tài liệu cho **dự án khác / trung lập thương hiệu**. Khi cần làm theo template cũ có logo & thông tin doanh nghiệp FPT hiện hữu, luôn dùng trực tiếp **`ba-senior`** và `ba-senior/templates/` để tránh lẫn lộn.
- **Cổng điều phối chung (`doc-writer`)**: [`doc-writer/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/doc-writer/SKILL.md)
- **PRD (`prd-writer`)**: [`doc-writer/prd-writer/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/doc-writer/prd-writer/SKILL.md) + [`doc-writer/templates/prd-template.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/doc-writer/templates/prd-template.md) *(giữ chuẩn vỏ OpenXML `prd_new.docx`, A4 Landscape, quy ước `AC-{US}.{Scenario}.{Case}`, kiểm định `audit_deliverable.py`)*.
- **URD (`urd-writer`)**: [`doc-writer/urd-writer/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/doc-writer/urd-writer/SKILL.md) + [`doc-writer/templates/urd-template.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/doc-writer/templates/urd-template.md) *(giữ chuẩn HTML-Word A4 Portrait, mục `A → F`, `usecase-table`, BPMN nền trắng, kiểm định `audit_deliverable.py`)*.
- **BRD (`brd-writer`)**: [`doc-writer/brd-writer/SKILL.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/doc-writer/brd-writer/SKILL.md) + [`doc-writer/templates/brd-template.md`](file:///Users/hathuy/Documents/FPT-1/.agent/skills/skill-ba/doc-writer/templates/brd-template.md) *(giữ chuẩn HTML-Word A4 Portrait, mục `A → E`, bảng `% width`, `BR-01, BR-02...` reset theo luồng, kiểm định `audit_deliverable.py`)*.

---

## 3. BẢNG TRA CỨU TÀI LIỆU & TEMPLATES DÙNG CHUNG CỦA BA
- **Template URD mẫu**: `.agent/skills/skill-ba/ba-senior/templates/urd-template.md`
- **Template User Story**: `.agent/skills/skill-ba/ba-senior/templates/templateus.doc` (và `us-template.md`)
- **Template PRD chuẩn**: `.agent/skills/skill-ba/ba-senior/templates/prd_new.docx`
- **Template Phân quyền (Role & Permission)**: `.agent/skills/skill-ba/role-permission/templates/` (`Role-RBAC.md`, `Role-ABAC.md`, `Role-PBAC.md`, `Role-ReBAC.md`, `Role-Hybrid.md`, `Role-SoD-PAM-JIT.md`, `Role-OAuth2-ZeroTrust.md`, `Role-MAC-DAC-ACL.md`, `Role-TBAC-OrBAC.md`)
- **Template Đặc tả API & Payload (API Spec)**: `.agent/skills/skill-ba/api-spec/templates/` (`api-spec-standard.md`, `api-spec-table-upgraded.md`)
- **Bộ Skill & Template Viết Tài Liệu BA (`doc-writer`)**: `.agent/skills/skill-ba/doc-writer/` (`SKILL.md`, `prd-writer/SKILL.md`, `urd-writer/SKILL.md`, `brd-writer/SKILL.md`, `templates/prd-template.md`, `templates/urd-template.md`, `templates/brd-template.md`)
