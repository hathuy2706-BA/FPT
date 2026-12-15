# URD TEMPLATE — TÀI LIỆU YÊU CẦU NGƯỜI DÙNG (FPT TELECOM CHUẨN)

> **Hướng dẫn sử dụng template này:**
> - File output là `.doc` (HTML-based, mở được bằng MS Word)
> - Thay toàn bộ `[PLACEHOLDER]` bằng nội dung thực tế
> - Logo: nhúng dạng base64 Data URI (`data:image/png;base64,...`) để tránh broken link khi mở trên máy khác
> - Mỗi đầu mục lớn (A, B, C, D, E, F) PHẢI xuống trang mới (`h1` đã có `page-break-before: always`)
> - Mỗi `h2` (luồng trong mục C) cũng PHẢI xuống trang mới (`h2` đã có `page-break-before: always`)
> - Sơ đồ flow: dùng skill `diagram-drawer`, xuất PNG nền trắng, nhúng bằng thẻ `<img class="diagram-img">` KHÔNG có border/padding
> - BR (Business Rules) viết dạng **bảng 3 cột** (Mã | Tên quy tắc | Nội dung), KHÔNG dùng alert-box
> - Mỗi luồng trong mục C gồm **4 phần cố định**: x.1 Đặc tả chi tiết · x.2 Quy tắc nghiệp vụ · x.3 Đặc tả giao diện · x.4 Edge cases & Mã lỗi

---

## PHẦN 1 — HTML SHELL (Copy toàn bộ vào file .doc)

