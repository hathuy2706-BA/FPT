# PRD TEMPLATE — PRODUCT REQUIREMENTS DOCUMENT

> **Quy chuẩn trình bày**:
> - Template Markdown tương ứng cấu trúc OpenXML của `ba-senior/templates/prd_new.docx` (A4 Landscape).
> - Khi xuất file `.docx`/`.doc` bàn giao vào `thuyttdoc/doc/`, sử dụng vỏ `prd_new.docx`, giữ font **`Times New Roman`**, **`line-spacing 1.15`**, detail **`13pt`**, H1 **`16pt Bold`**, H2 **`15pt Bold`**, H3 **`14pt Bold`**, bảng vừa sườn trang, và **xóa toàn bộ ghi chú hướng dẫn / `PART D` mẫu**.
> - Chạy kiểm định: `python3 .agent/scripts/audit_deliverable.py <đường_dẫn_file>`.

---

# [TÊN DỰ ÁN / SẢN PHẨM]
## PRD – Product Requirements Document

| Hạng mục | Giá trị |
| :--- | :--- |
| **Mã hiệu** | `[MÃ-PRD-01]` |
| **Phiên bản** | `V1.0` |

---

## REVISION HISTORY
*[A]: Add – Thêm mới | [U]: Update – Cập nhật, thay đổi | [D]: Delete – Xóa*

| Date | Version | Author | Reviewer | Approver | Change Description |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `dd/mm/yyyy` | `V1.0` | `[Tên BA]` | `[Tên Reviewer]` | `[Tên Approver]` | `[A] Khởi tạo tài liệu PRD lần đầu` |

---

## MỤC LỤC
*(Cập nhật số trang thực tế sau khi xuất bản Word)*

1. PART A — BUSINESS CONTEXT & RATIONALE
   - 1. Executive Summary – Tổng quan sản phẩm
   - 2. Goals & Success Metrics – Mục tiêu sản phẩm/dự án
2. PART B — USERS, SCOPE & REQUIREMENTS
   - 3. Personas
   - 4. Scopes
   - 5. Business Process
   - 6. User Stories & Acceptance Criteria
   - 7. Feature Catalogue – Danh sách chức năng
   - 8. Feature Detail – Đặc tả chức năng chi tiết
   - 9. Non-Functional Requirements
   - 10. Artifact Reference
3. PART C — GOVERNANCE
   - 11. Definition of Done – Tiêu chí nghiệm thu
   - 12. Phê duyệt tài liệu (PO Approval)

---

# PART A — BUSINESS CONTEXT & RATIONALE

## 1. EXECUTIVE SUMMARY – TỔNG QUAN SẢN PHẨM
*(Tóm tắt toàn bộ sản phẩm/dự án trong 1 trang để PO/Sponsor nắm được What – Why – For whom – Impact).*

| Hạng mục | Nội dung |
| :--- | :--- |
| **Product/Project Name** | `[Tên dự án/sản phẩm]` |
| **PO/Sponsor** | `[Tên PO/Sponsor]` |
| **Description** | `[Mô tả dự án/sản phẩm là gì trong 1–2 câu]` |
| **Business Need** | `[Mục tiêu cốt lõi, vấn đề/cơ hội kinh doanh, lý do cần xây dựng]` |
| **Expected Outcomes** | `[2–3 kết quả kỳ vọng đo lường được]` |
| **Target Users/Customers** | `[Đối tượng sử dụng chính]` |
| **In-scope / High-level Scope** | `[Tóm tắt phạm vi triển khai]` |
| **Out of Scope** | `[Tóm tắt phần loại trừ và lý do]` |
| **Impact if Not Done** | `[Rủi ro hoặc cơ hội mất đi nếu không thực hiện]` |

---

## 2. GOALS & SUCCESS METRICS – MỤC TIÊU SẢN PHẨM/DỰ ÁN

### 2.1 Mục tiêu cụ thể (đo được)
| ID | Goal Type | Goals | Success Metrics/KPI | Baseline | Timeframe |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `G-01` | `Business Goal` | `[Mục tiêu kinh doanh]` | `[Chỉ số đo lường cụ thể]` | `[Hiện trạng]` | `[Mốc thời gian]` |
| `G-02` | `Product Goal` | `[Mục tiêu sản phẩm]` | `[Chỉ số kỹ thuật/vận hành]` | `[Hiện trạng]` | `[Mốc thời gian]` |

### 2.2 Thuật ngữ, từ ngữ viết tắt
| ID | Thuật ngữ | Mô tả |
| :---: | :--- | :--- |
| `1` | `[Thuật ngữ 1]` | `[Giải thích ý nghĩa trong ngữ cảnh sản phẩm]` |

