# Quy Trình Thiết Kế Thumbnail / Ảnh Bìa Video

> Áp dụng khi người dùng chỉ yêu cầu thiết kế **thumbnail / ảnh bìa** cho video, hoặc cần gói bộ ảnh bìa sau khi đã hoàn thiện video & kịch bản. Không chạy TTS hay bootstrap toàn bộ engine render video nếu chỉ làm thumbnail.

---

## 1. Quy Trình 5 Bước Thiết Kế Thumbnail Hiệu Quả

### Bước 1 · Chọn Khoảnh Khắc Quyết Định Trước Khi Chọn Câu Chữ
- Đọc kỹ chủ đề, đối tượng xem, tiêu đề video đã chốt và kịch bản/transcript. Nếu đã có file `.mp4`, trích xuất ảnh frame bằng `ffmpeg`:
  ```bash
  ffmpeg -ss <giay> -i video.mp4 -frames:v 1 -q:v 2 frame.jpg
  ```
- Chọn **1 khoảnh khắc thể hiện rõ hệ quả**, **1 sự đối lập** hoặc **1 manh mối gây tò mò**.
- Mọi con số, đơn vị, kết quả trên thumbnail phải khớp với nội dung video thực tế — tuyệt đối không tự bịa giá tiền, thời gian hay cam kết kết quả không có trong video.

### Bước 2 · Viết 5 Phương Án Hook Ngắn Khác Nhau
Viết đúng **5 câu hook** bằng ngôn ngữ đích của video (ngắn, dễ quét trong 1 giây, không lặp lại nguyên văn tiêu đề video), đại diện cho 5 góc tiếp cận:
1. **Kết quả cụ thể / Con số xác thực** (ví dụ: `6 → 18 GIỜ`, `TIẾT KIỆM 42%`)
2. **Bí ẩn thị giác** (để bức ảnh trả lời một nửa câu hỏi: `CHỈ 1 THAY ĐỔI?`)
3. **Tương phản bất ngờ** (cũ vs mới, sai vs đúng)
4. **Câu hỏi đánh trúng nỗi đau**
5. **Hành động / Cảnh báo trực diện**

### Bước 3 · Chọn 3 Ý Tưởng Thị Giác Thật Sự Khác Biệt
- Mỗi phương án A / B / C phải khác nhau về **cảnh hành động**, **góc cận**, hoặc **chi tiết tương phản** — không lấy 1 bức ảnh duy nhất rồi chỉ đổi màu gradient hay font chữ và gọi đó là 3 ý tưởng (nếu thử chữ trên 1 nền cố định thì ghi rõ là *biến thể thử chữ*).
- Một phương án có thể chủ đích **không có chữ** nếu hình ảnh tự kể chuyện đủ mạnh.
- Nếu thiếu ảnh nền sạch (ảnh phải có **khoảng trống âm / negative space** để đặt chữ và không có chữ dính sẵn trong ảnh), xuất bản mô tả **Art Brief** (bối cảnh, chủ thể, hướng ánh sáng, vùng trống đặt chữ) kèm 5 lựa chọn hook để người dùng cung cấp hoặc duyệt tạo ảnh nền sạch.

### Bước 4 · Giữ Chữ Tách Biệt Ở Lớp Vector (SVG / HTML)
- Luôn giữ lớp chữ ở dạng có thể chỉnh sửa (SVG hoặc HTML/CSS tách lớp), không xem ảnh `.jpg` đã đóng cứng chữ là file gốc.
- Đảm bảo vùng góc dưới bên phải an toàn (không đặt chữ/chi tiết quan trọng vào góc này vì trình phát YouTube/Shorts sẽ che bởi nhãn thời lượng video).

### Bước 5 · Kiểm Định Kích Thước Thu Nhỏ `168px` (Desktop & Mobile)
Trước khi bàn giao, kiểm tra ảnh bìa ở kích thước hiển thị nhỏ **bề rộng `168px`** (tương đương danh sách gợi ý trên điện thoại/sidebar):
- Chủ thể có nhận ra ngay lập tức không?
- Chữ hook có đọc rõ ở `168px` mà không bị dính nét hay mất dấu tiếng Việt không?
- Các cạnh quan trọng có bị cắt khi crop sang `16:9` (`1280×720` / `1920×1080`) hoặc `9:16` (`1080×1920`) không?
- Góc dưới phải đã thoáng sạch cho badge thời lượng chưa?

---

## 2. 12 Khuôn Bố Cục Thumbnail Chuẩn

| Mã | Tên khuôn | Cấu trúc thị giác |
| :---: | :--- | :--- |
| 01 | **Cinematic Tension** | Ảnh rộng điện ảnh, chủ thể lệch 1/3, tiêu đề đè vùng tối |
| 02 | **Big Number** | Con số khổng lồ chiếm 40–50% diện tích + dòng giải nghĩa 2–3 chữ |
| 03 | **Split Contrast** | Chia đôi trái/phải đối đầu (Trước/Sau, Đắt/Rẻ, Lỗi/Chuẩn) |
| 04 | **Scale Shift** | Vật nhỏ đặt cạnh vật khổng lồ nhấn mạnh chênh lệch tỷ lệ |
| 05 | **Blueprint** | Nền bản vẽ kỹ thuật / sơ đồ lưới + điểm khoanh tròn đỏ |
| 06 | **Comic Clash** | Tách nền chủ thể viền trắng/vàng nổi bật trên nền màu gắt |
| 07 | **Type First** | Chữ chiếm trọng tâm với 1–2 từ khóa highlight vàng/cam |
| 08 | **Map Trail** | Bản đồ có tuyến đường đỏ/vàng nối 2 điểm nóng |
| 09 | **Miniature** | Góc nhìn mô hình thu nhỏ (tilt-shift / isometric) |
| 10 | **Close-Up** | Cận cảnh chi tiết vật thể/con mắt/linh kiện tạo tò mò |
| 11 | **Whiteboard** | Nền trắng/giấy với sơ đồ mũi tên và chữ viết tay đậm |
| 12 | **Surreal** | Hình ảnh ẩn dụ phi thực tế tạo hiệu ứng dừng lướt tức thì |