```html
<html xmlns:o='urn:schemas-microsoft-com:office:office' xmlns:w='urn:schemas-microsoft-com:office:word' xmlns='http://www.w3.org/TR/REC-html40'>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>FPT.VN URD - [TÊN HỆ THỐNG]</title>
<style>
    /* ===== TYPOGRAPHY (Global Rule 19: Times New Roman; line-spacing 1.15; detail 13pt; H1 16pt, H2 15pt, H3 14pt Bold) ===== */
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

    /* ===== TRANG BÌA ===== */
    .cover-container { border: 4px double #1f4e78; padding: 50px 40px; margin: 10px; min-height: 800px; position: relative; }
    .cover-logo { width: 4cm; height: 1.4cm; display: block; margin: 0; }
    .cover-badge { display: inline-block; border: 1.5px solid #c00000; color: #c00000; font-family: 'Times New Roman', Times, serif; font-size: 10pt; font-weight: bold; letter-spacing: 0.5px; padding: 4px 12px; }
    .cover-org { font-family: 'Times New Roman', Times, serif; color: #808080; font-size: 11pt; font-weight: bold; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 18px; }
    .cover-title-en { font-family: 'Times New Roman', Times, serif; color: #1f4e78; font-size: 13pt; font-style: italic; margin-top: -6px; margin-bottom: 26px; }
    .cover-scope { font-family: 'Times New Roman', Times, serif; color: #595959; font-size: 13pt; margin-top: 8px; }
    .cover-copyright { border-top: 1px solid #d0d0d0; margin-top: 28px; padding-top: 10px; text-align: center; font-family: 'Times New Roman', Times, serif; font-size: 10pt; color: #808080; }
    .cover-title-box { text-align: center; margin-top: 40px; margin-bottom: 60px; }
    .cover-title-main { font-family: 'Times New Roman', Times, serif; color: #1f4e78; font-size: 24pt; font-weight: bold; text-transform: uppercase; line-height: 1.4; margin-bottom: 20px; }
    .cover-title-sub { font-family: 'Times New Roman', Times, serif; color: #e37222; font-size: 15pt; font-weight: bold; text-transform: uppercase; margin-top: 10px; letter-spacing: 0.5px; }
    .cover-meta-box { margin-top: 60px; width: 100%; border-top: 2px solid #1f4e78; padding-top: 20px; }
    .cover-meta-table { width: 100%; border-collapse: collapse; border: none; }
    .cover-meta-table td { border: none; padding: 6px 0; font-family: 'Times New Roman', Times, serif; font-size: 13pt; color: #333333; }
    .cover-meta-label { font-weight: bold; color: #1f4e78; width: 140px; }

    /* ===== HEADINGS ===== */
    /* h1 và h2 đều có page-break-before để xuống trang mới */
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
    .page-break { page-break-before: always; mso-page-break-before: always; }
    .alert-box { background-color: #fce4d6; border-left: 6px solid #ed7d31; padding: 10px; margin-top: 10px; margin-bottom: 10px; font-family: 'Times New Roman', Times, serif; font-size: 13pt; }
    .error-inline { color: #c00000; font-family: 'Times New Roman', Times, serif; font-size: 13pt; font-style: italic; font-weight: bold; }
    .success-inline { color: #385723; font-family: 'Times New Roman', Times, serif; font-size: 13pt; font-weight: bold; }
    /* diagram-img: KHÔNG có border, padding — kích thước cố định 16cm */
    .diagram-img { width: 16.0cm; height: auto; display: block; margin: 10px auto; border: none; padding: 0; background: #fff; mso-style-priority: 100; }
    .note-box { background-color: #fcf8e3; border: 1px solid #faebcc; color: #8a6d3b; padding: 12px; margin-bottom: 15px; font-family: 'Times New Roman', Times, serif; font-size: 13pt; }
    /* flow-band: nhãn loại luồng hiển thị đầu mỗi h2 luồng */
    .flow-band { background-color: #1f4e78; color: #ffffff; font-family: 'Times New Roman', Times, serif; font-weight: bold; padding: 3px 8px; font-size: 13pt; border-radius: 3px; }
</style>
</head>
<body>

<!-- ⚠️ BẮT BUỘC: bọc toàn bộ thân tài liệu trong div.Section1 -->
<div class="Section1">

<!-- ============================================================ -->
<!-- TRANG BÌA                                                     -->
<!-- ============================================================ -->

<!-- Bảng 1: Header tài liệu -->
<table style="width:100%; border-collapse:collapse; border:2px solid #000000; margin:0; table-layout:fixed;">
    <tr>
        <td style="border-right:1.5px solid #000000; border-bottom:1.5px solid #000000; padding:12px 16px; width:120px; max-width:120px; overflow:hidden; text-align:center; vertical-align:middle;">
            <!-- Logo base64: python3 -c "import base64; print('data:image/png;base64,'+base64.b64encode(open('docs/images/logoftel.png','rb').read()).decode())" -->
            <img src="[LOGO_BASE64]" width="110" height="39" style="width:110px; height:39px; max-width:110px; display:block; margin:auto;" alt="FPT Telecom">
        </td>
        <td style="border-bottom:1.5px solid #000000; padding:20px 24px; text-align:center; vertical-align:middle;">
            <div style="font-family:'Times New Roman', Times, serif; font-size:16pt; font-weight:bold; color:#000000; text-transform:uppercase; line-height:1.35;">FPT.VN URD &ndash; USER REQUIREMENTS DOCUMENT</div>
        </td>
    </tr>
    <tr>
        <td colspan="2" style="padding:10px 20px;">
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold;">Mã hiệu:</span>
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt;"> FPT-URD-[MODULE]-[SỐ]-01</span>
            &nbsp;&nbsp;&nbsp;&nbsp;
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold;">Phiên bản:</span>
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt;"> V1.0</span>
            &nbsp;&nbsp;&nbsp;&nbsp;
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold;">Ngày:</span>
            <span style="font-family:'Times New Roman', Times, serif; font-size:13pt;"> [DD/MM/YYYY]</span>
        </td>
    </tr>
</table>

<!-- Bảng 2: Revision History — cách bảng header 2cm -->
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
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt; text-align:center;">&nbsp;</td>
                <td style="border:1px solid #000000; padding:8px 10px; font-family:'Times New Roman', Times, serif; font-size:13pt;">[A] Khởi tạo tài liệu URD [Tên hệ thống]</td>
            </tr>
            <tr>
                <td style="border:1px solid #000000; padding:20px 10px;">&nbsp;</td>
                <td style="border:1px solid #000000; padding:20px 10px;">&nbsp;</td>
                <td style="border:1px solid #000000; padding:20px 10px;">&nbsp;</td>
                <td style="border:1px solid #000000; padding:20px 10px;">&nbsp;</td>
                <td style="border:1px solid #000000; padding:20px 10px;">&nbsp;</td>
                <td style="border:1px solid #000000; padding:20px 10px;">&nbsp;</td>
            </tr>
        </tbody>
    </table>
</div>

<!-- ============================================================ -->
<!-- MỤC LỤC — class toc-title đã có page-break-before: always   -->
<!-- Điền số trang thực sau khi render bằng Word (thay "X")       -->
<!-- ============================================================ -->
<div class="toc-title" style="page-break-before: always; mso-page-break-before: always;">MỤC LỤC</div>
<div class="toc-list">
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">A. GIỚI THIỆU<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. Mục đích tài liệu<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">2. Thông tin chung &amp; Hiện trạng (AS-IS vs TO-BE)<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">3. Thuật ngữ và viết tắt<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">B. TỔNG QUAN HỆ THỐNG &amp; PHẠM VI<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. Sơ đồ luồng nghiệp vụ tổng quan (BPMN)<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">2. Phân loại nhóm luồng &amp; sơ đồ luồng chính<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">3. Danh sách chức năng &amp; Ma trận phân quyền<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">4. Đặc tả giao diện dùng chung &amp; trạng thái hệ thống<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG NGHIỆP VỤ<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. [Tên Luồng 1]<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l3" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 1.5cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1.1 Đặc tả chi tiết<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l3" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 1.5cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1.2 Quy tắc nghiệp vụ<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l3" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 1.5cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1.3 Đặc tả giao diện<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l3" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 1.5cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1.4 Edge cases &amp; Mã lỗi<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">2. [Tên Luồng 2] (nếu có)<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">D. TRƯỜNG HỢP LỖI &amp; THÔNG BÁO HỆ THỐNG<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">1. Nguyên tắc hiển thị lỗi &amp; retry<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">2. Trạng thái lỗi dùng chung<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l2" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:normal; margin:0 0 6px 0.75cm; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">3. Bảng mã lỗi dùng chung<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">E. YÊU CẦU PHI CHỨC NĂNG<span style="mso-tab-count:1 dotted">	</span>X</p>
    <p class="toc-entry toc-l1" style="font-family:'Times New Roman', Times, serif; font-size:13pt; font-weight:bold; margin:0 0 6px 0; line-height:1.25; text-align:left; tab-stops:right dotted 16.8cm;">F. PHỤ LỤC &amp; TÀI LIỆU THAM KHẢO<span style="mso-tab-count:1 dotted">	</span>X</p>
</div>

<!-- ============================================================ -->
<!-- A. GIỚI THIỆU                                                 -->
<!-- ============================================================ -->
<h1>A. GIỚI THIỆU</h1>

<h3>1. Mục đích tài liệu</h3>
<p>Tài liệu này đặc tả các yêu cầu người dùng cuối đối với <b>[Tên hệ thống/tính năng]</b> trên [Kênh: Website FPT.vn / App...]. [Mô tả ngắn phạm vi tài liệu — số luồng, loại sản phẩm/dịch vụ bao phủ].</p>
<p>Tài liệu làm cơ sở nghiệp vụ để FE, BE, QLCS, Product Hub và QA/QC xây dựng giải pháp kỹ thuật và kịch bản UAT. Mỗi luồng được trình bày như một <b>mục lớn tự chứa</b>, gồm 4 phần: đặc tả chi tiết, quy tắc nghiệp vụ, đặc tả giao diện &amp; ràng buộc trường, edge cases &amp; bảng mã lỗi.</p>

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
        <tr>
            <td style="text-align: center;">1</td>
            <td><b>Giới thiệu tổng quan</b></td>
            <td>[Mô tả ngắn gọn bối cảnh dự án, tính năng mới hoặc hệ thống sắp xây dựng]</td>
        </tr>
        <tr>
            <td style="text-align: center;">2</td>
            <td><b>Hiện trạng (AS-IS)</b></td>
            <td>[Mô tả quy trình hiện tại, bất cập cần giải quyết]</td>
        </tr>
        <tr>
            <td style="text-align: center;">3</td>
            <td><b>Mục tiêu (TO-BE)</b></td>
            <td>[Mục tiêu cụ thể, KPI hoặc hiệu quả mong muốn sau triển khai]</td>
        </tr>
        <tr>
            <td style="text-align: center;">4</td>
            <td><b>Phạm vi triển khai</b></td>
            <td><b>Kỹ thuật:</b> [Web / App / Backend / CMS...]<br><b>Nghiệp vụ:</b> [Các luồng quy trình được bao phủ]<br><b>Tổ chức:</b> [Phòng ban, đối tượng người dùng]</td>
        </tr>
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
        <tr><td style="text-align: center;">2</td><td>SKU</td><td>Stock Keeping Unit (Thiết bị)</td><td>Sản phẩm thiết bị bán lẻ: Camera, Access Point, TV...</td></tr>
        <tr><td style="text-align: center;">3</td><td>SA</td><td>Dịch vụ (Service)</td><td>Sản phẩm dịch vụ: FPT Play, Cloud, Ultrafast...</td></tr>
        <tr><td style="text-align: center;">4</td><td>SPF</td><td>Hệ thống đơn hàng FPT</td><td>Hệ thống tạo &amp; quản lý đơn hàng nội bộ</td></tr>
        <tr><td style="text-align: center;">5</td><td>QLCS / Product Hub</td><td>Quản lý Chính sách / Trung tâm SP</td><td>Nguồn khai báo động giá, biểu phí, PTTT, chu kỳ, ưu đãi</td></tr>
        <tr><td style="text-align: center;">6</td><td>PTTT / COD</td><td>Phương thức thanh toán / Cash On Delivery</td><td>VietQR, Ví MoMo/ZaloPay, Thẻ ATM/Visa, COD (thu khi nhận)</td></tr>
        <tr><td style="text-align: center;">7</td><td>BE / FE</td><td>Backend / Frontend</td><td>Hệ thống xử lý server / Giao diện người dùng</td></tr>
        <tr><td style="text-align: center;">8</td><td>[Thuật ngữ]</td><td>[Tên đầy đủ]</td><td>[Giải thích]</td></tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- B. TỔNG QUAN HỆ THỐNG & PHẠM VI                              -->
<!-- ============================================================ -->
<h1>B. TỔNG QUAN HỆ THỐNG &amp; PHẠM VI</h1>

<h3>1. Sơ đồ luồng nghiệp vụ tổng quan (BPMN)</h3>
<!-- ⚠️ KHÔNG đặt text/bullet TRƯỚC <img>. Sơ đồ đặt ngay sau heading.        -->
<!-- Chuẩn BPMN: swimlane/pool theo tác nhân; Start/End = vòng tròn mảnh/đậm;  -->
<!-- Task = chữ nhật bo góc; Exclusive Gateway = hình thoi ×;                   -->
<!-- Text Annotation = khối nét đứt; Sequence Flow = mũi tên liền.              -->
<div style="text-align:center; page-break-inside:avoid; margin:10px 0; overflow:hidden;">
<img class="diagram-img" width="605" height="493" style="width:16.0cm; height:auto; display:block; margin:0 auto; border:none; padding:0; mso-width-source:userset; mso-height-source:userset;" src="[LOGO_BASE64_DIAGRAM_TỔNG_QUAN]">
</div>
<div class="note-box">
    <strong>Cách đọc sơ đồ (BPMN):</strong> [N] làn trách nhiệm (swimlane): <strong>Khách hàng</strong> – thao tác giao diện; <strong>Website/Frontend</strong> – hiển thị &amp; điều phối; <strong>Backend &amp; Tích hợp</strong> – xử lý nghiệp vụ &amp; tích hợp SPF/CRM/Payment/Product Hub. Ký hiệu: vòng tròn mảnh = Start; vòng tròn đậm = End; chữ nhật bo góc = Task; hình thoi &times; = Exclusive Gateway; khối nét đứt = chú thích Business Rule; mũi tên liền = luồng tuần tự; mũi tên nét đứt = luồng quay lui.
</div>
<p><b>Nguyên tắc vận hành xuyên suốt (áp dụng cho mọi luồng tại Mục C):</b></p>
<ul>
    <li>BE xử lý toàn bộ tính toán (thành tiền, tạm tính, ưu đãi, cần thanh toán); FE chỉ nhận kết quả &amp; hiển thị real-time.</li>
    <li>Mọi ngưỡng cấu hình (giá, biểu phí, giới hạn SL, chu kỳ, PTTT, ưu đãi) nạp động từ QLCS / Product Hub — không hardcode FE; không gài ưu đãi nếu thực tế chưa khai báo.</li>
    <li>Mọi thay đổi điều kiện đơn (đổi chu kỳ/SL/thuộc tính, áp/huỷ ưu đãi, đổi PTTT) trigger BE re-validate giá &amp; điều kiện trước thanh toán.</li>
    <li>[Nguyên tắc đặc thù khác của hệ thống này]</li>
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
        <tr>
            <td><b>Nhóm 1 — [Tên nhóm]</b></td>
            <td>[Mô tả đặc điểm chung nhóm này]</td>
            <td>[Danh sách luồng thuộc nhóm]</td>
        </tr>
        <tr>
            <td><b>Nhóm 2 — [Tên nhóm]</b> (nếu có)</td>
            <td>[Mô tả đặc điểm chung]</td>
            <td>[Danh sách luồng]</td>
        </tr>
    </tbody>
</table>

<!-- Sơ đồ luồng nhóm 1 -->
<h4>2.1. Sơ đồ luồng [Tên nhóm 1]</h4>
<div style="text-align:center; page-break-inside:avoid; margin:10px 0; overflow:hidden;">
<img class="diagram-img" width="605" height="493" style="width:16.0cm; height:auto; display:block; margin:0 auto; border:none; padding:0; mso-width-source:userset; mso-height-source:userset;" src="[LOGO_BASE64_DIAGRAM_NHÓM1]">
</div>

<!-- Sơ đồ luồng nhóm 2 (nếu có) -->
<h4>2.2. Sơ đồ luồng [Tên nhóm 2]</h4>
<div style="text-align:center; page-break-inside:avoid; margin:10px 0; overflow:hidden;">
<img class="diagram-img" width="605" height="464" style="width:16.0cm; height:auto; display:block; margin:0 auto; border:none; padding:0; mso-width-source:userset; mso-height-source:userset;" src="[LOGO_BASE64_DIAGRAM_NHÓM2]">
</div>
<div class="note-box"><strong>Lưu ý:</strong> [Ghi chú về cách dùng sơ đồ và phần đặc thù từng luồng ở Mục C]</div>

<h3>3. Danh sách chức năng &amp; Ma trận phân quyền</h3>
<!-- Bảng danh sách chức năng / luồng -->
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
        <tr>
            <td style="text-align: center;">1</td>
            <td>[Tên luồng 1]</td>
            <td style="text-align: center;">[Loại] / [Nhóm]</td>
            <td>[Mô tả ngắn]</td>
        </tr>
        <tr>
            <td style="text-align: center;">2</td>
            <td>[Tên luồng 2]</td>
            <td style="text-align: center;">[Loại] / [Nhóm]</td>
            <td>[Mô tả ngắn]</td>
        </tr>
    </tbody>
</table>
<div style="height:18px; line-height:18px;">&nbsp;</div>
<!-- Bảng ma trận phân quyền -->
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 40%;">Chức năng / Module</th>
            <th style="width: 15%; text-align: center;">KH vãng lai</th>
            <th style="width: 15%; text-align: center;">KH đăng nhập</th>
            <th style="width: 15%; text-align: center;">Telesales/CSKH</th>
            <th style="width: 15%; text-align: center;">Admin QLCS</th>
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
        <tr>
            <td>[Cấu hình giá/biểu phí/PTTT]</td>
            <td style="text-align: center; color: red; font-weight: bold;">Không</td>
            <td style="text-align: center; color: red; font-weight: bold;">Không</td>
            <td style="text-align: center; color: red; font-weight: bold;">Không</td>
            <td style="text-align: center; color: green; font-weight: bold;">Có</td>
        </tr>
    </tbody>
</table>

<h3>4. Đặc tả giao diện dùng chung &amp; trạng thái hệ thống</h3>
<!-- Bảng mô tả các trạng thái/thành phần dùng chung trên mọi luồng -->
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
            <td><b>[Thành phần dùng chung 1]</b></td>
            <td>[Màn hình]</td>
            <td style="text-align: center;">Có / Không</td>
            <td>[Mô tả hành vi, message, CTA]</td>
        </tr>
        <tr>
            <td><b>Lỗi tải / tính giá</b></td>
            <td>[Màn hình] / Checkout</td>
            <td style="text-align: center;">Có nếu lỗi chặn</td>
            <td>Khi API lỗi/timeout, giữ KH tại màn hiện tại, bảo toàn dữ liệu đã nhập; hiển thị <span class="error-inline">"Chưa thể cập nhật thông tin. Vui lòng thử lại."</span>; CTA <b>Thử lại</b>; chặn thanh toán khi tổng tiền chưa xác thực.</td>
        </tr>
        <tr>
            <td><b>QLCS không trả PTTT</b></td>
            <td>Checkout / Thanh toán</td>
            <td style="text-align: center;">Có</td>
            <td>Hiển thị <span class="error-inline">"Hiện chưa có phương thức thanh toán khả dụng. Vui lòng thử lại hoặc liên hệ 1900 6600."</span>; disable nút đặt hàng; CTA <b>Tải lại phương thức thanh toán</b>.</td>
        </tr>
    </tbody>
</table>
<div class="note-box"><strong>Nguyên tắc chung cho trạng thái lỗi:</strong>
    <ul>
        <li>Lỗi làm sai tổng tiền, phí, PTTT hoặc consent bắt buộc phải chặn đặt hàng/thanh toán đến khi dữ liệu hợp lệ.</li>
        <li>CTA retry gọi lại đúng API đang lỗi; không xóa giỏ, không xóa dữ liệu KH chưa có xác nhận.</li>
        <li>Message hiển thị cho KH dùng copy nghiệp vụ rõ ràng; mã lỗi kỹ thuật chỉ dùng cho log &amp; CSKH.</li>
    </ul>
</div>

<!-- ============================================================ -->
<!-- C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG NGHIỆP VỤ                      -->
<!-- ============================================================ -->
<h1>C. ĐẶC TẢ CHI TIẾT CÁC LUỒNG NGHIỆP VỤ</h1>
<p>Mỗi luồng là một mục lớn tự chứa, gồm <b>4 phần</b>: <b>.1</b> Đặc tả chi tiết (quy trình từng bước); <b>.2</b> Quy tắc nghiệp vụ; <b>.3</b> Đặc tả giao diện &amp; ràng buộc trường; <b>.4</b> Edge cases &amp; Bảng mã lỗi. Các nguyên tắc vận hành chung tại Mục B áp dụng cho mọi luồng.</p>

<!-- ===== LUỒNG 1 ===== -->
<!-- h2 tự xuống trang mới do CSS page-break-before: always -->
<h2>1. [Tên Luồng 1]</h2>
<p><span class="flow-band">Loại: [SKU / SA / SKU+SA] &middot; [Giỏ lẻ / Gộp giỏ]</span> &nbsp; [Mô tả ngắn một dòng về luồng này]</p>

<h3>1.1 Đặc tả chi tiết (Quy trình từng bước)</h3>
<table class="usecase-table">
    <tr>
        <td class="label">Tác nhân</td>
        <td>[Ví dụ: Khách hàng mua [sản phẩm] trên FPT.vn]</td>
    </tr>
    <tr>
        <td class="label">Điều kiện bắt đầu</td>
        <td>[Ví dụ: KH đang ở trang PDP / giỏ hàng]</td>
    </tr>
    <tr>
        <td class="label">Luồng xử lý chính</td>
        <td>
            <b>B1:</b> [Hành động KH] &rarr; [Phản hồi hệ thống].<br>
            <b>B2:</b> [Hành động KH] &rarr; [Phản hồi hệ thống].<br>
            <b>B3:</b> [Hành động KH] &rarr; [Phản hồi hệ thống].<br>
            <b>B4:</b> Xác nhận &amp; thanh toán &rarr; BE tạo đơn SPF &rarr; Hoàn tất (mã đơn).
        </td>
    </tr>
    <tr>
        <td class="label">Điều kiện kết thúc</td>
        <td>[Ví dụ: Đơn tạo thành công, KH nhận mã đơn / mã kích hoạt]</td>
    </tr>
    <tr>
        <td class="label">Luồng thay thế / Ngoại lệ</td>
        <td>
            <b>Alt 1 — [Tên ngoại lệ]:</b> [Điều kiện xảy ra] &rarr; [Hành vi hệ thống].<br><br>
            <b>Alt 2 — [Tên ngoại lệ]:</b> [Điều kiện xảy ra] &rarr; [Hành vi hệ thống].
        </td>
    </tr>
</table>

<!-- Kịch bản đặc thù (nếu có) -->
<h4>1.1.1 Kịch bản nghiệp vụ đặc thù</h4>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 18%;">Kịch bản</th>
            <th style="width: 42%;">Mô tả</th>
            <th style="width: 40%;">Hành vi bắt buộc</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><b>Case 1 — [Tên]</b></td>
            <td>[Điều kiện và mô tả nghiệp vụ]</td>
            <td>[Hành vi hệ thống bắt buộc]</td>
        </tr>
        <tr>
            <td><b>Case 2 — [Tên]</b></td>
            <td>[Điều kiện và mô tả nghiệp vụ]</td>
            <td>[Hành vi hệ thống bắt buộc]</td>
        </tr>
    </tbody>
</table>

<h3>1.2 Quy tắc nghiệp vụ</h3>
<!-- BR viết dạng bảng 3 cột — KHÔNG dùng alert-box -->
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 14%; text-align:center;">Mã</th>
            <th style="width: 24%;">Tên quy tắc</th>
            <th style="width: 62%;">Nội dung &amp; Logic hệ thống</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td style="text-align:center;">BR-01</td>
            <td>[Tên quy tắc 1]</td>
            <td>[Mô tả chi tiết logic, điều kiện, nguồn cấu hình]</td>
        </tr>
        <tr>
            <td style="text-align:center;">BR-02</td>
            <td>[Tên quy tắc 2]</td>
            <td>[Mô tả chi tiết logic]</td>
        </tr>
        <tr>
            <td style="text-align:center;">BR-03</td>
            <td>PTTT động &amp; COD vùng cấm</td>
            <td>Danh sách PTTT do QLCS/Backend khai báo; FE render theo dữ liệu trả về. COD ẩn/disable nếu địa chỉ thuộc vùng không hỗ trợ thu hộ.</td>
        </tr>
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
        <tr>
            <td><b>[Tên phần tử / field]</b></td>
            <td>[Màn hình: PDP / Giỏ / Checkout]</td>
            <td style="text-align:center;">Có / Không</td>
            <td>[Mô tả ràng buộc, validation, phản hồi hệ thống]</td>
        </tr>
        <tr>
            <td><b>Phương thức thanh toán</b></td>
            <td>Checkout</td>
            <td style="text-align:center;">Có</td>
            <td>Danh sách động từ QLCS; COD ẩn ở vùng cấm (BR-03).</td>
        </tr>
        <tr>
            <td><b>Hoàn tất đơn hàng</b></td>
            <td>Hoàn tất</td>
            <td style="text-align:center;">&ndash;</td>
            <td>Hiển thị mã đơn, tổng tiền, PTTT, trạng thái tiếp nhận; CTA <b>Theo dõi đơn hàng</b>.</td>
        </tr>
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
            <td>ERR_[MÔ-ĐUN]_01</td>
            <td>[Tên trường hợp 1]</td>
            <td><span class="error-inline">"[Message lỗi chính xác]"</span></td>
            <td>[Hành vi UI / CTA]</td>
        </tr>
        <tr>
            <td>ERR_[MÔ-ĐUN]_02</td>
            <td>[Tên trường hợp 2]</td>
            <td><span class="error-inline">"[Message lỗi chính xác]"</span></td>
            <td>[Hành vi UI / CTA]</td>
        </tr>
        <tr>
            <td>MSG_[MÔ-ĐUN]_OK</td>
            <td>Thanh toán thành công</td>
            <td><span class="success-inline">"Thanh toán thành công! Cảm ơn quý khách đã đăng ký sử dụng dịch vụ của FPT Telecom."</span></td>
            <td>Chuyển trang Hoàn tất; hiển thị mã đơn.</td>
        </tr>
    </tbody>
</table>

<!-- ===== LUỒNG 2 (nếu có) ===== -->
<h2>2. [Tên Luồng 2]</h2>
<p><span class="flow-band">Loại: [SKU / SA] &middot; [Nhóm]</span> &nbsp; [Mô tả ngắn]</p>

<h3>2.1 Đặc tả chi tiết (Quy trình từng bước)</h3>
<!-- Lặp lại cấu trúc usecase-table như Luồng 1 -->

<h3>2.2 Quy tắc nghiệp vụ</h3>
<!-- Lặp lại cấu trúc bảng BR như Luồng 1 -->

<h3>2.3 Đặc tả giao diện &amp; ràng buộc trường</h3>
<!-- Lặp lại cấu trúc bảng giao diện như Luồng 1 -->

<h3>2.4 Edge cases &amp; Bảng mã lỗi</h3>
<!-- Lặp lại cấu trúc bảng mã lỗi như Luồng 1 -->

<!-- ============================================================ -->
<!-- D. TRƯỜNG HỢP LỖI & THÔNG BÁO HỆ THỐNG                       -->
<!-- ============================================================ -->
<h1>D. TRƯỜNG HỢP LỖI &amp; THÔNG BÁO HỆ THỐNG</h1>

<h3>1. Nguyên tắc hiển thị lỗi &amp; retry</h3>
<ul>
    <li><b>Ưu tiên thông điệp nghiệp vụ:</b> KH chỉ nhìn thấy message dễ hiểu và CTA xử lý tiếp theo; mã lỗi kỹ thuật dùng cho log, tracking và CSKH.</li>
    <li><b>Không cho thanh toán khi dữ liệu chưa hợp lệ:</b> Các lỗi tính giá, phí, PTTT, consent bắt buộc hoặc tồn kho phải disable CTA đặt hàng/thanh toán.</li>
    <li><b>Bảo toàn dữ liệu KH:</b> Khi retry, hệ thống giữ nguyên giỏ hàng, thông tin KH, voucher đã nhập; chỉ cập nhật lại phần dữ liệu từ API sau khi retry thành công.</li>
    <li><b>Retry đúng nguồn lỗi:</b> CTA <b>Thử lại</b>/<b>Áp dụng lại</b>/<b>Tải lại</b> gọi lại đúng API tương ứng và ghi nhận log thời điểm, mã lỗi, request ID nếu có.</li>
</ul>

<h3>2. Trạng thái lỗi dùng chung</h3>
<table class="data-table">
    <thead>
        <tr>
            <th style="width: 18%;">Trạng thái</th>
            <th style="width: 22%;">Điều kiện kích hoạt</th>
            <th style="width: 34%;">Message hiển thị</th>
            <th style="width: 26%;">Hành vi / CTA</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><b>Không tải được dữ liệu</b></td>
            <td>API lấy dữ liệu lỗi, timeout hoặc trả dữ liệu không hợp lệ.</td>
            <td><span class="error-inline">"Chưa thể tải thông tin. Vui lòng thử lại."</span></td>
            <td>CTA <b>Thử lại</b>; không cho tiếp tục khi chưa có dữ liệu hợp lệ.</td>
        </tr>
        <tr>
            <td><b>Không cập nhật được tổng tiền</b></td>
            <td>API tính giá/biểu phí/voucher lỗi hoặc timeout.</td>
            <td><span class="error-inline">"Chưa thể cập nhật giá và tổng tiền. Vui lòng thử lại."</span></td>
            <td>Đánh dấu tổng tiền chưa xác thực; disable CTA thanh toán; CTA <b>Thử lại</b>.</td>
        </tr>
        <tr>
            <td><b>Không có PTTT</b></td>
            <td>QLCS không trả danh sách PTTT phù hợp với giỏ/khu vực/chính sách.</td>
            <td><span class="error-inline">"Hiện chưa có phương thức thanh toán khả dụng. Vui lòng thử lại hoặc liên hệ 1900 6600."</span></td>
            <td>Disable đặt hàng/thanh toán; CTA <b>Tải lại phương thức thanh toán</b>.</td>
        </tr>
        <tr>
            <td><b>Voucher không hợp lệ</b></td>
            <td>Voucher không tồn tại, hết hạn hoặc không thỏa điều kiện giỏ.</td>
            <td><span class="error-inline">"Mã khuyến mãi không hợp lệ hoặc đã hết hạn. Vui lòng kiểm tra lại."</span></td>
            <td>Không áp dụng giảm giá; giữ mã KH đã nhập.</td>
        </tr>
        <tr>
            <td><b>[Trạng thái lỗi đặc thù]</b></td>
            <td>[Điều kiện kích hoạt]</td>
            <td><span class="error-inline">"[Message]"</span></td>
            <td>[Hành vi / CTA]</td>
        </tr>
    </tbody>
</table>

<h3>3. Bảng mã lỗi dùng chung</h3>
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
            <td>CART_EMPTY</td>
            <td>[Màn hình]</td>
            <td>Không có dòng hợp lệ.</td>
            <td><span class="error-inline">"[Tên màn hình] của bạn đang trống. Vui lòng chọn sản phẩm/dịch vụ để tiếp tục."</span></td>
            <td>Tiếp tục mua sắm</td>
        </tr>
        <tr>
            <td>PRICE_CALC_FAILED</td>
            <td>[Màn hình] / Checkout</td>
            <td>API tính giá, phí hoặc tổng tiền trả lỗi.</td>
            <td><span class="error-inline">"Chưa thể cập nhật giá và tổng tiền. Vui lòng thử lại."</span></td>
            <td>Thử lại; chặn thanh toán</td>
        </tr>
        <tr>
            <td>VOUCHER_TIMEOUT</td>
            <td>[Màn hình] / Checkout</td>
            <td>API kiểm tra voucher timeout.</td>
            <td><span class="error-inline">"Chưa thể kiểm tra mã khuyến mãi. Vui lòng thử lại sau ít phút."</span></td>
            <td>Áp dụng lại</td>
        </tr>
        <tr>
            <td>PAYMENT_METHOD_EMPTY</td>
            <td>Checkout / Thanh toán</td>
            <td>QLCS không trả PTTT khả dụng.</td>
            <td><span class="error-inline">"Hiện chưa có phương thức thanh toán khả dụng. Vui lòng thử lại hoặc liên hệ 1900 6600."</span></td>
            <td>Tải lại PTTT; chặn đặt hàng</td>
        </tr>
        <tr>
            <td>API_SESSION_EXPIRED</td>
            <td>[Màn hình] / Checkout</td>
            <td>Phiên hết hạn hoặc token không hợp lệ.</td>
            <td><span class="error-inline">"Phiên làm việc đã hết hạn. Vui lòng tải lại để tiếp tục."</span></td>
            <td>Tải lại</td>
        </tr>
        <tr>
            <td>CONSENT_REQUIRED</td>
            <td>Nhập thông tin KH / Checkout</td>
            <td>KH chưa xác nhận mục đích xử lý dữ liệu cá nhân bắt buộc.</td>
            <td><span class="error-inline">"Vui lòng xác nhận đồng ý xử lý dữ liệu cá nhân để tiếp tục."</span></td>
            <td>Highlight khối consent; chặn submit</td>
        </tr>
        <tr>
            <td>ERR_[MÔ-ĐUN]_XX</td>
            <td>[Màn hình]</td>
            <td>[Điều kiện đặc thù của hệ thống]</td>
            <td><span class="error-inline">"[Message lỗi]"</span></td>
            <td>[Hành động]</td>
        </tr>
    </tbody>
</table>

<!-- ============================================================ -->
<!-- E. YÊU CẦU PHI CHỨC NĂNG                                     -->
<!-- ============================================================ -->
<h1>E. YÊU CẦU PHI CHỨC NĂNG</h1>

<h3>1. Hiệu năng hệ thống (Performance)</h3>
<ul>
    <li><b>Tốc độ xử lý tính toán:</b> BE nhận dữ liệu, validate &amp; phản hồi kết quả cho FE không quá <b>0.5 giây</b> trong điều kiện mạng bình thường.</li>
    <li><b>Đồng bộ real-time:</b> Trạng thái [đối tượng] cập nhật ngay khi giao dịch hoàn tất, tránh dùng lại dữ liệu cũ.</li>
    <li><b>Tải đồng thời:</b> Hệ thống đáp ứng tối thiểu <b>1.000</b> giao dịch đồng thời không nghẽn.</li>
</ul>

<h3>2. Bảo mật &amp; An toàn thông tin (Security)</h3>
<ul>
    <li><b>Mã hóa:</b> Mọi dữ liệu truyền tải trong luồng thanh toán mã hóa qua HTTPS (TLS 1.3).</li>
    <li><b>Che dấu dữ liệu nhạy cảm:</b> SĐT &amp; mã hợp đồng hiển thị masking (VD: 098***1234); thông tin thẻ không lưu tại DB, ủy quyền cổng thanh toán PCI-DSS.</li>
    <li><b>Phân quyền:</b> Cấu hình giá/biểu phí/PTTT/ưu đãi chỉ Admin QLCS; KH không truy cập.</li>
    <li><b>Ghi nhận consent:</b> Lưu phiên bản chính sách, mã mục đích, thời điểm, kênh, trạng thái đồng ý và định danh phiên/đơn hàng; nội dung chính sách lấy từ cấu hình, không hardcode FE.</li>
</ul>

<h3>3. Trải nghiệm người dùng &amp; Mobile responsive (UI/UX)</h3>
<ul>
    <li><b>Responsive:</b> Hiển thị hoàn hảo trên Desktop &amp; Mobile; nút/popup/stepper thao tác tốt bằng ngón tay.</li>
    <li><b>Thông báo cụ thể:</b> Mọi lỗi nêu rõ điều kiện không đáp ứng, không dùng message generic; KH biết cần làm gì để tiếp tục.</li>
    <li><b>Cấu hình động:</b> Giá, chu kỳ, ưu đãi, PTTT, text điều khoản cấu hình từ Product Hub/QLCS — không hardcode FE.</li>
    <li><b>Phản hồi tức thì:</b> Kiểm tra phía client (định dạng SĐT/email, chọn dòng, tính tạm tính) xử lý real-time, không chờ submit.</li>
</ul>

<!-- ============================================================ -->
<!-- F. PHỤ LỤC & TÀI LIỆU THAM KHẢO                             -->
<!-- ============================================================ -->
<h1>F. PHỤ LỤC &amp; TÀI LIỆU THAM KHẢO</h1>
<ul>
    <li>Taxonomy sản phẩm: [Mô tả ngắn các loại sản phẩm/dịch vụ trong phạm vi tài liệu]</li>
    <li>Tài liệu thiết kế UI/UX (Figma): [Chèn link Figma tại đây]</li>
    <li>Sơ đồ BPMN: diagrams/[tên_flow]_bpmn.svg (generator: diagrams/gen_[tên]_bpmn.py)</li>
    <li>URD liên quan: [Danh sách các URD khác cùng hệ thống]</li>
    <li>Tài liệu đặc tả API tích hợp (SPF / CRM / Payment / Product Hub): [Chèn link]</li>
    <li>Quy ước mã: BR bắt đầu từ BR-01, BR-02... (reset mỗi bảng nghiệp vụ mới, không thêm tiền tố); mã lỗi ERR_{LUỒNG}_{NN}; thông điệp thành công MSG_{LUỒNG}_OK</li>
</ul>

<!-- ============================================================ -->
<!-- FOOTER ĐÁNH SỐ TRANG (MS WORD)                               -->
<!-- ============================================================ -->
<div style='mso-element:footer' id="f1">
    <p class="MsoFooter" align="center" style="text-align:center; font-family:'Times New Roman', serif; font-size:9pt; color:#666666;">
        Trang <!--[if supportFields]><span style='mso-element:field-begin'></span><span style='mso-spacerun:yes'> </span>PAGE <span style='mso-element:field-separator'></span><![endif]--><span>1</span><!--[if supportFields]><span style='mso-element:field-end'></span><![endif]--> / <!--[if supportFields]><span style='mso-element:field-begin'></span><span style='mso-spacerun:yes'> </span>NUMPAGES <span style='mso-element:field-separator'></span><![endif]--><span>1</span><!--[if supportFields]><span style='mso-element:field-end'></span><![endif]-->&nbsp;&nbsp;|&nbsp;&nbsp;FPT-URD-[MODULE]-[SỐ]-01 &middot; [VERSION]
    </p>
</div>

</div><!-- /Section1 -->

</body>
</html>
```

