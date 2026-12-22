# URD TEMPLATE — TÀI LIỆU YÊU CẦU NGƯỜI DÙNG (USER REQUIREMENTS DOCUMENT)

> **Hướng dẫn sử dụng template này:**
> - File output là `.doc` (HTML-based, mở được bằng MS Word), lưu tại `thuyttdoc/doc/`.
> - Thay toàn bộ `[PLACEHOLDER]` bằng nội dung thực tế.
> - Logo & sơ đồ: nhúng dạng `base64 Data URI` (`data:image/png;base64,...`) để tránh broken link.
> - Mỗi đầu mục lớn (`A, B, C, D, E, F`) và mỗi `<h2>` (luồng trong mục `C`) tự động xuống trang mới qua CSS `page-break-before: always`.
> - Sơ đồ BPMN: nền trắng (`thuyttdoc/pic-ba/`), nhúng `<img>` ngay dưới heading, không đặt bullet/text trước ảnh.
> - Business Rules: viết dạng bảng 3 cột (`Mã | Tên quy tắc | Nội dung & Logic hệ thống`), dùng mã `BR-01, BR-02...` (reset cho mỗi luồng mới).
> - Kiểm định trước khi bàn giao: `python3 .agent/scripts/audit_deliverable.py <đường_dẫn_file>`.

---

## PHẦN 1 — HTML SHELL CHUẨN (Copy toàn bộ vào file `.doc`)

