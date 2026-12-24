# Công Thức Hook 3 Giây Đầu & Ẩn Dụ Thị Giác Thuần Code

## 1. Năm Công Thức Mở Màn 3 Giây Đầu (Retention Hooks)

1. **Nghịch lý giá / chi phí (*The Price Paradox*)**
   - Đặt giá niêm yết (`290.000đ`) ngay cạnh chi phí ẩn thực tế (`920.000đ`), sau đó đóng dấu chênh lệch lỗ (`-630.000đ`) bằng `drawStamp`.
2. **Khoảng cách phân kỳ (*The Divergence Gap*)**
   - Vẽ hai đường biểu đồ xuất phát cùng điểm ở năm gốc trước khi tách vọt về hai phía đối lập (`+410%` so với `+12%`).
3. **Gạch bỏ ngộ nhận (*The Myth Redaction*)**
   - Hiện câu quan niệm phổ biến trên màn hình, quét thanh gạch bỏ hoặc bút dạ quang (`drawHighlighter`) qua từ sai lệch và đóng dấu sự thật ngay phía trên.
4. **Cú sốc tỷ lệ (*The Scale Shock*)**
   - Đặt một vật thể/đại lượng quen thuộc ở mép trái (`1px` hoặc `1 triệu`), sau đó lia camera sang phải khi cột đối chiếu vươn cao vượt toàn khung hình.
5. **Thu phóng điểm nghẽn (*The Chokepoint Zoom*)**
   - Mở đầu bằng toàn cảnh bản đồ thế giới/hệ thống, rồi zoom `3x` vào đúng một eo biển hẹp, trạm trung chuyển hoặc nút thắt cổ chai nơi 80% lưu lượng đi qua.

---

## 2. Chuyển Hóa Khái Niệm Trừu Tượng Thành Đồ Họa Thuần Code

Tuyệt đối tránh đưa danh sách gạch đầu dòng dày đặc chữ lên màn hình. Chuyển mỗi đoạn giải thích thành **1 trong 8 cấu trúc thị giác xác định** sẵn có trong runtime (`primitives.js`, `motion.js`, `sketch-fx.js`, `three-helpers.js`):

| Loại khái niệm cần truyền đạt | Cấu trúc thị giác & Hàm dựng tương ứng |
| :--- | :--- |
| **Nguyên nhân → Kết quả / Pipeline** | `drawFlowEdge` với gói dữ liệu phát sáng chạy nối giữa các nút `drawCard` hoặc `drawLiquidGlassCard` |
| **Trước vs. Sau / So sánh A vs. B** | Chia đôi sân khấu hoặc `drawBarChart` với hai màu nhấn tương phản |
| **Tăng trưởng / Sụp đổ theo thời gian** | `drawLineChart` có vùng tô gradient bên dưới + nhãn con số chạy theo đầu mũi đường |
| **Cơ chế tài chính / Thị trường** | `drawCandlestickChart` + đường trung bình động hoặc `drawDonutChart` |
| **Địa lý / Chuỗi cung ứng / Mạng lưới** | `drawWorldMap` + `lonLatToXY` + `drawRouteArc` + `drawMapPin` |
| **Kiến trúc hệ thống / Phần cứng đa lớp** | `drawIsoPrism` xếp chồng 2.5D hoặc mô hình Three.js tách lớp theo trục dọc |
| **Phần mềm / Quy trình CLI & Code** | `drawWindowChrome` với hiệu ứng gõ phím từng ký tự + zoom theo vị trí con trỏ |
| **Xác suất / Lãi kép / Mô phỏng số đông** | Mô phỏng 120 hạt bằng `createRng(seed)` phân loại xác định vào từng nhóm kết quả |

---

## 3. Thư Viện Hàm Vẽ Bổ Trợ Đã Kiểm Chứng Trong Runtime

- **Hiệu ứng vẽ tay & Điều tra (`sketch-fx.js`)**: `drawChalkStroke`, `drawSketchCircle`, `drawMarkerStroke`, `drawSketchCharacter`, `drawWatercolorWash`, `drawPaperCutout`, `drawPolaroidCard`, `drawRedYarn` (sợi chỉ đỏ nối bảng chứng cứ), `drawHalftoneDots`.
- **Hiệu ứng điện ảnh (`cinema-fx.js`)**: `computeBeatCamera`, `drawSpotlightBackdrop`, `drawBokehDust`, `drawLiquidGlassCard`, `drawEnergyConduit`, `drawImpactFlash`.
- **Vật thể 3D dựng sẵn (`three-helpers.js`)**: `createThreeStage` (kèm PMREM reflection môi trường studio không cần file `.hdr` ngoài), `build3DLaptop`, `build3DPhone`.
- **Shader nền (`shaders.js`)**: `createShaderBackdrop` với `GLSL_PREAMBLE`.
- **Hàm toán học & chuyển động (`motion.js`)**: `clamp`, `lerp`, `invLerp`, `remap`, `smoothstep`, `smootherstep`, `Easing`, `spring`, `stagger`, `springStagger`, `sceneWindow`, `createRng`, `noise2D`, `withAlpha`, `lerpColor`, `formatCompact`, `formatNumber`.
