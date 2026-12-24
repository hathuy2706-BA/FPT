# Mobile App UI Layouts (iOS / Android)

> Tổng hợp từ nhóm mẫu `"app design"` trên Pinterest.

---

## 1. CẤU TRÚC MÀN HÌNH CHÍNH (HOME / DISCOVERY HUB)

1. **Header cá nhân hóa + Thanh tìm kiếm**:
   - Hàng trên cùng: Lời chào / Tên người dùng + Avatar + Chuông thông báo.
   - Ngay bên dưới: Thanh tìm kiếm bo tròn (`radius-lg` hoặc `radius-full`) kèm nút lọc nhanh.
2. **Thẻ trạng thái nổi bật (Active Status Hero Card)**:
   - Một card màu thương hiệu (VD: Xanh cobalt `#2563EB` hoặc Gradient tím/xanh FPT `#0054A6`) hiển thị giao dịch/lịch hẹn/đơn hàng đang hoạt động gần nhất (tên đối tượng, ngày giờ, pill trạng thái `Confirmed`, nút hành động nhanh).
3. **Lưới phím tắt danh mục 4 cột (4-Column Pastel Icon Grid)**:
   - 4 ô vuông bo góc (`radius-lg`) nền pastel dịu nhẹ kèm icon rõ nét và nhãn 1–2 từ bên dưới (VD: `Internet`, `Camera`, `F-Safe`, `Thanh toán`).
4. **Danh sách trượt ngang & Danh sách dọc có phân tầng**:
   - Carousel ngang cho thẻ ảnh + trạng thái giờ mở cửa/đánh giá sao.
   - Danh sách dọc card trắng (`#FFFFFF` trên nền `#F5F6FA`) có tiêu đề, thông số phụ, giá tiền và điểm đánh giá.
5. **Thanh điều hướng đáy cố định (Bottom Navigation Bar)**:
   - Cố định **4 hoặc 5 tab** (`Home`, `Explore`, `Orders`/`Analytics`, `Profile`), biểu tượng rõ trạng thái Active/Inactive, chừa safe-area đáy cho thao tác vuốt trên thiết bị di động.

- **Tham chiếu thực tế**: [pin/981432943821482366](https://www.pinterest.com/pin/981432943821482366/), [pin/979884831447362967](https://www.pinterest.com/pin/979884831447362967/).

---

## 2. CẤU TRÚC MÀN HÌNH CHI TIẾT & ĐẶT LỊCH / THANH TOÁN (DETAIL & BOOKING FLOW)

- **Header ảnh + Thẻ thông tin tóm tắt**: Ảnh đại diện/sản phẩm ở trên, tên + phân loại + nút yêu thích.
- **Dải 4 chỉ số ngắn (4-Column Metric Bar)**: Chia đều 4 ô thông số tin cậy ngang hàng (VD: số khách hàng, năm kinh nghiệm, điểm đánh giá, lượt phản hồi).
- **Bộ chọn ngày ngang (7-Day Date Selector Strip)**: Hàng cuộn ngang chọn ngày, làm nổi bật ngày đang chọn bằng nền màu chủ đạo + chữ trắng.
- **Lưới khung giờ / tùy chọn dạng Pill (`2×3` hoặc `3×3` Pill Grid)**: Các nút giờ (`09:30 AM`, `10:00 AM`...) phân biệt rõ 3 trạng thái: mặc định (viền mảnh), đang chọn (nền thương hiệu), hết chỗ (mờ/disabled).
- **Bản đồ/Địa điểm xem trước thu gọn**: Khối preview vị trí trước bước xác nhận.
- **Sticky Bottom Action Bar**: Cố định ở đáy màn hình, bên trái hiển thị **Tổng chi phí rõ ràng** (`tabular-nums`), bên phải là nút CTA chính (`Đặt lịch` / `Thanh toán`).

---

## 3. CẤU TRÚC MÀN HÌNH TÀI CHÍNH / VÍ ĐIỆN TỬ (FINTECH & ANALYTICS MOBILE)

- **Thẻ số dư + Biểu đồ đường vùng (Area-Line Balance Card)**: Hiển thị số dư lớn (`tabular-nums`) + pill phần trăm tăng trưởng màu xanh lá (`+12.5%`) + đường sparkline mượt.
- **Hàng nút hành động nhanh dạng tròn**: 3–4 nút tròn kèm icon + nhãn ngắn (`Nạp tiền`, `Chuyển`, `Thanh toán`, `Lịch sử`).
- **Biểu đồ phân bổ chi tiêu**: Kết hợp Donut Chart + thanh tiến trình danh mục (`Progress Bar`) + danh sách giao dịch gần đây có icon thương hiệu bên trái và số tiền căn phải.
- **Widget nổi khi showcase thiết kế**: Khi trình bày portfolio hoặc UI demo cho mobile app, có thể đặt 2–4 khung iPhone hơi lệch tầng kèm 1–2 micro-widget nổi (`Toast xác nhận` hoặc `Thẻ nhịp chỉ số`) để thể hiện rõ tương tác chính.
- **Tham chiếu thực tế**: [pin/946107834232946841](https://www.pinterest.com/pin/946107834232946841/), [pin/1147292073901087410](https://www.pinterest.com/pin/1147292073901087410/), [pin/881157483366234533](https://www.pinterest.com/pin/881157483366234533/).