---

# PART B — USERS, SCOPE & REQUIREMENTS

## 3. PERSONAS
| Persona | Description | Business Goals | Pain Points | Key Activities | Frequency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `[Nhóm người dùng 1]` | `[Mô tả vai trò]` | `[Mục tiêu cần đạt]` | `[Khó khăn hiện tại]` | `[Hành động chính trên hệ thống]` | `[Tần suất]` |

---

## 4. SCOPES
| Phạm vi | Nội dung chi tiết |
| :--- | :--- |
| **In-scope / High-level Scope** | `[Liệt kê các hạng mục, nền tảng, đối tượng thuộc phạm vi]` |
| **Out of Scope** | `[Liệt kê hạng mục KHÔNG thuộc phạm vi kèm lý do]` |
| **Tích hợp với các hệ thống khác** | `[Liệt kê các hệ thống/dịch vụ tích hợp liên quan và rủi ro phụ thuộc]` |
| **Đơn vị chủ trì / phối hợp** | `[Đơn vị/nhóm chủ trì và các bên phối hợp]` |

---

## 5. BUSINESS PROCESS

### 5.1 Workflow
`[Chèn sơ đồ luồng nghiệp vụ tổng quan nền trắng lưu tại thuyttdoc/pic-ba/]`

### 5.2 Mô tả các bước
| ID | Step Name | Actor | Hành động/Mô tả thao tác | Kết quả |
| :---: | :--- | :--- | :--- | :--- |
| `S-01` | `[Tên bước 1]` | `[Tác nhân]` | `[Mô tả thao tác nghiệp vụ]` | `[Trạng thái/kết quả đầu ra]` |

---

## 6. USER STORIES & ACCEPTANCE CRITERIA

### 6.0 Quy ước ID — AC ID Convention (Bắt buộc tuân thủ)
| Thành phần | Ý nghĩa |
| :--- | :--- |
| `AC-{US}.{Scenario}.{Case}` | `{US}`: số thứ tự User Story (`01`, `02`...); `{Scenario}`: nhóm điều kiện; `{Case}`: số thứ tự case (`01`, `02`...). |
| **Ví dụ**: `AC-01.1.01` | `US01`, Scenario `1`, Case `01`. |
| **Nhãn màu (`✅ ❌ ⚠️`)** | `✅` Happy Path (nền xanh) — `❌` Negative/Lỗi (nền đỏ) — `⚠️` Edge Case (nền vàng). |

### 6.1 Primary User Stories
| ID | Priority (MoSCoW) | As a... | I want to... | So that... | AC liên quan |
| :---: | :---: | :--- | :--- | :--- | :--- |
| `US01` | `Must` | `[Vai trò]` | `[Hành động mong muốn]` | `[Giá trị đạt được]` | `AC-01.1.01, AC-01.1.02` |

### 6.2 Acceptance Criteria

| `AC-01.1.01` | `✅ [Tên kịch bản Happy Path]` |
| :--- | :--- |
| **Given** | `[Bối cảnh / tiền điều kiện]` |
| **When** | `[Hành động kích hoạt]` |
| **Then** | `[Kết quả kỳ vọng đo lường được]` |

| `AC-01.1.02` | `❌ [Tên kịch bản Negative / Lỗi]` |
| :--- | :--- |
| **Given** | `[Bối cảnh lỗi]` |
| **When** | `[Hành động gây lỗi]` |
| **Then** | `[Hành vi chặn và thông báo lỗi cụ thể]` |

---

## 7. FEATURE CATALOGUE – DANH SÁCH CHỨC NĂNG

### 7.1 Sơ đồ tổng quan
`[Sơ đồ phân rã chức năng / Use Case Diagram nếu có]`

### 7.2 Feature & Requirement Traceability
| Trạng thái | FR | US liên quan | Feature | Mô tả | Ghi chú |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `🆕 MỚI` | `FR01` | `US01` | `[Tên tính năng 1]` | `[Mô tả phạm vi chức năng]` | |
| `🔄 UPDATE` | `FR02` | `US02` | `[Tên tính năng 2]` | `[Mô tả thay đổi so với hiện tại]` | |
| `✅ GIỮ` | `FR03` | `—` | `[Tính năng giữ nguyên]` | `[Không thay đổi]` | |

### 7.3 Ma trận phân quyền
| Feature | `[Role 1]` | `[Role 2]` | `[Role 3]` | `[Admin]` |
| :--- | :---: | :---: | :---: | :---: |
| `[Tên tính năng 1]` | `–` | `x` | `x` | `x` |

