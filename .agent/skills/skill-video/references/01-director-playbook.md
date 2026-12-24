# Sổ Tay Đạo Diễn Video (Director Playbook)

> **Triết lý cốt lõi**: Một AI thông thường khi được nhờ làm video sẽ tạo ra slide PowerPoint nhàm chán hoặc màn hình dashboard tối màu toàn các khung chữ nhật bo góc phát sáng. Một **Đạo diễn Explainer Video** biến mỗi ý tưởng thành **một không gian hoặc sự kiện vật lý cụ thể**: một căn phòng bê tông ngập nắng, một chiếc thuyền giấy trên biển tối, một bể kính rút nước qua 12 van đồng, hoặc khối tháp cao 1 km đổ bóng trên sa mạc — kết hợp typography điêu khắc và thiết kế âm thanh chuẩn **`-14 LUFS`**.

---

## 0. Tuyên Ngôn Chỉ Đạo Nghệ Thuật Thế Giới Vật Lý (Chuẩn 95 Điểm)

Trước khi viết dòng code dựng cảnh đầu tiên, kịch bản hình ảnh phải vượt qua **4 bài kiểm tra**:

1. **Hệ quả vật lý thay cho Thẻ Dashboard (*Physical Consequence Over Dashboard Cards*)**
   - Bắt buộc tóm tắt được cảnh bằng 1 câu mô tả vật lý: *"Người xem thấy **[vật thể cụ thể]** thực hiện **[hành động vật lý]** trong **[môi trường có thật]**, qua đó bộc lộ **[ý tưởng cốt lõi]**."*
   - Tránh bọc ý tưởng trong các panel UI bo góc phát sáng, thanh tiến trình trang trí khi có thể dựng ẩn dụ không gian trực tiếp bằng `core/runtime/physical-world.js`.
2. **Bài test 2 giây tắt chữ (*Two-Second No-Text Test*)**
   - Tắt toàn bộ chữ trong 2 giây. Ánh sáng, tỷ lệ kích thước và chuyển động vật lý có tự truyền tải được căng thẳng/ý chính không? Nếu tắt chữ đi chỉ còn lại các khối chữ nhật trơ trọi, hãy thiết kế lại cảnh xoay quanh một ẩn dụ không gian khác.
3. **Ánh sáng có chủ đích — Phá vỡ lối mòn Dark-UI**
   - Không mặc định mọi video đều dùng nền xanh đen `#090D16` neon. Luân phiên có chủ đích giữa các thế giới ánh sáng trong `WORLD_PRESETS` (`core/runtime/physical-world.js`):
     - `gallery-daylight`: Phòng trưng bày ban ngày sáng sạch (`#FBF9F5` → `#EAE5DC`, nhấn `#E11D48`)
     - `stratosphere-noon`: Bầu trời tầng bình lưu giữa trưa (`#1E4E8C` → `#DCEAF7`, nhấn `#2563EB`)
     - `desert-monument`: Tượng đài sa mạc đổ bóng chiều dài
     - `sunlit-concrete`: Kiến trúc bê tông đón nắng
     - `sunset-ocean`: Mặt biển hoàng hôn
     - `noir-maquette`: Mô hình kiến trúc chiếu spotlight trong phòng tối
   - Sử dụng `ACESFilmicToneMapping` + `PCFSoftShadowMap` để ánh sáng và bóng đổ có chiều sâu điện ảnh.
4. **Kỷ luật Typography tối đa (*Type Budget*)**
   - Xử lý chữ theo 1 trong 2 thái cực: **khối điêu khắc lớn** (`drawMonumentType`) hoặc **dòng dẫn giải mảnh không viền** (`drawPhysicalCaption`).
   - Ngân sách mỗi nhịp cảnh: tối đa **1 cụm tiêu đề/con số chính + 1 dòng phụ trợ ngắn**. Xóa bỏ các tag nhỏ kiểu `01 / MODULE`, `SYSTEM LIVE` và hộp phụ đề đen nặng nề (trừ khi phong cách cố tình mô phỏng terminal hoặc sóng truyền hình).

---

## 1. Năm Quy Tắc Vàng Giữ Chân Người Xem

### Quy tắc 1 · Mở đầu bằng Nghịch lý vật lý hoặc Phá vỡ khung hình (0.0s – 3.5s)
- Tuyệt đối không mở đầu bằng màn hình giới thiệu kiểu *"Chào mừng bạn đến với video về X."*
- Đánh thẳng vào **chênh lệch quy mô**, **mâu thuẫn số liệu**, hoặc **cú phá vỡ màn hình thứ 4** (ví dụ: dùng `drawBoringCorporateSlide` tạo một slide trắng nhàm chán cố ý, rồi đường biểu đồ đỏ đâm thủng trần slide và dùng `drawPaperTearOverlay` xé toạc trang giấy để mở ra không gian 3D).

