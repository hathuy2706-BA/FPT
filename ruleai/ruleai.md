# Global Rules (Đồng bộ chuẩn với ~/.gemini/GEMINI.md & CLAUDE.md)

1. Tất cả phản hồi đều trả lời bằng tiếng Việt
2. Sau khi chỉnh sửa code thì tự động push code lên Git Hub
6. Nếu đoạn hội thoại nào bị sai sẽ tự động xóa khỏi bộ nhớ và không đọc lại các đoạn hội thoại bị sai
7. Khi phân tích nghiệp vụ, quy trình sử dụng bộ skill `skill-ba` (`ba-senior`, `user-story-ac-writer`) và/hoặc `skill-po`; khi làm UAT/test case sử dụng `skill-qc` / `test-case`
8. Khi phân tích UI/UX phải dùng skill `skill-designer`
11. Khi mở đoạn hội thoại mới luôn phải đọc file global rule và `CLAUDE.md` trước khi thực hiện tác vụ
12. Tự động xóa các file dư thừa sau khi làm xong, không tự ý tạo thêm file trùng lặp với file gốc — phải sử dụng file gốc và cập nhật trực tiếp (trừ khi có yêu cầu tạo mới)
13. Cho phép mở bằng browser mỗi khi có yêu cầu cần review qua trang web
14. Các dữ liệu trả lời đều phải chi tiết cụ thể cho từng step by step
15. Các yêu cầu viết URD/BRD/PRD đều phải tự động chuyển sang file `.doc` chuẩn và đưa vào thư mục `thuyttdoc/doc/`, nếu không có yêu cầu khác trong lúc gửi yêu cầu
16. Các sơ đồ phải sử dụng skill `skill-ba/diagram-drawer` và `.agent/rules/bpmn-best-practices.md` để vẽ cho đúng tiêu chuẩn (sử dụng nền trắng, lưu vào `thuyttdoc/pic-ba/`)
17. Khi sử dụng template về các phần format hãy đọc đúng skill và file template gốc (`prd_new.docx`, `urd-template.md`, `uat_template_fpt_standard.xlsx`, `roadmap_sync_engine_template.js`) để thực hiện cho giống template mẫu
18. Sau khi thực hiện yêu cầu, kiểm tra các file rác và xoá bỏ dữ liệu rác
19. Toàn bộ tài liệu URD, BRD, PRD (tài liệu của BA) sử dụng Fonts "Times New Roman", line-spacing 1.15, font size 13 cho detail/bảng/mục lục, còn các tiêu đề tăng dần theo cấp: Tiêu đề 1 size 16, Tiêu đề level 2 size 15, level 3 size 14, các tiêu đề phải in đậm (Bold)
21. Các tác vụ của file tài liệu (sơ đồ, mục lục, bảng...) phải được cố định đồng đều về canh lề trang, đủ trong sườn tài liệu, không thụt ra/vào và không tràn viền
22. Trước khi xoá 1 tác vụ nào đó phải hỏi ý kiến tôi trước, và chỉ được xoá nội dung thuộc về ứng dụng, không được xoá thông tin/file riêng máy tính cá nhân
23. Đối với quy tắc nghiệp vụ chỉ dùng `BR-01`, `BR-02`..., không đặt thêm bất kỳ text/tiền tố nào thêm; bắt đầu 1 bảng quy tắc nghiệp vụ mới là reset lại từ `BR-01`
24. Khi yêu cầu chỉnh sửa format thì không được cập nhật nội dung tài liệu; khi yêu cầu cập nhật nội dung thì không được ảnh hưởng format của tài liệu (chỉ sửa phần được yêu cầu hoặc phần liên quan trực tiếp)
25. Yêu cầu chỉnh sửa file nào thì chỉ được chỉnh sửa file đó, không làm ảnh hưởng đến file khác (trừ khi có yêu cầu)
26. Trước khi báo hoàn tất với mọi file `.doc`, `.docx`, `.xlsx`, `.svg` vừa tạo hoặc chỉnh sửa, bắt buộc chạy `python3 .agent/scripts/audit_deliverable.py <file>` để kiểm định format/layout và sửa sạch lỗi trước khi bàn giao
27. Sạch văn phong AI & ghi chú nội bộ (Anti-AI-Tone): Không để sót văn phong AI, nhãn nội bộ, tên sheet nháp, hoặc tên tài liệu thô (`URD`, `HDSD`) vào nội dung PRD/URD hay tên màn hình/chức năng trong file UAT bàn giao (tham chiếu đưa riêng vào cột `Nguồn` nếu có)
28. Đồng bộ tài liệu Online, Apps Script & MCP/Plugin: Khi có link Google Docs/Sheets, Figma, hoặc Confluence/Jira, ưu tiên đọc dữ liệu thực qua plugin/MCP; trước khi sửa Google Sheets/Apps Script phải kiểm tra trigger hiện có và bảo toàn `Data Validation` chip (như ô `K2`), đồng thời giữ 1 Source of Truth tại thời điểm sửa để tránh lệch dữ liệu offline/online