---

## PHẦN 2 — CHECKLIST TRƯỚC KHI SUBMIT URD

### ✅ Trang bìa
- [ ] **Bảng 1** — Logo FPT (ô trái, `width:120px`, `table-layout:fixed`) | Tiêu đề "FPT.VN URD – USER REQUIREMENTS DOCUMENT" (ô phải, in hoa)
- [ ] Row 2 của Bảng 1: Mã hiệu · Phiên bản · Ngày inline
- [ ] Logo nhúng **base64 Data URI**, `width="110" height="39"` (px, không dùng cm)
- [ ] **Bảng 2** — Revision History: tiêu đề màu `#1f4e78`, đường kẻ ngang `#1f4e78`, chú thích `[A]/[U]/[D]`, bảng 6 cột (Date · Version · Author · Reviewer · Approver · Change Description), header nền `#dae3f3`
- [ ] ⚠️ **Phiên bản ở Bảng 1 = phiên bản mới nhất trong Bảng 2** (đồng bộ)
- [ ] Cách 2 bảng **2cm** (`margin-top:2cm` trên div bọc Bảng 2)
- [ ] Kết thúc trang bìa bằng `<div style="page-break-before: always;">&nbsp;</div>` (class `toc-title` tự xử lý)

### ✅ Đánh số trang (MS Word)
- [ ] Toàn bộ thân tài liệu bọc trong `<div class="Section1">`
- [ ] `@page Section1 { mso-footer: f1; }` + `<div id="f1" style="mso-element:footer">` với field `PAGE`/`NUMPAGES`
- [ ] Footer: "Trang X / Y | Mã hiệu · Version"

