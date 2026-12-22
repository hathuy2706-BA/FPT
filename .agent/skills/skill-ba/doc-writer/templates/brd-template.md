# BRD TEMPLATE — TÀI LIỆU YÊU CẦU NGHIỆP VỤ (BUSINESS REQUIREMENTS DOCUMENT)

> **Hướng dẫn sử dụng template này:**
> - File output là `.doc` (HTML-based, mở được bằng MS Word), lưu tại `thuyttdoc/doc/`.
> - Giữ nguyên CSS `Times New Roman`, `line-height: 1.15`, detail `13pt`, `h1 16pt`, `h2 15pt`, `h3 14pt` Bold.
> - Logo & sơ đồ BPMN nhúng dạng `base64 Data URI`; sơ đồ lưu tại `thuyttdoc/pic-ba/`.
> - Business Rules viết dạng bảng 3 cột, dùng mã `BR-01, BR-02...` (không tiền tố, reset cho mỗi luồng/tính năng mới).
> - Kiểm định trước khi bàn giao: `python3 .agent/scripts/audit_deliverable.py <đường_dẫn_file>`.

---

## PHẦN 1 — HTML SHELL CHUẨN (Copy toàn bộ vào file `.doc`)

```html
<html xmlns:o='urn:schemas-microsoft-com:office:office' xmlns:w='urn:schemas-microsoft-com:office:word' xmlns='http://www.w3.org/TR/REC-html40'>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>BRD - [TÊN HỆ THỐNG]</title>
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

    /* ===== BẢNG — cố định vừa sườn trang ===== */
    table { max-width: 100%; box-sizing: border-box; }
    th, td { box-sizing: border-box; word-wrap: break-word; overflow-wrap: anywhere; word-break: break-word; }
    table.data-table { border-collapse: collapse; width: 100%; margin-top: 10px; margin-bottom: 15px; table-layout: fixed; mso-table-layout-alt: fixed; word-wrap: break-word; }
    table.data-table th, table.data-table td { border: 1px solid #000000; padding: 6px 8px; text-align: left; vertical-align: top; font-family: 'Times New Roman', Times, serif; font-size: 13pt; overflow-wrap: anywhere; word-break: break-word; }
    table.data-table th { background-color: #d9e1f2; font-weight: bold; color: #1f4e78; font-size: 13pt; }

    /* ===== MỤC LỤC — WORD CLASSIC STYLE ===== */
    .toc-title { page-break-before: always; mso-page-break-before: always; font-family: 'Times New Roman', Times, serif; font-size: 16pt; font-weight: bold; text-align: center; color: #000000; text-transform: uppercase; margin-bottom: 18px; letter-spacing: 0; padding-bottom: 0; border-bottom: none; }
    .toc-list { width: 100%; margin-bottom: 2px; }
    p.toc-entry { font-family: 'Times New Roman', Times, serif; color: #000000; font-size: 13pt; line-height: 1.25; margin-top: 0; margin-bottom: 6px; text-align: left; white-space: normal; overflow-wrap: normal; word-break: normal; mso-tab-count: 1; }
    p.toc-l1 { font-weight: bold; margin-left: 0; text-indent: 0; tab-stops: right dotted 16.8cm; }
    p.toc-l2 { font-weight: normal; margin-left: 0.75cm; text-indent: 0; tab-stops: right dotted 16.8cm; }
    p.toc-l3 { font-weight: normal; margin-left: 1.5cm; text-indent: 0; tab-stops: right dotted 16.8cm; }

    /* ===== TIỆN ÍCH ===== */
    ul, ol { margin-top: 5px; margin-bottom: 10px; padding-left: 20px; }
    li { margin-bottom: 4px; overflow-wrap: anywhere; word-break: break-word; font-family: 'Times New Roman', Times, serif; font-size: 13pt; }
    p { margin-top: 0; margin-bottom: 8px; text-align: justify; overflow-wrap: anywhere; word-break: break-word; font-family: 'Times New Roman', Times, serif; font-size: 13pt; }
    .error-inline { color: #c00000; font-family: 'Times New Roman', Times, serif; font-size: 13pt; font-style: italic; font-weight: bold; }
    .success-inline { color: #385723; font-family: 'Times New Roman', Times, serif; font-size: 13pt; font-weight: bold; }
    .diagram-img { width: 16.0cm; height: auto; display: block; margin: 10px auto; border: none; padding: 0; background: #fff; mso-style-priority: 100; }
    .note-box { background-color: #fcf8e3; border: 1px solid #faebcc; color: #8a6d3b; padding: 12px; margin-bottom: 15px; font-family: 'Times New Roman', Times, serif; font-size: 13pt; }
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
            <div style="font-family:'Times New Roman', Times, serif; font-size:16pt; font-weight:bold; color:#000000; text-transform:uppercase; line-height:1.35;">BRD &ndash; BUSINESS REQUIREMENTS DOCUMENT</div>
        </td>
    </tr>
    <tr>
        <td colspan="2" style="padding:10px 20px;">
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold;">Mã hiệu:</span>
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt;"> BRD-[MODULE]-[SỐ]-01</span>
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
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt;">[A] Khởi tạo tài liệu BRD [Tên hệ thống]</td>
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
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">2. Thông tin chung &amp; Phạm vi (AS-IS vs TO-BE)<span style="mso-tab-count:1 dotted">	</span>1</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">3. Thuật ngữ và viết tắt<span style="mso-tab-count:1 dotted">	</span>1</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">B. TỔNG QUAN LUỒNG NGHIỆP VỤ &amp; PHÂN QUYỀN<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. Sơ đồ luồng nghiệp vụ tổng quan (BPMN)<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">2. Danh sách các chức năng (Functional List)<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">3. Ma trận phân quyền (Permission Matrix)<span style="mso-tab-count:1 dotted">	</span>2</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG CHỨC NĂNG &amp; GIAO DIỆN<span style="mso-tab-count:1 dotted">	</span>3</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. [Tên Nhóm / Luồng Chức năng 1]<span style="mso-tab-count:1 dotted">	</span>4</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">D. YÊU CẦU PHI CHỨC NĂNG &amp; KỊCH BẢN NGOẠI LỆ<span style="mso-tab-count:1 dotted">	</span>5</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">E. PHỤ LỤC &amp; TÀI LIỆU THAM KHẢO<span style="mso-tab-count:1 dotted">	</span>6</p>
</div>

<!-- ============================================================ -->
<!-- A. GIỚI THIỆU                                                 -->
<!-- ============================================================ -->
<h1>A. GIỚI THIỆU</h1>

<h3>1. Mục đích tài liệu</h3>
<p>Tài liệu này mô tả đầy đủ các yêu cầu nghiệp vụ (Business Requirements) đối với <b>[Tên dự án/phân hệ]</b>, làm cơ sở thống nhất giữa các bên nghiệp vụ, thiết kế, phát triển và kiểm thử nghiệm thu (UAT).</p>

<h3>2. Thông tin chung &amp; Phạm vi (AS-IS vs TO-BE)</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 5%; text-align: center;">STT</th>
            <th style="width: 22%;">Hạng mục</th>
            <th style="width: 73%;">Mô tả chi tiết</th>
        </tr>
    </thead>
    <tbody>
        <tr><td style="text-align: center;">1</td><td><b>Giới thiệu tổng quan</b></td><td>[Tóm tắt bài toán kinh doanh và phạm vi giải pháp]</td></tr>
        <tr><td style="text-align: center;">2</td><td><b>Hiện trạng (AS-IS)</b></td><td>[Mô tả quy trình/hệ thống hiện tại và các vấn đề tồn đọng]</td></tr>
        <tr><td style="text-align: center;">3</td><td><b>Mục tiêu (TO-BE)</b></td><td>[Mục tiêu cải tiến và chỉ số đo lường thành công]</td></tr>
        <tr><td style="text-align: center;">4</td><td><b>Phạm vi &amp; Đối tượng</b></td><td><b>In-Scope:</b> [Các luồng trong phạm vi]<br><b>Out-of-Scope:</b> [Các phần loại trừ]<br><b>Đối tượng:</b> [Nhóm người dùng]</td></tr>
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
        <tr><td style="text-align: center;">1</td><td>BRD</td><td>Business Requirements Document</td><td>Tài liệu yêu cầu nghiệp vụ</td></tr>
        <tr><td style="text-align: center;">2</td><td>[Thuật ngữ]</td><td>[Tên đầy đủ]</td><td>[Giải thích ý nghĩa]</td></tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- B. TỔNG QUAN LUỒNG NGHIỆP VỤ & PHÂN QUYỀN                    -->
<!-- ============================================================ -->
<h1>B. TỔNG QUAN LUỒNG NGHIỆP VỤ &amp; PHÂN QUYỀN</h1>

<h3>1. Sơ đồ luồng nghiệp vụ tổng quan (BPMN)</h3>
<div style="text-align:center; page-break-inside:avoid; margin:10px 0; overflow:hidden;">
<img class="diagram-img" width="605" height="493" style="width:16.0cm; height:auto; display:block; margin:0 auto; border:none; padding:0; mso-width-source:userset; mso-height-source:userset;" src="[DIAGRAM_BASE64]">
</div>
<div class="note-box">
    <strong>Cách đọc sơ đồ:</strong> Mô tả các làn trách nhiệm (Khách hàng / Frontend / Backend &amp; Tích hợp) và thứ tự xử lý xuyên suốt quy trình.
</div>

<h3>2. Danh sách các chức năng (Functional List)</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 5%; text-align: center;">STT</th>
            <th style="width: 25%;">Module / Chức năng</th>
            <th style="width: 15%; text-align: center;">Loại (New/Update)</th>
            <th style="width: 55%;">Mô tả tóm tắt hành vi hệ thống</th>
        </tr>
    </thead>
    <tbody>
        <tr><td style="text-align: center;">1</td><td>[Chức năng 1]</td><td style="text-align: center;">New</td><td>[Mô tả phạm vi nghiệp vụ]</td></tr>
    </tbody>
</table>

<h3>3. Ma trận phân quyền (Permission Matrix)</h3>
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

<!-- ============================================================ -->
<!-- C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG CHỨC NĂNG & GIAO DIỆN           -->
<!-- ============================================================ -->
<h1>C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG CHỨC NĂNG &amp; GIAO DIỆN</h1>

<h2>1. [Tên Nhóm / Luồng Chức năng 1]</h2>

<h3>1.1 Business Workflow</h3>
<p>[Mô tả quy trình tương tác từng bước (Bước 1 → Bước N) và luồng thay thế nếu có].</p>

<h3>1.2 Quy tắc nghiệp vụ (Business Rules)</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 14%; text-align: center;">Mã Rule</th>
            <th style="width: 24%;">Tên Quy tắc</th>
            <th style="width: 62%;">Nội dung quy tắc chi tiết &amp; Logic xử lý hệ thống</th>
        </tr>
    </thead>
    <tbody>
        <tr><td style="text-align: center;">BR-01</td><td>[Tên quy tắc 1]</td><td>[Chi tiết điều kiện, phép tính, ràng buộc dữ liệu]</td></tr>
        <tr><td style="text-align: center;">BR-02</td><td>[Tên quy tắc 2]</td><td>[Chi tiết logic hệ thống]</td></tr>
    </tbody>
</table>

<h3>1.3 Mô tả Giao diện &amp; Ràng buộc Trường (Screen Fields &amp; Validation)</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 20%;">Tên trường / Phần tử</th>
            <th style="width: 16%;">Kiểu hiển thị</th>
            <th style="width: 10%; text-align: center;">Bắt buộc</th>
            <th style="width: 54%;">Hành vi / Ràng buộc / Logic hệ thống</th>
        </tr>
    </thead>
    <tbody>
        <tr><td><b>[Tên trường 1]</b></td><td>Textbox / Select</td><td style="text-align: center;">Có</td><td>[Độ dài, định dạng, validation, phản hồi UI]</td></tr>
    </tbody>
</table>

<h3>1.4 Các trường hợp lỗi &amp; Thông báo hiển thị (Error Messages)</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 8%; text-align: center;">STT</th>
            <th style="width: 26%;">Tình huống lỗi</th>
            <th style="width: 38%;">Thông báo hiển thị chính xác</th>
            <th style="width: 28%;">Hành vi giao diện &amp; Xử lý hệ thống</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td style="text-align: center;">1</td>
            <td>[Điều kiện gây lỗi]</td>
            <td><span class="error-inline">"[Thông báo lỗi hiển thị cho người dùng]"</span></td>
            <td>[Highlight trường lỗi, disable nút gửi...]</td>
        </tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- D. YÊU CẦU PHI CHỨC NĂNG & KỊCH BẢN NGOẠI LỆ                 -->
<!-- ============================================================ -->
<h1>D. YÊU CẦU PHI CHỨC NĂNG &amp; KỊCH BẢN NGOẠI LỆ</h1>

<h3>1. Yêu cầu phi chức năng</h3>
<ul>
    <li><b>Hiệu năng:</b> Thời gian phản hồi API &le; 500ms (P95); chịu tải đồng thời theo mục tiêu dự án.</li>
    <li><b>Bảo mật:</b> Truyền tải HTTPS (TLS 1.3), che dữ liệu nhạy cảm, kiểm tra phân quyền phía server.</li>
    <li><b>UI/UX:</b> Tương thích Desktop &amp; Mobile; dữ liệu cấu hình động không hardcode Frontend.</li>
</ul>

<h3>2. Kịch bản kiểm thử ngoại lệ (Edge Cases)</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 15%; text-align: center;">Mã TC</th>
            <th style="width: 38%;">Kịch bản Ngoại lệ</th>
            <th style="width: 47%;">Kết quả mong đợi (Expected Output)</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td style="text-align: center;">TC-EX-01</td>
            <td>[Mô tả kịch bản biên / lỗi tích hợp / timeout]</td>
            <td>[Hành vi hệ thống bắt buộc và thông điệp hiển thị]</td>
        </tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- E. PHỤ LỤC & TÀI LIỆU THAM KHẢO                             -->
<!-- ============================================================ -->
<h1>E. PHỤ LỤC &amp; TÀI LIỆU THAM KHẢO</h1>
<ul>
    <li>Thiết kế giao diện: [Link thiết kế]</li>
    <li>Sơ đồ nghiệp vụ: `thuyttdoc/pic-ba/[tên_flow]_bpmn.svg`</li>
    <li>Đặc tả API tích hợp: [Link API Spec]</li>
</ul>

<!-- ============================================================ -->
<!-- FOOTER ĐÁNH SỐ TRANG (MS WORD)                               -->
<!-- ============================================================ -->
<div style='mso-element:footer' id="f1">
    <p class="MsoFooter" align="center" style="text-align:center; font-family:'Times New Roman', serif; font-size:9pt; color:#666666;">
        Trang <!--[if supportFields]><span style='mso-element:field-begin'></span><span style='mso-spacerun:yes'> </span>PAGE <span style='mso-element:field-separator'></span><![endif]--><span>1</span><!--[if supportFields]><span style='mso-element:field-end'></span><![endif]--> / <!--[if supportFields]><span style='mso-element:field-begin'></span><span style='mso-spacerun:yes'> </span>NUMPAGES <span style='mso-element:field-separator'></span><![endif]--><span>1</span><!--[if supportFields]><span style='mso-element:field-end'></span><![endif]-->&nbsp;&nbsp;|&nbsp;&nbsp;BRD-[MODULE]-[SỐ]-01 &middot; V1.0
    </p>
</div>

</div>
</body>
</html>
```