---

## 8. FEATURE DETAIL – ĐẶC TẢ CHỨC NĂNG CHI TIẾT

### 8.1 `FR01` — `[Tên chức năng 1]`

| Hạng mục | Nội dung |
| :--- | :--- |
| **Description** | `[Mô tả tổng quan chức năng]` |
| **Actor** | `[Tác nhân thao tác]` |
| **Trigger** | `[Sự kiện kích hoạt]` |
| **Pre-Conditions** | `[Điều kiện tiên quyết]` |
| **Post-Conditions** | `[Trạng thái sau khi hoàn tất]` |

#### 8.1.1 Business Rules
*(Reset mã quy tắc từ `BR-01` cho mỗi chức năng mới)*

| BR ID | Mô tả |
| :---: | :--- |
| `BR-01` | `[Quy tắc nghiệp vụ 1 — điều kiện, giới hạn, làm tròn, quyền hạn]` |
| `BR-02` | `[Quy tắc nghiệp vụ 2]` |

#### 8.1.2 Business Workflow / Activity Flow
`[Chèn sơ đồ luồng hoạt động của FR01]`

#### 8.1.3 Các bước thực hiện
| ID | Activity (Mô tả hoạt động) | Đầu ra (Output) | Actor |
| :---: | :--- | :--- | :--- |
| `1` | `[Mô tả bước 1]` | `[Kết quả bước 1]` | `[Tác nhân]` |

#### 8.1.4 UI / Field Spec
`[Chèn wireframe / link thiết kế giao diện]`

| Tên field | Bắt buộc | Kiểu | Mô tả chi tiết |
| :--- | :---: | :--- | :--- |
| `[Tên trường 1]` | `Có / Không` | `[String / Integer / Select...]` | `[Ràng buộc nhập liệu, validation, thông báo lỗi]` |

---

## 9. NON-FUNCTIONAL REQUIREMENTS
| NFR ID | Danh mục | Yêu cầu | Cách đo |
| :---: | :--- | :--- | :--- |
| `NFR-01` | `Performance` | `[Ngưỡng P95/P99 latency hoặc throughput]` | `[Load test / APM]` |
| `NFR-02` | `Uptime` | `[SLA sẵn sàng, VD: ≥ 99.9%]` | `[Monitoring alert]` |
| `NFR-03` | `Data Integrity` | `[Tỷ lệ sai lệch, đối soát, atomic transaction]` | `[Audit log]` |
| `NFR-04` | `Security` | `[Xác thực, phân quyền server-side, chống IDOR, mã hóa]` | `[Security test]` |
| `NFR-05` | `UX` | `[Responsive Desktop/Mobile, WCAG AA]` | `[Responsive test]` |
| `NFR-06` | `Idempotency` | `[Chống trùng lặp thao tác ghi nhạy cảm]` | `[Integration test]` |

---

## 10. ARTIFACT REFERENCE
| Loại Artifact | Mô tả | Link/Vị trí lưu trữ |
| :--- | :--- | :--- |
| `Wireframe/UI mockup` | `[Mô tả màn hình]` | `[Link thiết kế]` |
| `API Specification` | `[Đặc tả endpoint & payload]` | `[Link API Spec]` |
| `Diagram nguồn` | `[Sơ đồ BPMN/Sequence]` | `thuyttdoc/pic-ba/` |

---

# PART C — GOVERNANCE

## 11. DEFINITION OF DONE – TIÊU CHÍ NGHIỆM THU
| # | Tiêu chí | Owner | Kết quả |
| :---: | :--- | :--- | :---: |
| `1` | `[SIT: Pass các ca kiểm thử tích hợp, 0 bug Blocker/Critical]` | `Dev + QC` | `☐` |
| `2` | `[Security: Đạt kiểm tra bảo mật / phân quyền trước phát hành]` | `Dev + Security` | `☐` |
| `3` | `[UAT: Tất cả User Stories (Must+Should) pass AC trên Staging và được PO ký duyệt]` | `BA + PO` | `☐` |

## 12. PHÊ DUYỆT TÀI LIỆU (PO APPROVAL)
| Vai trò | Họ tên | Chức danh | Ngày duyệt | Trạng thái / Chữ ký |
| :--- | :--- | :--- | :---: | :---: |
| **Người lập (BA)** | `[Họ tên]` | `Business Analyst` | `dd/mm/yyyy` | `[Signed]` |
| **Người phê duyệt (PO)** | `[Họ tên]` | `Product Owner` | `dd/mm/yyyy` | `[Approved]` |
