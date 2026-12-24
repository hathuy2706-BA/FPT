# Âm Thanh, Neural TTS & Chuẩn Mastering `-14 LUFS`

## 1. Tạo Giọng Đọc (Voiceover) & Căn Timestamp Tự Động

### Cách 1 · Neural TTS Miễn Phí Tích Hợp (`core/audio/tts_align.py`)
Dùng thư viện `edge-tts` (không cần API key trả phí), tự động trích xuất ranh giới từng từ (`WordBoundary`) để xuất đồng thời:
- File âm thanh `48kHz` stereo WAV (`--out-wav`)
- File timestamp chi tiết `captions.json` (`--out-json`)
- File phụ đề chuẩn `.srt` (`--out-srt`)

```bash
# Giọng tiếng Việt (chỉ định rõ --voice của edge-tts):
python3 "$EXPLAINER_ROOT/core/audio/tts_align.py" \
  --script-file narration.txt \
  --voice vi-VN-HoaiMyNeural \
  --out-wav out/voice.wav \
  --out-json out/captions.json \
  --out-srt out/captions.srt

# Giọng tiếng Việt nam: vi-VN-NamMinhNeural
# Hoặc dùng preset --lang (hỗ trợ sẵn: en, en-female, zh, zh-female):
python3 "$EXPLAINER_ROOT/core/audio/tts_align.py" \
  --script-file narration.txt \
  --lang en \
  --out-wav out/voice.wav \
  --out-json out/captions.json \
  --out-srt out/captions.srt
```

- **Chế độ dự phòng offline**: Khi không có mạng hoặc truyền cờ `--offline`, script tự chuyển sang `say` trên macOS (hoặc rãnh im lặng tính theo tốc độ đọc ~155 WPM) để vẫn xuất đủ WAV + JSON + SRT phục vụ căn nhịp cảnh.

### Cách 2 · Dùng File Thu Âm Sẵn Có
Nếu người dùng tự thu giọng thật (`.wav` hoặc `.mp3`), truyền thẳng vào bộ trộn âm:
```bash
python3 "$EXPLAINER_ROOT/core/audio/mix_master.py" --voice path/to/voice.mp3 --out out/mix.wav
```

---

## 2. Thư Viện 14 Hiệu Ứng Foley Tổng Hợp Thuần Toán Học (`core/audio/synth_audio.py`)

Sinh âm thanh stereo 48kHz hoàn toàn bằng NumPy/SciPy (0 file sample bản quyền ngoài):

| Nhóm | Tên `sfx` chính thức | Alias hỗ trợ | Mô tả hiệu ứng |
| :--- | :--- | :--- | :--- |
| Chuyển cảnh | `whoosh`, `paper_flip`, `shutter` | `paper` | Gió lướt, lật giấy giòn, màn trập máy ảnh |
| Tương tác UI | `pop`, `click`, `keystroke` | `ui_click`, `typewriter` | Bọt bật nhẹ, click chuột, gõ bàn phím |
| Điểm nhấn | `marker`, `chime`, `stamp` | `highlighter` | Bút dạ quang, chuông tinh tế, đóng dấu mạnh |
| Kịch tính / Tech | `riser`, `sub_drop`, `radar_ping`, `data_tick`, `glitch` | `impact`, `stomp` | Dâng cao trào, bass trầm, radar ping, nhảy số, nhiễu glitch |

Khai báo trực tiếp trong `ExplainerStage`:
```js
events: [
  { t: 0.3, sfx: "whoosh", gain: 0.72 },
  { t: 2.1, sfx: "marker", gain: 0.85, pan: -0.2 },
  { t: 4.5, sfx: "stamp", gain: 0.80 }
]
```

---

## 3. Sáu Nhạc Nền Ambient BGM (`CHORD_PROGRESSIONS`)

Mọi BGM đều qua bộ lọc thông thấp `2200 Hz` để nhường hoàn toàn dải tần giọng nói (`200 Hz – 4 kHz`):

| Tên `bgm` | Cảm giác âm nhạc | Phù hợp cho |
| :--- | :--- | :--- |
| `editorial_pulse` | Nhịp pluck ấm + hợp âm hiện đại | Phong cách báo chí, Vox, Swiss, phân tích công nghệ |
| `minimal_pad` | Hợp âm nền tĩnh sâu lắng | Triết lý, toán học, giải thích tối giản |
| `cyber_grid` | Nhịp synth sắc gọn | AI pipeline, CLI, kiến trúc hệ thống, bản đồ số |
| `docu_drone` | Không khí điều tra kịch tính | Phóng sự, timeline sự cố, địa chính trị, tài chính vĩ mô |
| `bento_warm` | Hợp âm sáng hiện đại | Giới thiệu sản phẩm, ứng dụng, khoa học trực quan |
| `finance_drive` | Nhịp đẩy năng lượng | Bảng xếp hạng tăng trưởng, phân tích tài chính |

*(Lưu ý: Nếu cần tắt nhạc nền, truyền `--bgm none` vào `mix_master.py`.)*

---

## 4. Chuẩn Hóa Âm Lượng Phát Sóng (`core/audio/mix_master.py`)

`mix_master.py` thực hiện tự động:
1. Phát hiện đoạn có giọng nói (cửa sổ RMS 120ms, làm mượt 220ms) và tự động **sidechain ducking BGM xuống `-9 dB`**.
2. Chèn toàn bộ `events` Foley đúng millisecond.
3. Giới hạn peak (`<= 0.92`) trước khi qua bộ lọc `loudnorm=I=-14:TP=-1.5:LRA=11` của FFmpeg để đạt chuẩn **`-14 LUFS / -1.5 dBTP`** của YouTube.