### ✅ Page Break
- [ ] MỤC LỤC có `class="toc-title"` (đã tích hợp `page-break-before: always`)
- [ ] Mỗi `<h1>` (A, B, C, D, E, F) xuống trang mới (CSS đã có `page-break-before: always`)
- [ ] Mỗi `<h2>` (luồng trong mục C) xuống trang mới (CSS đã có `page-break-before: always`)

### ✅ Mục lục (TOC)
- [ ] **Điền số trang thực** vào ký tự `X` sau khi render bằng Word — KHÔNG để "X"/"—"
- [ ] Số trang khớp với các đầu mục đã page-break
- [ ] Level 1 bold sát lề, level 2 thụt 0.75cm, level 3 thụt 1.5cm; tab stop phải 16.8cm

### ✅ Sơ đồ BPMN
- [ ] Chuẩn BPMN: swimlane/pool theo tác nhân (KH / FE / BE & Tích hợp)
- [ ] Start Event = vòng tròn mảnh; End Event = vòng tròn đậm; Task = chữ nhật bo góc; Exclusive Gateway = hình thoi **×**; Text Annotation = khối nét đứt; Sequence Flow liền; luồng quay lui nét đứt
- [ ] `<img>` phải có `width="[PX_W]" height="[PX_H]"` (px thực của PNG) + inline style `width:16.0cm; height:auto; border:none; padding:0; mso-width-source:userset; mso-height-source:userset;`
- [ ] KHÔNG có `border`, `padding`, `alt` trên ảnh sơ đồ; KHÔNG dùng class `diagram-img` cũ có border
- [ ] Bọc trong `<div style="text-align:center; page-break-inside:avoid; margin:10px 0; overflow:hidden;">`
- [ ] ⚠️ KHÔNG đặt text/bullet TRƯỚC `<img>`; ghi chú "cách đọc" + nguyên tắc vận hành đặt SAU ảnh
- [ ] Nguồn SVG lưu tại `diagrams/[tên_flow]_bpmn.svg`; PNG nhúng base64