```html
<html xmlns:o='urn:schemas-microsoft-com:office:office' xmlns:w='urn:schemas-microsoft-com:office:word' xmlns='http://www.w3.org/TR/REC-html40'>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>URD - [TÊN HỆ THỐNG]</title>
<style>
    /* ===== TYPOGRAPHY (Times New Roman; line-spacing 1.15; detail 13pt; H1 16pt, H2 15pt, H3 14pt Bold) ===== */
    body { font-family: 'Times New Roman', Times, serif; line-height: 1.15; color: #000000; font-size: 13pt; }

    /* ===== ĐÁNH SỐ TRANG (MS WORD) ===== */
    @page Section1 {
        size: 21.0cm 29.7cm;
        margin: 2.0cm 2.0cm 2.0cm 2.0cm;
        mso-header-margin: 1.0cm;
        mso-footer-margin: 1.0cm;
        mso-paper-source: 0;
        mso-footer: f1;
    }
    div.Section1 { page: Section1; }
    p.MsoFooter, p.MsoHeader { margin: 0; font-family: 'Times New Roman', Times, serif; font-size: 10pt; color: #666666; }

    /* ===== HEADINGS ===== */
    h1 { font-family: 'Times New Roman', Times, serif; color: #1f4e78; font-size: 16pt; font-weight: bold; text-transform: uppercase; margin-top: 30px; margin-bottom: 15px; border-bottom: 2px solid #1f4e78; padding-bottom: 5px; page-break-before: always; mso-page-break-before: always; }
    h2 { font-family: 'Times New Roman', Times, serif; color: #2e75b6; font-size: 15pt; font-weight: bold; margin-top: 24px; margin-bottom: 12px; border-bottom: 1px solid #2e75b6; padding-bottom: 3px; page-break-before: always; mso-page-break-before: always; }
    h3 { font-family: 'Times New Roman', Times, serif; color: #5b9bd5; font-size: 14pt; font-weight: bold; margin-top: 18px; margin-bottom: 8px; }
    h4 { font-family: 'Times New Roman', Times, serif; color: #000000; font-size: 13pt; font-weight: bold; margin-top: 14px; margin-bottom: 6px; }

    /* ===== BẢNG — ép co giãn đều và không tràn viền trong Word ===== */
    table { max-width: 100%; box-sizing: border-box; }
    th, td { box-sizing: border-box; word-wrap: break-word; overflow-wrap: anywhere; word-break: break-word; }
    table.data-table { border-collapse: collapse; width: 100%; margin-top: 10px; margin-bottom: 15px; table-layout: fixed; mso-table-layout-alt: fixed; word-wrap: break-word; }
    table.data-table th, table.data-table td { border: 1px solid #000000; padding: 6px 8px; text-align: left; vertical-align: top; font-family: 'Times New Roman', Times, serif; font-size: 13pt; overflow-wrap: anywhere; word-break: break-word; }
    table.data-table th { background-color: #d9e1f2; font-weight: bold; color: #1f4e78; font-size: 13pt; }

    /* ===== BẢNG USE CASE ===== */
    table.usecase-table { border-collapse: collapse; width: 100%; margin-top: 8px; margin-bottom: 12px; table-layout: fixed; mso-table-layout-alt: fixed; }
    table.usecase-table td { border: 1px solid #000000; padding: 8px; vertical-align: top; font-family: 'Times New Roman', Times, serif; font-size: 13pt; overflow-wrap: anywhere; word-break: break-word; }
    table.usecase-table td.label { background-color: #f2f2f2; font-weight: bold; width: 170px; }

    /* ===== MỤC LỤC — WORD CLASSIC STYLE ===== */
    .toc-title { page-break-before: always; mso-page-break-before: always; font-family: 'Times New Roman', Times, serif; font-size: 16pt; font-weight: bold; text-align: center; color: #000000; text-transform: uppercase; margin-bottom: 18px; letter-spacing: 0; padding-bottom: 0; border-bottom: none; }
    .toc-list { width: 100%; margin-bottom: 2px; }
    p.toc-entry { font-family: 'Times New Roman', Times, serif; color: #000000; font-size: 13pt; line-height: 1.25; margin-top: 0; margin-bottom: 6px; text-align: left; white-space: normal; overflow-wrap: normal; word-break: normal; mso-tab-count: 1; }
    p.toc-l1 { font-weight: bold; margin-left: 0; text-indent: 0; tab-stops: right dotted 16.8cm; }
    p.toc-l2 { font-weight: normal; margin-left: 0.75cm; text-indent: 0; tab-stops: right dotted 16.8cm; }
    p.toc-l3 { font-weight: normal; margin-left: 1.5cm; text-indent: 0; tab-stops: right dotted 16.8cm; }
    .toc-tab { mso-tab-count: 1 dotted; }

    /* ===== TIỆN ÍCH ===== */
    ul, ol { margin-top: 5px; margin-bottom: 10px; padding-left: 20px; }
    li { margin-bottom: 4px; overflow-wrap: anywhere; word-break: break-word; font-family: 'Times New Roman', Times, serif; font-size: 13pt; }
    p { margin-top: 0; margin-bottom: 8px; text-align: justify; overflow-wrap: anywhere; word-break: break-word; font-family: 'Times New Roman', Times, serif; font-size: 13pt; }
    .error-inline { color: #c00000; font-family: 'Times New Roman', Times, serif; font-size: 13pt; font-style: italic; font-weight: bold; }
    .success-inline { color: #385723; font-family: 'Times New Roman', Times, serif; font-size: 13pt; font-weight: bold; }
    .diagram-img { width: 16.0cm; height: auto; display: block; margin: 10px auto; border: none; padding: 0; background: #fff; mso-style-priority: 100; }
    .note-box { background-color: #fcf8e3; border: 1px solid #faebcc; color: #8a6d3b; padding: 12px; margin-bottom: 15px; font-family: 'Times New Roman', Times, serif; font-size: 13pt; }
    .flow-band { background-color: #1f4e78; color: #ffffff; font-family: 'Times New Roman', Times, serif; font-weight: bold; padding: 3px 8px; font-size: 13pt; border-radius: 3px; }
</style>
</head>
<body>

<div class="Section1">

<!-- ============================================================ -->
<!-- TRANG BÌA                                                     -->
<!-- ============================================================ -->
<table style="width:100%; border-collapse:collapse; border:2px solid #000000; margin:0; table-layout:fixed;">
    <tr>
        <td style="border-right:1.5px solid #000000; border-bottom:1.5px solid #000000; padding:12px 16px; width:120px; max-width:120px; overflow:hidden; text-align:center; vertical-align:middle;">
            <img src="[LOGO_BASE64]" width="110" height="39" style="width:110px; height:39px; max-width:110px; display:block; margin:auto;" alt="Logo">
        </td>
        <td style="border-bottom:1.5px solid #000000; padding:20px 24px; text-align:center; vertical-align:middle;">
            <div style="font-family:'Times New Roman', Times, serif; font-size:16pt; font-weight:bold; color:#000000; text-transform:uppercase; line-height:1.35;">URD &ndash; USER REQUIREMENTS DOCUMENT</div>
        </td>
    </tr>
    <tr>
        <td colspan="2" style="padding:10px 20px;">
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold;">Mã hiệu:</span>
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt;"> URD-[MODULE]-[SỐ]-01</span>
            &nbsp;&nbsp;&nbsp;&nbsp;
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold;">Phiên bản:</span>
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt;"> V1.0</span>
            &nbsp;&nbsp;&nbsp;&nbsp;
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold;">Ngày:</span>
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt;"> [DD/MM/YYYY]</span>
        </td>
    </tr>
</table>

<div style="margin-top:2cm;">
    <p style="font-family:'Times New Roman', Times, serif; font-size:14pt; font-weight:bold; color:#1f4e78; margin:0 0 4px 0; text-transform:uppercase; letter-spacing:0.5px;">Revision History</p>
    <hr style="border:none; border-top:1.5px solid #1f4e78; margin:0 0 10px 0;">
    <p style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-style:italic; color:#333333; margin:0 0 10px 0;">
        [A]: Add &ndash; <u>Thêm mới</u> &nbsp;|&nbsp; [U]: Update &ndash; <u>Cập nhật, thay đổi</u> &nbsp;|&nbsp; [D]: Delete &ndash; <u>Xóa</u>
    </p>
    <table style="width:100%; border-collapse:collapse; table-layout:fixed;">
        <thead>
            <tr>
                <th style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; background-color:#dae3f3; text-align:center; width:90px;">Date</th>
                <th style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; background-color:#dae3f3; text-align:center; width:75px;">Version</th>
                <th style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; background-color:#dae3f3; text-align:center; width:110px;">Author</th>
                <th style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; background-color:#dae3f3; text-align:center; width:110px;">Reviewer</th>
                <th style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; background-color:#dae3f3; text-align:center; width:110px;">Approver</th>
                <th style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; background-color:#dae3f3; text-align:center;">Change Description</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; text-align:center;">[DD/MM/YYYY]</td>
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; text-align:center;">V1.0</td>
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; text-align:center;">[Tên tác giả]</td>
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; text-align:center;">[Reviewer]</td>
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; text-align:center;">[Approver]</td>
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt;">[A] Khởi tạo tài liệu URD [Tên hệ thống]</td>
            </tr>
        </tbody>
    </table>
</div>

<!-- ============================================================ -->
<!-- MỤC LỤC (Thay số trang thực vào cột cuối trước khi bàn giao) -->
<!-- ============================================================ -->
<div class="toc-title" style="page-break-before: always; mso-page-break-before: always;">MỤC LỤC</div>
<div class="toc-list">
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">A. GIỚI THIỆU<span style="mso-tab-count:1 dotted">	</span>1</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. Mục đích tài liệu<span style="mso-tab-count:1 dotted">	</span>1</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">2. Thông tin chung &amp; Hiện trạng (AS-IS vs TO-BE)<span style="mso-tab-count:1 dotted">	</span>1</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">3. Thuật ngữ và viết tắt<span style="mso-tab-count:1 dotted">	</span>1</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">B. TỔNG QUAN HỆ THỐNG &amp; PHẠM VI<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. Sơ đồ luồng nghiệp vụ tổng quan (BPMN)<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">2. Phân loại nhóm luồng &amp; sơ đồ luồng chính<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">3. Danh sách chức năng &amp; Ma trận phân quyền<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">4. Đặc tả giao diện dùng chung &amp; trạng thái hệ thống<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG NGHIỆP VỤ<span style="mso-tab-count:1 dotted">	</span>3</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. [Tên Luồng 1]<span style="mso-tab-count:1 dotted">	</span>4</p>
    <p class="toc-entry toc-l3" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 1.5cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1.1 Đặc tả chi tiết<span style="mso-tab-count:1 dotted">	</span>4</p>
    <p class="toc-entry toc-l3" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 1.5cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1.2 Quy tắc nghiệp vụ<span style="mso-tab-count:1 dotted">	</span>4</p>
    <p class="toc-entry toc-l3" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 1.5cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1.3 Đặc tả giao diện<span style="mso-tab-count:1 dotted">	</span>4</p>
    <p class="toc-entry toc-l3" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 1.5cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1.4 Edge cases &amp; Mã lỗi<span style="mso-tab-count:1 dotted">	</span>4</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">D. TRƯỜNG HỢP LỖI &amp; THÔNG BÁO HỆ THỐNG<span style="mso-tab-count:1 dotted">	</span>5</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">E. YÊU CẦU PHI CHỨC NĂNG<span style="mso-tab-count:1 dotted">	</span>6</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">F. PHỤ LỤC &amp; TÀI LIỆU THAM KHẢO<span style="mso-tab-count:1 dotted">	</span>7</p>
</div>

<!-- ============================================================ -->
<!-- A. GIỚI THIỆU                                                 -->
<!-- ============================================================ -->
<h1>A. GIỚI THIỆU</h1>

<h3>1. Mục đích tài liệu</h3>
<p>Tài liệu này đặc tả các yêu cầu người dùng cuối đối với <b>[Tên hệ thống/tính năng]</b> trên [Kênh áp dụng]. [Mô tả ngắn phạm vi tài liệu].</p>
<p>Tài liệu làm cơ sở nghiệp vụ để Frontend, Backend, Quản trị cấu hình và QA/QC xây dựng giải pháp kỹ thuật và kịch bản UAT. Mỗi luồng được trình bày như một mục độc lập gồm 4 phần: đặc tả chi tiết, quy tắc nghiệp vụ, đặc tả giao diện &amp; ràng buộc trường, edge cases &amp; bảng mã lỗi.</p>

<h3>2. Thông tin chung &amp; Hiện trạng (AS-IS vs TO-BE)</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 5%; text-align: center;">STT</th>
            <th style="width: 22%;">Hạng mục</th>
            <th style="width: 73%;">Mô tả chi tiết</th>
        </tr>
    </thead>
    <tbody>
        <tr><td style="text-align: center;">1</td><td><b>Giới thiệu tổng quan</b></td><td>[Mô tả bối cảnh dự án và giá trị kinh doanh]</td></tr>
        <tr><td style="text-align: center;">2</td><td><b>Hiện trạng (AS-IS)</b></td><td>[Mô tả quy trình hiện tại và điểm nghẽn]</td></tr>
        <tr><td style="text-align: center;">3</td><td><b>Mục tiêu (TO-BE)</b></td><td>[Mục tiêu cụ thể và KPI kỳ vọng]</td></tr>
        <tr><td style="text-align: center;">4</td><td><b>Phạm vi triển khai</b></td><td><b>Kỹ thuật:</b> [Nền tảng]<br><b>Nghiệp vụ:</b> [Các luồng bao phủ]<br><b>Tổ chức:</b> [Các nhóm người dùng]</td></tr>
    </tbody>
</table>

<h3>3. Thuật ngữ và viết tắt</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 5%; text-align: center;">STT</th>
            <th style="width: 14%;">Thuật ngữ</th>
            <th style="width: 26%;">Tên đầy đủ</th>
            <th style="width: 55%;">Mô tả ý nghĩa</th>
        </tr>
    </thead>
    <tbody>
        <tr><td style="text-align: center;">1</td><td>URD</td><td>User Requirements Document</td><td>Tài liệu yêu cầu người dùng</td></tr>
        <tr><td style="text-align: center;">2</td><td>[Thuật ngữ]</td><td>[Tên đầy đủ]</td><td>[Giải thích ý nghĩa]</td></tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- B. TỔNG QUAN HỆ THỐNG & PHẠM VI                              -->
<!-- ============================================================ -->
<h1>B. TỔNG QUAN HỆ THỐNG &amp; PHẠM VI</h1>

<h3>1. Sơ đồ luồng nghiệp vụ tổng quan (BPMN)</h3>
<div style="text-align:center; page-break-inside:avoid; margin:10px 0; overflow:hidden;">
<img class="diagram-img" width="605" height="493" style="width:16.0cm; height:auto; display:block; margin:0 auto; border:none; padding:0; mso-width-source:userset; mso-height-source:userset;" src="[DIAGRAM_BASE64]">
</div>
<div class="note-box">
    <strong>Cách đọc sơ đồ (BPMN):</strong> [N] làn trách nhiệm (swimlane): <strong>Người dùng</strong> – thao tác giao diện; <strong>Frontend</strong> – hiển thị &amp; điều phối; <strong>Backend &amp; Tích hợp</strong> – xử lý nghiệp vụ &amp; dịch vụ liên quan.
</div>
<p><b>Nguyên tắc vận hành xuyên suốt:</b></p>
<ul>
    <li>Backend xử lý toàn bộ tính toán và kiểm tra điều kiện; Frontend nhận kết quả và hiển thị theo thời gian thực.</li>
    <li>Mọi ngưỡng cấu hình (giá, biểu phí, giới hạn số lượng, phương thức thanh toán) nạp động từ hệ thống quản trị — không hardcode phía Frontend.</li>
</ul>

<h3>2. Phân loại nhóm luồng &amp; sơ đồ luồng chính</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 24%;">Nhóm luồng</th>
            <th style="width: 38%;">Mô tả</th>
            <th style="width: 38%;">Áp dụng cho</th>
        </tr>
    </thead>
    <tbody>
        <tr><td><b>Nhóm 1 — [Tên nhóm]</b></td><td>[Mô tả đặc điểm chung]</td><td>[Danh sách luồng thuộc nhóm]</td></tr>
    </tbody>
</table>

<h3>3. Danh sách chức năng &amp; Ma trận phân quyền</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 5%; text-align: center;">STT</th>
            <th style="width: 33%;">Luồng / Chức năng</th>
            <th style="width: 14%; text-align: center;">Loại / Nhóm</th>
            <th style="width: 48%;">Mô tả tóm tắt</th>
        </tr>
    </thead>
    <tbody>
        <tr><td style="text-align: center;">1</td><td>[Tên luồng 1]</td><td style="text-align: center;">[Loại]</td><td>[Mô tả ngắn]</td></tr>
    </tbody>
</table>
<div style="height:18px; line-height:18px;">&nbsp;</div>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 40%;">Chức năng / Module</th>
            <th style="width: 15%; text-align: center;">Role 1</th>
            <th style="width: 15%; text-align: center;">Role 2</th>
            <th style="width: 15%; text-align: center;">Role 3</th>
            <th style="width: 15%; text-align: center;">Admin</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>[Chức năng 1]</td>
            <td style="text-align: center; color: green; font-weight: bold;">Có</td>
            <td style="text-align: center; color: green; font-weight: bold;">Có</td>
            <td style="text-align: center; color: green; font-weight: bold;">Có</td>
            <td style="text-align: center; color: red; font-weight: bold;">Không</td>
        </tr>
    </tbody>
</table>

<h3>4. Đặc tả giao diện dùng chung &amp; trạng thái hệ thống</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 18%;">Thành phần / Trạng thái</th>
            <th style="width: 16%;">Màn hình áp dụng</th>
            <th style="width: 12%; text-align: center;">Bắt buộc</th>
            <th style="width: 54%;">Yêu cầu hiển thị &amp; hành vi</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><b>Lỗi tải / tính giá</b></td>
            <td>[Màn hình]</td>
            <td style="text-align: center;">Có</td>
            <td>Khi API lỗi/timeout, giữ người dùng tại màn hiện tại, bảo toàn dữ liệu đã nhập; hiển thị <span class="error-inline">"Chưa thể cập nhật thông tin. Vui lòng thử lại."</span>; CTA <b>Thử lại</b>.</td>
        </tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG NGHIỆP VỤ                      -->
<!-- ============================================================ -->
<h1>C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG NGHIỆP VỤ</h1>
<p>Mỗi luồng gồm 4 phần: <b>.1</b> Đặc tả chi tiết; <b>.2</b> Quy tắc nghiệp vụ; <b>.3</b> Đặc tả giao diện &amp; ràng buộc trường; <b>.4</b> Edge cases &amp; Bảng mã lỗi.</p>

<h2>1. [Tên Luồng 1]</h2>
<p><span class="flow-band">Loại: [Phân loại]</span> &nbsp; [Mô tả ngắn về luồng này]</p>

<h3>1.1 Đặc tả chi tiết (Quy trình từng bước)</h3>
<table class="usecase-table">
    <tr><td class="label">Tác nhân</td><td>[Đối tượng thực hiện]</td></tr>
    <tr><td class="label">Điều kiện bắt đầu</td><td>[Tiền điều kiện]</td></tr>
    <tr>
        <td class="label">Luồng xử lý chính</td>
        <td>
            <b>B1:</b> [Hành động người dùng] &rarr; [Phản hồi hệ thống].<br>
            <b>B2:</b> [Hành động tiếp theo] &rarr; [Phản hồi hệ thống].
        </td>
    </tr>
    <tr><td class="label">Điều kiện kết thúc</td><td>[Trạng thái sau hoàn tất]</td></tr>
    <tr><td class="label">Luồng thay thế / Ngoại lệ</td><td><b>Alt 1 — [Tên ngoại lệ]:</b> [Điều kiện] &rarr; [Hành vi xử lý].</td></tr>
</table>

<h3>1.2 Quy tắc nghiệp vụ</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 14%; text-align:center;">Mã</th>
            <th style="width: 24%;">Tên quy tắc</th>
            <th style="width: 62%;">Nội dung &amp; Logic hệ thống</th>
        </tr>
    </thead>
    <tbody>
        <tr><td style="text-align:center;">BR-01</td><td>[Tên quy tắc 1]</td><td>[Mô tả logic, điều kiện, nguồn cấu hình]</td></tr>
        <tr><td style="text-align:center;">BR-02</td><td>[Tên quy tắc 2]</td><td>[Mô tả logic]</td></tr>
    </tbody>
</table>

<h3>1.3 Đặc tả giao diện &amp; ràng buộc trường</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 20%;">Phần tử</th>
            <th style="width: 16%;">Màn hình</th>
            <th style="width: 8%; text-align:center;">Bắt buộc</th>
            <th style="width: 56%;">Ràng buộc &amp; hành vi</th>
        </tr>
    </thead>
    <tbody>
        <tr><td><b>[Tên phần tử]</b></td><td>[Màn hình]</td><td style="text-align:center;">Có</td><td>[Mô tả validation và phản hồi giao diện]</td></tr>
    </tbody>
</table>

<h3>1.4 Edge cases &amp; Bảng mã lỗi</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 16%;">Mã lỗi</th>
            <th style="width: 26%;">Trường hợp</th>
            <th style="width: 36%;">Message hiển thị</th>
            <th style="width: 22%;">Hành vi hệ thống</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>ERR_01</td>
            <td>[Trường hợp lỗi 1]</td>
            <td><span class="error-inline">"[Nội dung thông báo lỗi]"</span></td>
            <td>[Hành vi UI / CTA]</td>
        </tr>
        <tr>
            <td>MSG_OK</td>
            <td>Xử lý thành công</td>
            <td><span class="success-inline">"[Nội dung thông báo thành công]"</span></td>
            <td>[Chuyển màn hình hoàn tất]</td>
        </tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- D. TRƯỜNG HỢP LỖI & THÔNG BÁO HỆ THỐNG                       -->
<!-- ============================================================ -->
<h1>D. TRƯỜNG HỢP LỖI &amp; THÔNG BÁO HỆ THỐNG</h1>

<h3>1. Nguyên tắc hiển thị lỗi &amp; retry</h3>
<ul>
    <li>Thông điệp hiển thị cho người dùng nêu rõ nguyên nhân và hành động tiếp theo; mã lỗi kỹ thuật phục vụ log và hỗ trợ vận hành.</li>
    <li>Chặn thao tác xác nhận/thanh toán khi dữ liệu tính toán chưa được xác thực hợp lệ.</li>
</ul>

<h3>2. Bảng mã lỗi dùng chung</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 15%;">Mã lỗi</th>
            <th style="width: 18%;">Màn hình</th>
            <th style="width: 25%;">Điều kiện</th>
            <th style="width: 28%;">Message thông báo</th>
            <th style="width: 14%;">Hành động</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>CALC_FAILED</td>
            <td>[Màn hình]</td>
            <td>API tính toán trả lỗi hoặc timeout.</td>
            <td><span class="error-inline">"Chưa thể cập nhật dữ liệu. Vui lòng thử lại."</span></td>
            <td>Thử lại; chặn submit</td>
        </tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- E. YÊU CẦU PHI CHỨC NĂNG                                     -->
<!-- ============================================================ -->
<h1>E. YÊU CẦU PHI CHỨC NĂNG</h1>
<ul>
    <li><b>Hiệu năng:</b> Phản hồi xử lý API tiêu chuẩn ≤ 500ms (P95).</li>
    <li><b>Bảo mật:</b> Mã hóa HTTPS (TLS 1.3), che thông tin nhạy cảm, kiểm tra phân quyền phía server.</li>
    <li><b>UI/UX:</b> Hiển thị chuẩn trên Desktop &amp; Mobile, không hardcode dữ liệu cấu hình động.</li>
</ul>

<!-- ============================================================ -->
<!-- F. PHỤ LỤC & TÀI LIỆU THAM KHẢO                             -->
<!-- ============================================================ -->
<h1>F. PHỤ LỤC &amp; TÀI LIỆU THAM KHẢO</h1>
<ul>
    <li>Tài liệu thiết kế UI/UX: [Link thiết kế]</li>
    <li>Sơ đồ BPMN: `thuyttdoc/pic-ba/[tên_flow]_bpmn.svg`</li>
    <li>Đặc tả API tích hợp: [Link API Spec]</li>
</ul>

<!-- ============================================================ -->
<!-- FOOTER ĐÁNH SỐ TRANG (MS WORD)                               -->
<!-- ============================================================ -->
<div style='mso-element:footer' id="f1">
    <p class="MsoFooter" align="center" style="text-align:center; font-family:'Times New Roman', serif; font-size:9pt; color:#666666;">
        Trang <!--[if supportFields]><span style='mso-element:field-begin'></span><span style='mso-spacerun:yes'> </span>PAGE <span style='mso-element:field-separator'></span><![endif]--><span>1</span><!--[if supportFields]><span style='mso-element:field-end'></span><![endif]--> / <!--[if supportFields]><span style='mso-element:field-begin'></span><span style='mso-spacerun:yes'> </span>NUMPAGES <span style='mso-element:field-separator'></span><![endif]--><span>1</span><!--[if supportFields]><span style='mso-element:field-end'></span><![endif]-->&nbsp;&nbsp;|&nbsp;&nbsp;URD-[MODULE]-[SỐ]-01 &middot; V1.0
    </p>
</div>

</div>
</body>
</html>
```
