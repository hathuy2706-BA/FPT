---
name: skill-video
description: >-
  Bộ kỹ năng toàn diện sản xuất Explainer Video, Motion Graphics 2D/3D, Shorts/Reels và Video Thumbnail thuần code
  (HTML5 Canvas, SVG, Three.js, WebGL) với chi phí AI tạo video $0. Tự động kích hoạt khi người dùng yêu cầu:
  làm video giải thích (explainer video), video giới thiệu sản phẩm/tính năng/repo, video animation 2D/3D,
  video đồ họa chuyển động (motion graphics), kịch bản video + storyboard, video 16:9 (YouTube/Web) hoặc
  9:16 (Shorts/Reels/TikTok), tạo voiceover TTS + phụ đề .srt + nhạc nền/Foley chuẩn -14 LUFS,
  render MP4 từ HTML/Three.js, hoặc thiết kế thumbnail/ảnh bìa video.
  Hỗ trợ đồng bộ nhận diện thương hiệu FPT (Xanh dương #0054A6, Cam #F26522, Xanh lá #009E49) khi làm video cho dự án FPT.
---

# BỘ KỸ NĂNG SẢN XUẤT VIDEO THUẦN CODE (SKILL-VIDEO)

> **Mã hiệu kỹ năng**: `VIDEO-CORE`  
> **Nền tảng kết xuất**: Deterministic `HTML5 + HiDPI Canvas + SVG + Three.js + Playwright + FFmpeg`  
> **Nguyên tắc cốt lõi**: Hình ảnh là hàm thuần theo thời gian `t` (giây) — không `Math.random()`, không `Date.now()`, kiểm định khung hình hai tỷ lệ `16:9` & `9:16` trước khi render MP4.

---

## 1. CẤU TRÚC THƯ MỤC TRONG `skill-video`

```text
.agent/skills/skill-video/
├── SKILL.md                              # Tài liệu cổng điều phối quy trình sản xuất video & thumbnail
├── references/                           # Tài liệu chuyên sâu (đọc theo nhu cầu thực tế)
│   ├── 01-director-playbook.md           # Triết lý Physical World, 6 World Presets, 5 Golden Rules, Sound Map
│   ├── 02-retention-hooks-visuals.md     # 5 công thức Hook 3s đầu & 8 cấu trúc Visual Metaphor thuần code
│   ├── 03-style-catalog.md               # Danh mục 132 phong cách (8 nhóm) & bảng gợi ý chọn nhanh
│   ├── 04-audio-tts-mastering.md         # Neural TTS miễn phí (vi-VN/en/zh), 14 Foley SFX, 6 BGM, -14 LUFS
│   ├── 05-dual-aspect-qa.md              # Safe-area 16:9 & 9:16, 10 preset phụ đề, 5 chuyển cảnh, readcheck QA
│   └── 06-thumbnail-design.md            # Quy trình thiết kế Thumbnail / Cover Video (5 hooks, kiểm định 168px)
└── scripts/
    └── check-video-env.mjs               # Kiểm tra 0-dependency môi trường render (Node, Chrome, FFmpeg, Python, Engine)
```

---

## 2. HAI CHẾ ĐỘ VẬN HÀNH & KIỂM TRA MÔI TRƯỜNG

Trước khi render hoặc dựng scene, chạy script kiểm tra môi trường sẵn có (không tự ý cài đặt phần mềm hoặc clone repo khi chưa hỏi người dùng):

```bash
node .agent/skills/skill-video/scripts/check-video-env.mjs
```

| Chế độ | Khi nào dùng | Đầu ra | Điều kiện cần |
| :--- | :--- | :--- | :--- |
| **Chế độ A — Full Engine MP4 (`$EXPLAINER_ROOT`)** | Cần xuất file `.mp4` `1080p`, có giọng đọc TTS, phụ đề `.srt`, Foley SFX, nhạc nền `-14 LUFS` và chạy `readcheck.mjs` tự động | `.mp4`, `.srt`, `.webp`, `index.html` | Đã có `node`, `ffmpeg`/`ffprobe`, trình duyệt Chrome/Chromium, Python (`numpy`, `scipy`, `PIL`, `edge-tts`) và engine tại `$EXPLAINER_ROOT` (`~/.cache/doorlessai/explainer-video`) |
| **Chế độ B — Standalone HTML5 Motion / Kịch bản** | Khi máy chưa đủ công cụ render hoặc người dùng chỉ cần kịch bản, storyboard, hoặc file HTML5 Canvas/SVG chạy mượt 60fps trực tiếp trên trình duyệt | Kịch bản + Storyboard `.md` hoặc `index.html` tương tác có thanh tua `seekTo(t)` | Chỉ cần trình duyệt để mở xem |

> **Lưu ý khi thiếu `$EXPLAINER_ROOT` hoặc thiếu dependency ở Chế độ A**: Báo rõ cho người dùng biết thành phần đang thiếu (từ kết quả `check-video-env.mjs`). Chỉ thực hiện bootstrap engine từ `https://github.com/doorlessai/explainer-video.git` vào `$HOME/.cache/doorlessai/explainer-video` hoặc cài gói khi người dùng đồng ý.

---

## 3. QUY TRÌNH SẢN XUẤT VIDEO 5 BƯỚC (END-TO-END)

```text
[1. Ngữ cảnh & Phong cách] ──► [2. Kịch bản & TTS/Timing] ──► [3. Dựng Scene HTML (t)] ──► [4. Dual-Aspect QA] ──► [5. Mix Audio & Render MP4]
   (style + aspect)              (hook 3s + audio cues)         (Physical World + 3D/2D)     (readcheck 16:9 & 9:16)    (-14 LUFS + H.264 MP4)
```

### Bước 1 · Chốt Ngữ Cảnh, Tỷ Lệ Khung Hình & Phong Cách
1. Xác định rõ **thông điệp cốt lõi**, **thời lượng mục tiêu** (nhịp chuẩn thay đổi tiêu điểm thị giác mỗi **3.5–5.0 giây**), và **đối tượng xem**.
2. Chọn **tỷ lệ khung hình**:
   - **`16:9`** (`1920 × 1080`): YouTube explainer, video giới thiệu sản phẩm/dự án, trình chiếu web.
   - **`9:16`** (`1080 × 1920`): YouTube Shorts, Reels, TikTok.
   - Mọi scene bắt buộc thích ứng cả 2 tỷ lệ bằng `st.isPortrait` và `st.safe` — không crop hay thêm viền đen.
3. Đọc [references/03-style-catalog.md](./references/03-style-catalog.md) để chọn 1 trong **132 phong cách** thuộc 8 nhóm (ví dụ: `saas-spatial-tour`, `system-arch-iso`, `vox-halftone`, `kurzgesagt-cosmos`, `wealth-scale-skyscraper`, `llm-transformer-3d`, `cli-terminal-launch`...).
   - Nếu làm video cho sản phẩm/báo cáo nội bộ FPT: áp dụng bảng màu nhận diện 3 màu FPT (**Xanh dương `#0054A6` · Cam `#F26522` · Xanh lá `#009E49`**) trên nền sáng hoặc studio sạch, giữ tỷ lệ phân bổ 60% / 20% / 20%.

### Bước 2 · Viết Kịch Bản Giữ Chân Người Xem & Đồng Bộ Thời Gian Thoại
Đọc [references/01-director-playbook.md](./references/01-director-playbook.md) và [references/02-retention-hooks-visuals.md](./references/02-retention-hooks-visuals.md):
- **Hook 0–3.5s đầu tiên**: Mở trực diện bằng nghịch lý thị giác, con số đối lập mạnh hoặc tình huống phá vỡ kỳ vọng — tuyệt đối không mở bằng slide *"Chào mừng bạn đến với video..."*.
- **Nguyên tắc Audio-First Timing** *(khi có lời thoại)*: Chạy TTS trước để lấy tổng `duration` thực tế và timestamp từng câu (`captions.json` / `.srt`), rồi mới gán mốc thời gian các cảnh (`sceneWindow(t, start, end)`).
- Xem hướng dẫn chi tiết giọng đọc miễn phí (`edge-tts` tiếng Việt/Anh/Trung + offline fallback) tại [references/04-audio-tts-mastering.md](./references/04-audio-tts-mastering.md).

### Bước 3 · Dựng Scene HTML Xác Định Theo Thời Gian `t`
Khi dựng scene bằng `ExplainerStage` (hoặc standalone Canvas/Three.js theo cùng hợp đồng `window.seekTo(t)`):
1. **Thế giới vật lý thay cho Dashboard khô cứng** (*Physical World Over Dashboards*): Biến khái niệm trừu tượng thành vật thể/không gian có ánh sáng, bóng đổ thật (`createPhysicalWorld`, `ACESFilmicToneMapping`, `PCFSoftShadowMap`), hạn chế lạm dụng hộp thẻ UI tối màu phát sáng.
2. **Hàm thuần của `t`**: Nghiêm cấm `Math.random()` hoặc `Date.now()`. Dùng `createRng(seed)` và `noise2D(x, y, seed)` từ `motion.js` để đảm bảo render 30fps/60fps không rung giật và nhất quán từng frame.
3. **Camera có chủ đích**: Dùng `st.useCamera({ zoom, x, y, shake, t }, () => { ... })` để dẫn hướng sự chú ý và thể hiện tỷ lệ kích thước, kết hợp quãng nghỉ (`0.8s–1.2s`) sau mỗi điểm nhấn để mắt kịp tiếp thu.
4. **Ngân sách chữ (Type Budget)**: Tối đa **1 cụm tiêu đề/con số chính + 1 dòng phụ ngắn** mỗi nhịp cảnh; mọi nhãn chữ chính phải vẽ qua `st.drawText(...)`, `st.drawParagraph(...)` hoặc `st.drawChip(...)` để hệ thống QA tự động đo vùng bao.
5. **Nhịp cắt cảnh & Âm thanh**: Chia phim thành **4–6 hồi (Acts)** qua `resolveScene(t, SCENES)`, chuyển cảnh bằng `drawCutTransition` (`flash`, `shutter`, `glitch`, `iris`, `paper`), phụ đề bằng `drawStyledCaptions` (10 preset), và gắn `events: [{ t, sfx, gain }]` từ 14 hiệu ứng Foley tích hợp.

### Bước 4 · Cổng Kiểm Định Hai Tỷ Lệ (`readcheck.mjs`)
Đọc [references/05-dual-aspect-qa.md](./references/05-dual-aspect-qa.md). Trước khi render MP4 (nếu dùng Chế độ A), bắt buộc chạy kiểm định tự động cho cả `16:9` và `9:16`:

```bash
node "$EXPLAINER_ROOT/core/render/readcheck.mjs" <duong_dan_html_hoac_style> --aspect both
```

- Nếu `"passed": false` (lỗi JS, chữ tràn sát mép `< 14px`, chữ đè chữ `> 32%`, khung hình trắng/đứng hình): sửa tọa độ layout trong scene HTML và chạy lại đến khi `"passed": true` (tối đa 3 vòng lặp tự sửa).

### Bước 5 · Mix Âm Thanh `-14 LUFS`, Render 1080p MP4 & Kiểm Tra Ảnh Frame
Chạy pipeline dựng phim hoàn chỉnh một lệnh tại Chế độ A:

```bash
node "$EXPLAINER_ROOT/core/build-film.mjs" <duong_dan_html_hoac_style> \
  --aspect 16:9 \
  --fps 30 \
  --out out/video-16x9.mp4 \
  --poster out/poster.webp
```

- Hệ thống tự động đọc `window.EXPLAINER_META`, tạo voiceover (nếu có `narration` và không truyền `--no-voice`), ghép Foley + nhạc nền sidechain ducking `-9 dB`, chuẩn hóa loudness YouTube **`-14 LUFS / -1.5 dBTP`**, và render H.264 MP4 (`crf 18`, `yuv420p`).
- Sau khi render xong, trích xuất 2–3 frame đại diện bằng `ffmpeg` (hoặc mở xem thử) để kiểm tra chất lượng thị giác thực tế trước khi bàn giao đường dẫn file.

---

## 4. XỬ LÝ YÊU CẦU THIẾT KẾ THUMBNAIL / COVER VIDEO

Nếu người dùng **chỉ yêu cầu làm thumbnail / ảnh bìa video** (hoặc cần làm cover sau khi đã có video/kịch bản):
- Bỏ qua bước dựng video/TTS.
- Đọc [references/06-thumbnail-design.md](./references/06-thumbnail-design.md) để áp dụng quy chuẩn:
  1. Chọn đúng khoảnh khắc quyết định & bằng chứng thực tế trong video/kịch bản (không bịa số liệu hay cam kết).
  2. Viết **5 phương án hook ngắn** theo 5 góc tiếp cận khác nhau (kết quả cụ thể, bí ẩn thị giác, tương phản bất ngờ, con số xác thực, hành động).
  3. Thiết kế **3 bố cục tương phản** (tránh nhân bản 1 ảnh với 3 màu chữ khác nhau rồi gọi là 3 concept), xuất file SVG/PNG/JPG sạch và tự kiểm tra ở kích thước thu nhỏ **168px** cho cả Desktop lẫn Mobile.

---

## 5. CHECKLIST NGHIỆM THU TRƯỚC KHI BÀN GIAO

- [ ] **Kịch bản & Hook**: 0–3.5s đầu có nghịch lý/điểm neo thị giác rõ ràng, không mở đầu sáo rỗng; nhịp cảnh thay đổi mỗi 3.5–5s?
- [ ] **Hàm thuần `t`**: Không dùng `Math.random()` hay `Date.now()`; hoạt ảnh dùng `Easing`, `spring`, `createRng`, `noise2D`?
- [ ] **Thích ứng 2 tỷ lệ (`16:9` & `9:16`)**: Mọi thành phần đều dựa trên `st.isPortrait` và vùng an toàn `st.safe`?
- [ ] **Type Budget & Tương phản**: Mỗi nhịp chỉ có 1 thông điệp chính, không nhồi chữ tường văn bản, đủ tương phản đọc rõ?
- [ ] **QA Tự động (Chế độ A)**: Đã chạy `readcheck.mjs --aspect both` đạt `"passed": true` (0 lỗi tràn viền, 0 đè chữ, có chuyển động thật)?
- [ ] **Âm thanh & Xuất bản (Chế độ A)**: Voiceover khớp timestamp phụ đề `.srt`, BGM ducking `-9 dB`, chuẩn `-14 LUFS`, đã kiểm tra trực quan frame trích xuất từ MP4?