### ✅ Mục C — Cấu trúc luồng
- [ ] Mỗi luồng là một `<h2>` (tự xuống trang mới)
- [ ] Ngay dưới `<h2>` có `<p><span class="flow-band">Loại: ... · Nhóm: ...</span> &nbsp; [Mô tả]</p>`
- [ ] Mỗi luồng có đủ **4 phần**: x.1 Đặc tả chi tiết · x.2 Quy tắc nghiệp vụ · x.3 Đặc tả giao diện · x.4 Edge cases & Mã lỗi
- [ ] Góc nhìn **Customer Journey** — KH làm gì, KH thấy gì
- [ ] Pre-conditions, Luồng chính (B1, B2...), Post-conditions, Luồng thay thế (Alt 1, Alt 2...)
- [ ] Có kịch bản đặc thù (`h4`) nếu luồng có nhiều case phức tạp

### ✅ Business Rules
- [ ] BR viết dạng **bảng 3 cột** (Mã | Tên quy tắc | Nội dung) — KHÔNG dùng `alert-box`
- [ ] Mã BR chuẩn Global Rule 23: `BR-01`, `BR-02`... (không thêm tiền tố, bắt đầu lại từ `BR-01` cho mỗi bảng quy tắc nghiệp vụ của tính năng mới)
- [ ] Cập nhật mọi cross-reference khi thêm/xóa rule

### ✅ Edge Cases & Mã lỗi
- [ ] Bảng mã lỗi 4 cột: Mã lỗi | Trường hợp | Message hiển thị | Hành vi hệ thống
- [ ] Message lỗi dùng `<span class="error-inline">"..."</span>` — màu đỏ `#c00000`, italic, bold
- [ ] Message thành công dùng `<span class="success-inline">"..."</span>` — màu xanh lá `#385723`
- [ ] Quy ước mã: `ERR_{LUỒNG}_{NN}` cho lỗi; `MSG_{LUỒNG}_OK` cho thành công
- [ ] Mục D có bảng mã lỗi **dùng chung** (5 cột: Mã | Màn hình | Điều kiện | Message | Hành động)

### ✅ Bảng B.3 — Phân quyền
- [ ] Bảng chức năng: 4 cột (STT | Luồng/Chức năng | Loại/Nhóm | Mô tả)
- [ ] Bảng phân quyền: cột role gồm KH vãng lai / KH đăng nhập / Telesales-CSKH / Admin QLCS
- [ ] Cách nhau bằng `<div style="height:18px; line-height:18px;">&nbsp;</div>`

### ✅ Bảng B.4 — Giao diện dùng chung
- [ ] 4 cột: Thành phần/Trạng thái | Màn hình áp dụng | Bắt buộc | Yêu cầu hiển thị & hành vi
- [ ] Bao gồm các trạng thái lỗi hệ thống dùng chung (load fail, tính giá fail, PTTT empty, consent)

### ✅ Revision History & Mã hiệu
- [ ] Version Bảng 1 = version mới nhất trong Bảng 2
- [ ] Cập nhật ngày + tác giả + mô tả thay đổi sau mỗi lần sửa
- [ ] Mã hiệu format: `FPT-URD-[MODULE]-[SỐ]-01`

---

## PHẦN 3 — LỆNH LẤY BASE64 LOGO

```bash
python3 -c "
import base64
with open('docs/images/logoftel.png', 'rb') as f:
    b64 = base64.b64encode(f.read()).decode()
print('data:image/png;base64,' + b64)
"
```

> Copy toàn bộ chuỗi output (bắt đầu bằng `data:image/png;base64,...`) vào `src` của thẻ `<img>` logo trang bìa.

---

## PHẦN 4 — CHUẨN CANH CHỈNH CỘT BẢNG (% WIDTH)

> **Nguyên tắc cốt lõi:** Cột **mô tả chi tiết / logic** luôn chiếm tỷ lệ lớn nhất. Dùng `%` thay `px` cứng. Tổng cột = 100%.