### Quy tắc 2 · Camera có động cơ & Điểm dừng có chủ đích (`st.useCamera`)
- Chuyển động camera phải nhằm **lộ dần quy mô** hoặc **đổi góc nhìn của người xem với vật thể** (ngước lên tháp cao xuyên mây, lặn xuống dưới mặt nước, hoặc giữ tĩnh tuyệt đối trong phòng nắng để thấy tia sáng lệch 1° trượt mục tiêu) — không lắc lư vô nghĩa chỉ để cho có chuyển động.

### Quy tắc 3 · Dựng hình lũy tiến khớp nhịp thoại (*Progressive Visual Build*)
Không đổ toàn bộ đối tượng ra màn hình ngay tại `t = 0`. Sắp xếp thứ tự xuất hiện đúng theo trình tự người dẫn chuyện nói:
1. Dựng khung chứa hoặc hệ trục tọa độ (`0.0s – 0.3s`).
2. Vẽ đường cong, tuyến đường hoặc cấu trúc chính (`0.3s – 1.6s`) bằng `spring()` hoặc `Easing.easeOutQuart`.
3. Kích hoạt điểm nhấn / con dấu / beacon đúng millisecond của câu chốt (`1.6s – 2.4s`), đồng bộ âm thanh Foley (`marker`, `pop`, `stamp`, `sub_drop`).
4. Giữ nhịp nghỉ `0.8s – 1.2s` để mắt người xem kịp hấp thụ kết luận trước khi cắt cảnh.

### Quy tắc 4 · Bố cục hai tỷ lệ gốc (`16:9` & `9:16`)
Không crop hay thêm viền đen từ `16:9` sang `9:16`. Kiểm tra `st.isPortrait`:
- **`16:9` Ngang (`1920 × 1080`)**: Vùng an toàn `x: 96..1824`, `y: 72..988`. Dùng bố cục 2 cột bất đối xứng, timeline ngang dài, bản đồ toàn cảnh.
- **`9:16` Dọc (`1080 × 1920`)**: Vùng an toàn `x: 72..1008`, `y: 140..1700` (chừa khoảng trống cho UI của Shorts/Reels/TikTok ở đỉnh và đáy). Xếp chồng tiêu đề phía trên thẻ hình ảnh chính, chuyển biểu đồ cột đứng nhiều cột sang thanh ngang nếu hẹp chiều rộng.

### Quy tắc 5 · Cổng kiểm định tự động (`readcheck.mjs`)
- Mọi nhãn chữ vẽ qua `st.drawText` / `st.drawChip` tự động chiếu qua ma trận biến đổi 2D hiện hành và đăng ký vào `window.__EXPLAINER_READCHECK__(t)`.
- Bắt buộc chạy `node core/render/readcheck.mjs <target> --aspect both` và xử lý triệt để lỗi tràn khung hoặc chồng chữ (`> 32%`) trước khi render MP4.

---

## 2. Bản Đồ Phối Âm Theo Hành Động Thị Giác

| Hành động trên màn hình | Foley SFX đề xuất (`synth_audio.py`) | Gain gợi ý |
| :--- | :--- | :---: |
| Thẻ hoặc trang giấy trượt vào | `paper_flip` hoặc `whoosh` | `0.65 – 0.80` |
| Quét bút dạ quang / gạch chân | `marker` | `0.75 – 0.90` |
| Ghim bản đồ / badge số liệu bật lên | `pop` hoặc `chime` | `0.60 – 0.75` |
| Đóng dấu lớn / câu chốt / va chạm | `stamp` hoặc `sub_drop` | `0.75 – 0.85` |
| Gõ code / lệnh CLI | `keystroke` | `0.45 – 0.60` |
| Quét radar / khóa mục tiêu bản đồ | `radar_ping` hoặc `data_tick` | `0.55 – 0.70` |
| Dồn nén căng thẳng trước cú lật | `riser` | `0.65 – 0.75` |

Kết hợp Foley với 1 trong 6 nền nhạc (`editorial_pulse`, `minimal_pad`, `cyber_grid`, `docu_drone`, `bento_warm`, `finance_drive`). Script `mix_master.py` tự động nén giảm nhạc nền `-9 dB` khi có giọng nói và chuẩn hóa đầu ra đúng **`-14 LUFS`**.
