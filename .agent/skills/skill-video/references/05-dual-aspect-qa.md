# Bố Cục Hai Tỷ Lệ (`16:9` & `9:16`) & Cổng Kiểm Định `readcheck.mjs`

Mọi video hoàn chỉnh ở Chế độ A bắt buộc phải vượt qua `core/render/readcheck.mjs` trước khi xuất MP4.

---

## 1. Tọa Độ Vùng An Toàn (`ASPECT_PRESETS` trong `stage.js`)

`ExplainerStage` cung cấp `st.W`, `st.H`, `st.isPortrait` và `st.safe`:

| Tỷ lệ | Độ phân giải | `st.safe.left .. right` | `st.safe.top .. bottom` | Quy tắc dàn trang |
| :---: | :---: | :---: | :---: | :--- |
| **`16:9`** | `1920 × 1080` | `96 .. 1824` (`w: 1728`) | `72 .. 988` (`h: 916`) | Dàn 2 cột bất đối xứng, biểu đồ/bản đồ rộng ngang, phụ đề sát đáy trên thanh safe bottom |
| **`9:16`** | `1080 × 1920` | `72 .. 1008` (`w: 936`) | `140 .. 1700` (`h: 1560`) | Xếp dọc từ trên xuống (tiêu đề → khối hình ảnh chính → chip số liệu → phụ đề nằm trên vùng `220px` UI Shorts dưới đáy) |

---

## 2. Preset Phụ Đề (`drawStyledCaptions`) & Chuyển Cảnh (`drawCutTransition`)

### 10 Preset Phụ Đề Tích Hợp (`core/runtime/cinema.js`)
1. `cinema_yellow` — Phụ đề điện ảnh nền tối chữ vàng ấm
2. `vox_paper` — Nhãn phụ đề giấy báo biên tập
3. `kinetic_pop` — Nhấn nhá động năng cho video ngắn
4. `terminal_cli` — Kiểu dòng lệnh monospace
5. `chalk_dust` — Phấn bảng tối
6. `swiss_brutal` — Kiểu Thụy Sĩ tương phản gắt
7. `vhs_osd` — Kiểu hiển thị băng từ cổ điển
8. `rpg_pixel` — Hộp thoại pixel
9. `minimal_whisper` — Viền mảnh serif tinh tế
10. `glass_spatial` *(mặc định)* — Viên thuốc kính mờ hiện đại

### 5 Kiểu Cắt Cảnh (`drawCutTransition`)
- `flash` · `shutter` · `glitch` · `iris` · `paper`

---

## 3. Tiêu Chí Kiểm Định Tự Động Trong `readcheck.mjs`

Khi chạy `node core/render/readcheck.mjs <target> --aspect both`, script lấy mẫu **8 mốc thời gian** trên mỗi tỷ lệ khung hình bằng Chrome headless và kiểm tra 4 điều kiện:

1. **Không lỗi JavaScript (`pageErrors`)**: Chặn ngay mọi lỗi runtime hoặc thiếu module ES import.
2. **Không cắt chữ sát mép (`edgePad = 14px`)**: Mọi text vẽ qua `st.drawText` / `st.drawParagraph` / `st.drawChip` có `alpha >= 0.45` khi chiếu qua ma trận camera đang hoạt động phải nằm trong `[14, width - 14]` và `[14, height - 14]`.
3. **Không đè chữ (`IoU / minArea <= 0.32`)**: Hai khối chữ có `alpha >= 0.55` không được chồng lấn vượt quá **32%** (trừ các lớp đánh dấu góc nghiêng có `role: "stamp"`).
4. **Không màn hình trống hoặc đứng hình**: Kiểm tra qua Python (`numpy` + `PIL`) trên các frame đầu/giữa/cuối:
   - Độ lệch chuẩn độ sáng `minStd >= 4.5` (loại bỏ khung trắng/đen trơn).
   - Sai khác chuyển động giữa các frame `maxDiff >= 1.2` (loại bỏ video bị đóng băng như ảnh tĩnh).

> **Lưu ý khi dùng `stage.domLayer` (HTML/CSS/SVG 3D)**: Với các hồi không hiển thị, đặt `display: none` và chỉ gắn thuộc tính `data-rc` lên thẻ chữ lá cuối cùng (không lồng `data-rc` ở cả cha lẫn con) để tránh `readcheck` báo đè chữ giả.