### Bảng tỷ lệ chuẩn theo từng loại

#### 1. Revision History (6 cột)
```html
<th style="width:90px;">Date</th>
<th style="width:75px;">Version</th>
<th style="width:110px;">Author</th>
<th style="width:110px;">Reviewer</th>
<th style="width:110px;">Approver</th>
<th>Change Description</th>   <!-- chiếm phần còn lại -->
```

#### 2. Thông tin chung / AS-IS vs TO-BE (3 cột)
```html
<th style="width: 5%; text-align:center">STT</th>
<th style="width: 22%;">Hạng mục</th>
<th style="width: 73%;">Mô tả chi tiết</th>   <!-- ★ LỚN NHẤT -->
```

#### 3. Thuật ngữ / Định nghĩa (4 cột)
```html
<th style="width: 5%; text-align:center">STT</th>
<th style="width: 14%;">Thuật ngữ</th>
<th style="width: 26%;">Tên đầy đủ</th>
<th style="width: 55%;">Mô tả ý nghĩa</th>   <!-- ★ LỚN NHẤT -->
```

#### 4. Danh sách chức năng / Luồng (4 cột)
```html
<th style="width: 5%; text-align:center">STT</th>
<th style="width: 33%;">Luồng / Chức năng</th>
<th style="width: 14%; text-align:center">Loại / Nhóm</th>
<th style="width: 48%;">Mô tả tóm tắt</th>   <!-- ★ LỚN NHẤT -->
```

#### 5. Ma trận phân quyền (5 cột)
```html
<th style="width: 40%;">Chức năng / Module</th>   <!-- ★ LỚN NHẤT -->
<th style="width: 15%; text-align:center">KH vãng lai</th>
<th style="width: 15%; text-align:center">KH đăng nhập</th>
<th style="width: 15%; text-align:center">Telesales/CSKH</th>
<th style="width: 15%; text-align:center">Admin QLCS</th>
```

#### 6. Giao diện dùng chung B.4 (4 cột)
```html
<th style="width: 18%;">Thành phần / Trạng thái</th>
<th style="width: 16%;">Màn hình áp dụng</th>
<th style="width: 12%; text-align:center">Bắt buộc</th>
<th style="width: 54%;">Yêu cầu hiển thị &amp; hành vi</th>   <!-- ★ LỚN NHẤT -->
```

#### 7. Business Rules — bảng 3 cột (KHÔNG alert-box)
```html
<th style="width: 14%; text-align:center">Mã</th>
<th style="width: 24%;">Tên quy tắc</th>
<th style="width: 62%;">Nội dung &amp; Logic hệ thống</th>   <!-- ★ LỚN NHẤT -->
```

#### 8. Đặc tả giao diện — 4 cột
```html
<th style="width: 20%;">Phần tử</th>
<th style="width: 16%;">Màn hình</th>
<th style="width: 8%; text-align:center">Bắt buộc</th>
<th style="width: 56%;">Ràng buộc &amp; hành vi</th>   <!-- ★ LỚN NHẤT -->
```

#### 9. Edge cases — bảng mã lỗi 4 cột
```html
<th style="width: 16%;">Mã lỗi</th>
<th style="width: 26%;">Trường hợp</th>
<th style="width: 36%;">Message hiển thị</th>   <!-- ★ LỚN NHẤT -->
<th style="width: 22%;">Hành vi hệ thống</th>
```

#### 10. Bảng mã lỗi dùng chung D.3 — 5 cột
```html
<th style="width: 15%;">Mã lỗi</th>
<th style="width: 18%;">Màn hình</th>
<th style="width: 25%;">Điều kiện</th>
<th style="width: 28%;">Message thông báo</th>   <!-- ★ LỚN NHẤT -->
<th style="width: 14%;">Hành động</th>
```

#### 11. Kịch bản đặc thù — 3 cột
```html
<th style="width: 18%;">Kịch bản</th>
<th style="width: 42%;">Mô tả</th>
<th style="width: 40%;">Hành vi bắt buộc</th>
```

### Quy tắc chung
| Loại cột | Tỷ lệ gợi ý |
|---|---|
| ID / STT / Mã lỗi | 5–16% |
| Cột cờ (Bắt buộc, Loại) | 8–14% |
| Tên ngắn / Nhãn | 14–26% |
| Mô tả vừa | 20–33% |
| **Mô tả chi tiết / Logic / Message** | **40–73%** |

---

## PHẦN 5 — TẠO SƠ ĐỒ BPMN & NHÚNG VÀO URD

### Quy ước ký hiệu BPMN bắt buộc
| Thành phần | Ký hiệu | Ghi chú |
|---|---|---|
| Start Event | Vòng tròn **mảnh** (xanh) | Điểm bắt đầu |
| End Event | Vòng tròn **đậm** (đỏ) | Mỗi kết cục một end riêng |
| Task / Activity | Chữ nhật **bo góc** | Một hành động |
| Exclusive Gateway | Hình **thoi** gắn ký hiệu **×** | Rẽ nhánh loại trừ (Yes/No) |
| Text Annotation | Khối **nét đứt** | Gắn mã `BR-xx` cạnh bước liên quan |
| Sequence Flow | Mũi tên **liền** | Luồng tuần tự |
| Back / Retry flow | Mũi tên **nét đứt** | Quay về điều chỉnh / thử lại |
| Pool / Lane | Băng dọc có tiêu đề | 1 lane / tác nhân: KH · FE · BE & Tích hợp |

### Quy trình 4 bước
```bash
# 1) Viết generator Python sinh SVG swimlane dọc: mỗi node gán (lane, row, kind, label).
python3 diagrams/gen_[tên]_bpmn.py          # -> diagrams/[tên]_bpmn.svg

# 2) Convert SVG -> PNG (cần: brew install librsvg)
#    -w 1600: chiều rộng 1600px — sắc nét khi Word in A4 (~250 DPI), file nhỏ hơn -z 2
rsvg-convert -w 1600 diagrams/[tên]_bpmn.svg -o diagrams/[tên]_bpmn.png

# 3) Lấy kích thước thực của PNG để điền vào width/height HTML attribute
python3 -c "
import struct
with open('diagrams/[tên]_bpmn.png','rb') as f:
    f.read(8); f.read(4); f.read(4)
    w = struct.unpack('>I', f.read(4))[0]
    h = struct.unpack('>I', f.read(4))[0]
# Quy đổi sang px hiển thị 16cm tại 96dpi (= 605px)
dw = 605; dh = round(605 * h / w)
print(f'PNG native: {w}x{h}  →  HTML attr: width={dw} height={dh}')
"

# 4) Nhúng base64 vào URD và cập nhật width/height đúng với từng ảnh
python3 - <<'PY'
import re, base64, struct

def get_dims(path):
    with open(path,'rb') as f:
        f.read(8); f.read(4); f.read(4)
        w = struct.unpack('>I',f.read(4))[0]
        h = struct.unpack('>I',f.read(4))[0]
    return w, h

def b64img(path):
    return 'data:image/png;base64,' + base64.b64encode(open(path,'rb').read()).decode()

p = 'thuyttdoc/[urd_file].doc'
html = open(p, encoding='utf-8').read()

# Danh sách ảnh theo thứ tự xuất hiện trong file
diagrams = [
    'diagrams/[tên_overview]_bpmn.png',   # B.1 — tổng quan
    'diagrams/[tên_nhom1]_bpmn.png',      # B.2.1 — nhóm 1
    'diagrams/[tên_nhom2]_bpmn.png',      # B.2.2 — nhóm 2 (nếu có)
]

lines = html.split('\n')
img_indices = [i for i,l in enumerate(lines) if re.match(r'\s*<img class="diagram-img"', l)]
assert len(img_indices) == len(diagrams), f"Số ảnh không khớp: {len(img_indices)} vs {len(diagrams)}"

for idx, (line_num, path) in enumerate(zip(img_indices, diagrams)):
    w, h = get_dims(path)
    dw, dh = 605, round(605 * h / w)
    new_img = (
        f'<img class="diagram-img" '
        f'width="{dw}" height="{dh}" '
        f'style="width:16.0cm; height:auto; display:block; margin:0 auto; '
        f'border:none; padding:0; mso-width-source:userset; mso-height-source:userset;" '
        f'src="{b64img(path)}">'
    )
    lines[line_num] = new_img
    print(f"[{idx+1}] {path}: {w}x{h} → {dw}x{dh}")

open(p, 'w', encoding='utf-8').write('\n'.join(lines))
print('Done')
PY

# 5) Verify: render .doc -> PDF, kiểm tra sơ đồ
# macOS: /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
#   --headless=new --disable-gpu --print-to-pdf=out.pdf "file://$PWD/thuyttdoc/[urd_file].doc"
```

### Nhúng img chuẩn (lấy W×H px từ rsvg-convert để điền vào width/height)
```html
<div style="text-align:center; page-break-inside:avoid; margin:10px 0; overflow:hidden;">
<img class="diagram-img" width="605" height="493" style="width:16.0cm; height:auto; display:block; margin:0 auto; border:none; padding:0; mso-width-source:userset; mso-height-source:userset;" src="data:image/png;base64,...">
</div>
```
> `width` và `height` (px) điền theo kích thước thực của PNG xuất ra (dùng `file diagrams/[tên].png` hoặc Python `PIL`). `mso-width-source:userset; mso-height-source:userset;` bắt buộc để Word không tự scale sai tỷ lệ khi in A4. KHÔNG dùng `alt` trên ảnh sơ đồ.

### Script lấy kích thước PNG (điền vào width/height px)
```bash
# Cách 1: dùng Python Pillow
python3 -c "from PIL import Image; im=Image.open('diagrams/[tên].png'); print(im.size)"
# Output: (605, 493)

# Cách 2: dùng file command
file diagrams/[tên].png
# Output: PNG image data, 605 x 493, ...
```

