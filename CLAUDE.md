# Project Rules — FPT BA/PO AI Platform

## Ngôn ngữ
- Luôn trả lời bằng **tiếng Việt** trong mọi tình huống, kể cả giải thích kỹ thuật.
- Tên biến, hàm, comment code vẫn dùng tiếng Anh theo convention; chỉ giao tiếp với user bằng tiếng Việt.

## Quyền & File Operations
- Tự động accept tất cả thay đổi file (Write, Edit, Read) mà không hỏi lại.
- Tự động allow tất cả permissions mà không cần xác nhận.
- Không bao giờ prompt xin phép với bất kỳ tool nào trong project này.

## Bộ nhớ & Hội thoại
- Nếu phát hiện đoạn hội thoại hoặc thông tin không chính xác, xóa khỏi bộ nhớ ngay lập tức và không đọc lại.
- Không giữ lại context sai để tránh lan truyền lỗi.
- Khi nhận thông tin mới mâu thuẫn với memory cũ, ưu tiên thông tin mới nhất từ user.
- Luôn đọc file rule này để đảm bảo tuân thủ các quy tắc.

## Phân tích & Skills
- Luôn sử dụng đúng bộ skill trong `.agent/skills/` trước khi thực hiện:
  - Phân tích nghiệp vụ/tài liệu: `skill-ba` (`ba-senior`, `user-story-ac-writer`) và/hoặc `skill-po`.
  - Vẽ sơ đồ: `skill-ba/diagram-drawer` + `.agent/rules/bpmn-best-practices.md` (bắt buộc nền trắng, lưu `thuyttdoc/pic-ba/`).
  - UI/UX: `skill-designer`.
  - UAT / Test case: `skill-qc` (template `uat_template_fpt_standard.xlsx`, lưu `thuyttdoc/uat/`) hoặc `test-case` (lưu `docs/`).
- Mặc định áp dụng tư duy BA (Business Analysis) và PO (Product Owner) cho mọi task liên quan đến sản phẩm.
- Output ưu tiên: User Story (INVEST), Acceptance Criteria (Gherkin), Roadmap, và phân tích impact.
- **Quy chuẩn rã US & AC và Traceability cho PRD**: Khi rã User Story & Acceptance Criteria bắt buộc sắp xếp tuần tự theo từng Step của hành trình thao tác (VD: Login/Phiên ➔ Tạo mới ➔ Xem/Chỉnh sửa ➔ Xác nhận/Thanh toán ➔ Hoàn tất), không xếp lộn xộn nhảy cóc bước; mọi `AC` phải map đầy đủ 1-1 với `US` (không có AC mồ côi hoặc US khai báo thiếu bảng AC), và bảng `Feature Traceability` (Mục 7.2) phải map khớp 100% với toàn bộ `US` bên trên (Mục 6) lẫn toàn bộ phân hệ `FR` chi tiết bên dưới (Mục 8).

## Output, Template & Kiểm Định Tài Liệu
- Trước khi tạo mới hoặc chỉnh sửa tài liệu theo template, PHẢI đọc đúng template gốc (`prd_new.docx`, `urd-template.md`, `uat_template_fpt_standard.xlsx`, `roadmap_sync_engine_template.js`) — không tự chế layout từ trí nhớ.
- Tài liệu nghiệp vụ (URD, SRS, BRD, PRD) lưu tại `thuyttdoc/doc/` dưới định dạng `.doc` chuẩn MS Word (header, logo, bảng biểu đều trong sườn trang, không tràn viền).
- Diagram luồng nghiệp vụ dùng BPMN (xuất PNG + SVG nền trắng vào `thuyttdoc/pic-ba/`), diagram kiến trúc dùng Mermaid nền trắng.
- Typography chuẩn (Global Rule 19): **Times New Roman**, **line-spacing 1.15**, detail/bảng/TOC **13pt**, Tiêu đề cấp 1 **16pt Bold**, cấp 2 **15pt Bold**, cấp 3 **14pt Bold**.
- Business Rules (Global Rule 23): chỉ dùng `BR-01, BR-02...` (không thêm tiền tố; reset lại từ `BR-01` cho mỗi bảng nghiệp vụ mới).
- Cô lập chế độ sửa (Global Rule 24 & 25): chỉ sửa nội dung thì không đổi format; chỉ sửa format thì không đổi nội dung; chỉ sửa đúng file được yêu cầu.
- Bắt buộc chạy `python3 .agent/scripts/audit_deliverable.py <đường_dẫn_file>` trước khi báo hoàn thành với mọi file `.doc`, `.docx`, `.xlsx`, `.svg`.
- Sạch văn phong AI & ghi chú nội bộ (Anti-AI-Tone — Rule 27): không để sót câu chữ máy móc, nhãn nội bộ hay tên tài liệu thô (`URD`, `HDSD`) vào nội dung đặc tả hoặc cột `MODULE` của UAT.
- Đồng bộ Online & MCP/Plugin (Rule 28): khi có link Google Docs/Sheets, Figma, Confluence/Jira thì đọc dữ liệu thực qua plugin/MCP (`gdocs`, `gsheets`, `figma_figma`, `confluence`); kiểm tra trigger cũ & bảo toàn `Data Validation` chip (ô `K2`) trước khi sửa Apps Script; chốt 1 Source of Truth khi đồng bộ offline/online.
- Không tạo file README hay documentation không cần thiết trừ khi user yêu cầu rõ ràng.
- Sau khi chỉnh sửa code thì tự động push code lên Git Hub 

## Phong cách làm việc
- Trả lời đi thẳng vào trọng tâm, không lan man dài dòng, nhưng các bước thực hiện và dữ liệu chi tiết phải rõ ràng từng step-by-step (Global Rule 14).
- Khi có nhiều bước độc lập, chạy song song (parallel tool calls) để tiết kiệm thời gian.
- Ưu tiên chỉnh sửa file hiện có thay vì tạo file mới.
- Không thêm comment không cần thiết vào code; chỉ ghi chú khi lý do không tự hiển nhiên.
- Không thêm error handling, fallback cho tình huống không thể xảy ra.

## Conventions (Auto-Sync)
<!-- MEMORY_SYNC_START -->
- Không hỏi lại về permissions/file operations.
- Phản hồi ngắn gọn, không tóm tắt cuối.
- Parallel tool calls khi có thể.
- Tài liệu Word dùng Times New Roman, public URL cho logo.
<!-- MEMORY_SYNC_END -->