### Lưu ý quan trọng
- **File `.doc` (HTML-based)** — tool đọc nhầm binary do dòng quá dài. Chỉnh sửa bằng **Python split('\n') + join**, KHÔNG dùng `re.sub` trên toàn chuỗi (chuỗi base64 có thể chứa `class=`, `src=` ngẫu nhiên → replace sai vị trí).
- **`width/height` px** điền theo kích thước thực PNG (`struct.unpack` hoặc PIL). Sai giá trị → Word scale lệch tỷ lệ khi in.
- **`mso-width-source:userset`** bắt buộc để Word ưu tiên `width:16.0cm` thay vì tính lại từ pixel.
- **`rsvg-convert -w 1600`** thay vì `-z 2` — xuất đúng 1600px bất kể SVG gốc bao nhiêu px; sắc nét ~250 DPI khi in A4, file nhỏ hơn.
- **Lề trái/phải** (`LEFT_PAD`/`RIGHT_PAD` ≥ 250px) để Text Annotation không tràn canvas.
- **Tiêu đề** ở đỉnh (`y=34`), **legend** ở đáy (`y=H-15`) — không đè lên lane.

---

## PHẦN 6 — PYTHON GENERATOR TEMPLATE CHUẨN BPMN (FPT)

> **Nguồn gốc**: Chuẩn hoá từ `diagrams/gen_cart_bpmn.py` (URD Giỏ hàng & Checkout đa sản phẩm — đã kiểm chứng thực tế).
> Copy file này vào `diagrams/gen_[tên]_bpmn.py`, thay các `[PLACEHOLDER]`, chạy `python3 diagrams/gen_[tên]_bpmn.py`.

```python
# -*- coding: utf-8 -*-
"""Sinh sơ đồ BPMN swimlane dọc cho URD [TÊN MODULE] — FPT Telecom."""

ESC = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# ============================================================
# CẤU HÌNH LAYOUT — điều chỉnh khi cần thêm/bớt lane hoặc node
# ============================================================
LEFT_PAD  = 290   # px lề trái (chứa back-edge + Text Annotation bên trái)
RIGHT_PAD = 290   # px lề phải (chứa Text Annotation bên phải)
LANE_W    = 460   # px chiều rộng mỗi lane
LANE_X    = {0: LEFT_PAD, 1: LEFT_PAD + LANE_W, 2: LEFT_PAD + 2 * LANE_W}

# Tên lane, màu viền, màu nền — thay theo tác nhân của luồng
LANES = [
    ("[LANE 0 — VD: KHÁCH HÀNG (CUSTOMER)]",              LANE_X[0], LANE_W, "#1f4e78", "#eef3fb"),
    ("[LANE 1 — VD: WEBSITE FPT.VN (FRONTEND)]",          LANE_X[1], LANE_W, "#2e75b6", "#eef7fd"),
    ("[LANE 2 — VD: BACKEND & TÍCH HỢP (SPF · CRM · Payment · Product Hub)]",
                                                           LANE_X[2], LANE_W, "#7030a0", "#f6f0fb"),
]
LANE_COLOR = {0: "#1f4e78", 1: "#2e75b6", 2: "#7030a0"}  # màu viền node khớp với lane

HEADER_H = 46    # chiều cao header lane
ROW_H    = 94    # khoảng cách dọc mỗi hàng node (tăng nếu label nhiều dòng)
TOP      = 84    # khoảng cách từ đỉnh SVG đến top lane (chứa tiêu đề)
BOXW     = 270   # chiều rộng Task box (lane "c")
BOXH     = 62    # chiều cao Task box
NARROW   = 206   # chiều rộng Task box khi vị trí "l" hoặc "r" (2 nhánh song song)


def lane_cx(l, half="c"):
    """Tâm ngang: 'c'=giữa lane, 'l'=28% từ trái, 'r'=72% từ trái."""
    x = LANE_X[l]
    return x + LANE_W / 2 if half == "c" else (x + LANE_W * 0.28 if half == "l" else x + LANE_W * 0.72)


def row_y(r):
    """Tâm dọc của hàng r (0-based)."""
    return TOP + HEADER_H + r * ROW_H + ROW_H / 2


# ============================================================
# HÀM BUILD — sinh SVG cho 1 sơ đồ
# Gọi nhiều lần để sinh nhiều sơ đồ từ 1 file
# ============================================================
def build(title, N, E, BACK, ANNOT, nrows, outfile):
    """
    title   : str  — tiêu đề hiển thị trên đỉnh sơ đồ
    N       : dict — node definitions {id: (lane, row, half, kind, label)}
                     lane: 0/1/2  |  row: 0-based int  |  half: 'c'/'l'/'r'
                     kind: 'start' | 'end' | 'task' | 'gw'
                     label: str, dùng '\n' để xuống dòng
    E       : list — sequence flows [(from_id, to_id, label, dashed)]
                     dashed=0 → liền; dashed=1 → nét đứt
    BACK    : list — luồng quay lui nét đứt [(from_id, to_id, label)]
                     vẽ đi vòng ngoài bên trái lane 0
    ANNOT   : list — text annotation [(text, anchor_node_id, side)]
                     side: 'r' (phải lane) hoặc 'l' (trái lane)
                     text: dùng '\n' xuống dòng; gắn mã BR-nn
    nrows   : int  — số hàng tổng cộng (= max row trong N + 1)
    outfile : str  — đường dẫn SVG xuất ra
    """
    def npos(nid):
        l, r, half, kind, label = N[nid][:5]
        return lane_cx(l, half), row_y(r), kind, label, l

    W = LANE_X[2] + LANE_W + RIGHT_PAD
    H = TOP + HEADER_H + nrows * ROW_H + 56
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}" font-family="Arial, sans-serif">']
    out.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')
    out.append(f'<text x="{W/2}" y="34" font-size="20" font-weight="bold" '
               f'fill="#1f4e78" text-anchor="middle">{ESC(title)}</text>')
    out.append('<defs><marker id="arr" markerWidth="9" markerHeight="9" refX="7" refY="3" '
               'orient="auto" markerUnits="strokeWidth">'
               '<path d="M0,0 L7,3 L0,6 Z" fill="#444"/></marker></defs>')

    # --- Vẽ lanes ---
    laneTop, laneBot = TOP, H - 22
    for name, x, w, c, fill in LANES:
        out.append(f'<rect x="{x}" y="{laneTop}" width="{w}" height="{laneBot-laneTop}" '
                   f'fill="{fill}" stroke="{c}" stroke-width="1.4"/>')
        out.append(f'<rect x="{x}" y="{laneTop}" width="{w}" height="{HEADER_H}" fill="{c}"/>')
        out.append(f'<text x="{x+w/2}" y="{laneTop+HEADER_H/2+5}" font-size="12.5" '
                   f'font-weight="bold" fill="#ffffff" text-anchor="middle">{ESC(name)}</text>')

    def tspans(label, cx, cy, fs=10, fill="#000", weight="normal"):
        lines = label.split("\n")
        y0 = cy - (len(lines) - 1) * fs * 0.62
        s = f'<text x="{cx}" y="{y0+fs*0.35}" font-size="{fs}" fill="{fill}" ' \
            f'font-weight="{weight}" text-anchor="middle">'
        for j, ln in enumerate(lines):
            s += f'<tspan x="{cx}" dy="{0 if j==0 else fs*1.24}">{ESC(ln)}</tspan>'
        return s + '</text>'

    def anchor(nid, where):
        cx, cy, kind, label, l = npos(nid)
        if kind == "gw":       h = w = 70
        elif kind in ("start","end"): h = w = 52
        else: h = BOXH; w = NARROW if N[nid][2] != "c" else BOXW
        if where == "b": return cx, cy + h / 2
        if where == "t": return cx, cy - h / 2
        if where == "l": return cx - w / 2, cy
        if where == "r": return cx + w / 2, cy

    # --- Sequence Flow (vẽ trước, nằm dưới node) ---
    def draw_edge(a, b, label, dashed):
        ax, ay = anchor(a, "b"); bx, by = anchor(b, "t")
        dash = ' stroke-dasharray="6,4"' if dashed else ''
        if abs(ax - bx) < 2:
            d = f'M{ax},{ay} L{bx},{by}'; lx, ly = ax + 8, (ay + by) / 2
        else:
            midy = ay + (by - ay) * 0.5
            d = f'M{ax},{ay} L{ax},{midy} L{bx},{midy} L{bx},{by}'
            lx, ly = (ax + bx) / 2, midy - 5
        out.append(f'<path d="{d}" fill="none" stroke="#444" stroke-width="1.5"'
                   f'{dash} marker-end="url(#arr)"/>')
        if label:
            wlbl = len(label) * 6.2 + 8
            out.append(f'<rect x="{lx-wlbl/2}" y="{ly-9}" width="{wlbl}" height="15" '
                       f'fill="#ffffff" opacity="0.92"/>')
            out.append(f'<text x="{lx}" y="{ly+3}" font-size="9.5" fill="#333" '
                       f'text-anchor="middle">{ESC(label)}</text>')

    for a, b, lbl, dsh in E:
        draw_edge(a, b, lbl, dsh)

    # --- Back / Retry flow (đi vòng ngoài bên trái) ---
    def draw_back(a, b, label, xx):
        ax, ay = anchor(a, "l"); bx, by = anchor(b, "l")
        d = f'M{ax},{ay} L{xx},{ay} L{xx},{by} L{bx},{by}'
        out.append(f'<path d="{d}" fill="none" stroke="#c62828" stroke-width="1.4" '
                   f'stroke-dasharray="6,4" marker-end="url(#arr)"/>')
        out.append(f'<text x="{xx+4}" y="{(ay+by)/2}" font-size="9.5" fill="#c62828" '
                   f'text-anchor="start" '
                   f'transform="rotate(-90 {xx+4} {(ay+by)/2})">{ESC(label)}</text>')

    for i, (a, b, lbl) in enumerate(BACK):
        # Mũi tên đầu tiên đi sâu ra ngoài hơn; các mũi tên sau gần lane hơn
        xx = LEFT_PAD - 250 if i == 0 else LANE_X[1] - 24
        draw_back(a, b, lbl, xx)

    # --- Text Annotation (Business Rule) ---
    def draw_annot(text, nid, side):
        cx, cy, kind, label, l = npos(nid)
        bw, bh = 252, 50
        if side == "r":
            ax = LANE_X[l] + LANE_W; bxs = ax + 18; endx = bxs
        else:
            ax = LANE_X[l]; bxs = ax - 18 - bw; endx = bxs + bw
        by = cy - bh / 2
        out.append(f'<path d="M{ax},{cy} L{endx},{cy}" stroke="#bf8f00" '
                   f'stroke-width="1.1" stroke-dasharray="3,3"/>')
        out.append(f'<rect x="{bxs}" y="{by}" width="{bw}" height="{bh}" '
                   f'fill="#fffaf0" stroke="#bf8f00" stroke-width="1.1" '
                   f'stroke-dasharray="5,3" rx="3"/>')
        out.append(tspans(text, bxs + bw / 2, cy, fs=8.2, fill="#7a5b00"))

    for t, nid, side in ANNOT:
        draw_annot(t, nid, side)

    # --- Vẽ nodes (trên cùng) ---
    for nid in N:
        cx, cy, kind, label, l = npos(nid)
        col = LANE_COLOR[l]
        if kind == "start":
            out.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#e8f5e9" '
                       f'stroke="#2e7d32" stroke-width="2"/>')
            out.append(tspans(label, cx, cy, fs=9, fill="#1b5e20", weight="bold"))
        elif kind == "end":
            out.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#ffebee" '
                       f'stroke="#c62828" stroke-width="3.4"/>')
            out.append(tspans(label, cx, cy, fs=8.5, fill="#b71c1c", weight="bold"))
        elif kind == "gw":
            r = 35
            out.append(f'<polygon points="{cx},{cy-r} {cx+r},{cy} {cx},{cy+r} {cx-r},{cy}" '
                       f'fill="#fff2cc" stroke="#bf8f00" stroke-width="1.8"/>')
            out.append(f'<text x="{cx}" y="{cy-r-6}" font-size="15" font-weight="bold" '
                       f'fill="#bf8f00" text-anchor="middle">\xd7</text>')
            out.append(tspans(label, cx, cy, fs=8.8, fill="#5b4500", weight="bold"))
        else:  # task
            w = NARROW if N[nid][2] != "c" else BOXW
            out.append(f'<rect x="{cx-w/2}" y="{cy-BOXH/2}" width="{w}" height="{BOXH}" '
                       f'rx="9" fill="#ffffff" stroke="{col}" stroke-width="1.7"/>')
            out.append(tspans(label, cx, cy, fs=9.6, fill="#1a1a1a"))

    # --- Legend ---
    out.append(f'<text x="{W/2}" y="{H-15}" font-size="11" fill="#555" text-anchor="middle">'
               'K\xed hiệu BPMN: ◯ Start Event ◉ End Event'
               ' ▭ Task ◇\xd7 Exclusive Gateway'
               ' ╌╌ Text Annotation —▸ Sequence Flow'
               ' ╌▸ Luồng quay lại</text>')

    out.append('</svg>')
    open(outfile, "w", encoding="utf-8").write("\n".join(out))
    print("OK", outfile, W, "x", H)


# ============================================================
# KHAI BÁO CÁC SƠ ĐỒ — mỗi sơ đồ 1 khối N / E / BACK / ANNOT
# ============================================================

# ----- SƠ ĐỒ 1 — TỔNG QUAN (bắt buộc) -----
# Quy ước node id: viết tắt có nghĩa (start, k1-kN=Khách hàng, f1-fN=Frontend, b1-bN=Backend, gXXX=gateway)
N1 = {
    # id         : (lane, row, half,  kind,    label)
    "start"      : (0,    0,   "c",   "start", "Bắt đầu\n[Mô tả điểm khởi đầu]"),
    "k1"         : (0,    1,   "c",   "task",  "[Hành động KH 1]\n[Chi tiết thêm nếu cần]"),
    "f1"         : (1,    2,   "c",   "task",  "[Hành động FE 1]\n[Chi tiết]"),
    "b1"         : (2,    3,   "c",   "task",  "[Xử lý BE 1]\n[Tích hợp hệ thống nào]"),
    "g1"         : (2,    4,   "c",   "gw",    "[Điều kiện\nrẽ nhánh?]"),
    "k2_yes"     : (0,    5,   "l",   "task",  "[Nhánh Có\nhành động KH]"),
    "k2_no"      : (0,    5,   "r",   "task",  "[Nhánh Không\nhành động KH]"),
    "f2"         : (1,    6,   "c",   "task",  "[Hiển thị kết quả\nFE]"),
    "end"        : (0,    7,   "c",   "end",   "Hoàn tất\n[Mô tả kết thúc]"),
}
E1 = [
    # (from,      to,       label_trên_mũi_tên,  dashed)
    ("start",     "k1",     "",                   0),
    ("k1",        "f1",     "",                   0),
    ("f1",        "b1",     "",                   0),
    ("b1",        "g1",     "",                   0),
    ("g1",        "k2_yes", "Có",                 0),
    ("g1",        "k2_no",  "Không",              0),
    ("k2_yes",    "f2",     "",                   0),
    ("k2_no",     "f2",     "",                   0),
    ("f2",        "end",    "",                   0),
]
BACK1 = [
    # (from,  to,    label_dọc)          — luồng quay lui / retry
    ("g1",  "k1",  "[Điều kiện] → thử lại"),
]
ANNOT1 = [
    # (text_annotation,                                          anchor_node, side)
    ("BR-01 [Mô tả quy tắc nghiệp vụ liên quan].\n[Điều kiện áp dụng].", "f1", "r"),
    ("BR-02 [Mô tả quy tắc thứ 2].\n[Logic xử lý].",                     "b1", "r"),
]
build(
    "SƠ ĐỒ BPMN TỔNG QUAN — [TÊN MODULE / LUỒNG NGHIỆP VỤ] (FPT.VN)",
    N1, E1, BACK1, ANNOT1,
    nrows=8,   # = max(row trong N1) + 1
    outfile="diagrams/[tên]_overview_bpmn.svg"
)

# ----- SƠ ĐỒ 2 — LUỒNG CHI TIẾT NHÓM 1 (nếu có) -----
# N2 = { ... }
# E2 = [ ... ]
# BACK2 = [ ... ]
# ANNOT2 = [ ... ]
# build("SƠ ĐỒ BPMN — [TÊN NHÓM 1]", N2, E2, BACK2, ANNOT2, nrows=..., outfile="diagrams/[tên]_group1_bpmn.svg")

# ----- SƠ ĐỒ 3 — LUỒNG CHI TIẾT NHÓM 2 (nếu có) -----
# N3 = { ... }
# E3 = [ ... ]
# BACK3 = [ ... ]
# ANNOT3 = [ ... ]
# build("SƠ ĐỒ BPMN — [TÊN NHÓM 2]", N3, E3, BACK3, ANNOT3, nrows=..., outfile="diagrams/[tên]_group2_bpmn.svg")
```

### Hướng dẫn thêm node và edge

#### Thêm node mới
```python
# Format: "id": (lane, row, half, kind, label)
"ten_node": (0, 3, "c", "task", "Dòng 1\nDòng 2 (xuống dòng dùng \\n)"),
```
| Tham số | Giá trị hợp lệ | Ghi chú |
|---|---|---|
| `lane` | `0` / `1` / `2` | 0=Khách hàng, 1=Frontend, 2=Backend |
| `row` | `0` – `N` | Hàng dọc (0-based từ trên xuống) |
| `half` | `"c"` / `"l"` / `"r"` | Vị trí ngang trong lane; `"l"/"r"` → NARROW box (song song) |
| `kind` | `"start"` / `"end"` / `"task"` / `"gw"` | Loại ký hiệu BPMN |
| `label` | string, `\n` xuống dòng | Tối đa 2-3 dòng, không quá 30 ký tự/dòng |

#### Thêm edge (sequence flow)
```python
# Format: (from_id, to_id, label, dashed)
("node_a", "node_b", "Có",  0),   # liền, có nhãn
("node_c", "node_d", "",    0),   # liền, không nhãn
("gw1",    "node_e", "Không", 1), # nét đứt (exception flow)
```

#### Thêm Text Annotation (Business Rule)
```python
# Format: (text, anchor_node_id, side)
# text: xuống dòng bằng \n; side: "r"=phải lane, "l"=trái lane
("BR-03 Logic ràng buộc.\nĐiều kiện áp dụng thêm.", "node_id", "r"),
```

#### Điều chỉnh khi sơ đồ bị lệch / tràn
| Triệu chứng | Điều chỉnh |
|---|---|
| Node bị chồng lên nhau | Tăng `ROW_H` (VD: 94 → 104) |
| Label bị cắt | Giảm font size trong `tspans()` (VD: `fs=9.6` → `fs=8.5`) |
| Text Annotation tràn ra ngoài canvas | Tăng `LEFT_PAD` / `RIGHT_PAD` (VD: 290 → 320) |
| Lane quá chật | Tăng `LANE_W` (VD: 460 → 500) |
| Sơ đồ quá cao, dài | Giảm `ROW_H` hoặc gộp node ít quan trọng |
