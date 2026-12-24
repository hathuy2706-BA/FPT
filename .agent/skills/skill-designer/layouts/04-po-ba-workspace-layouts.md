# PO & BA Workspace Layouts (Roadmap, Dashboard, Kanban, Wireflow)

> Tổng hợp các khuôn mẫu giao diện chuyên biệt cho **Product Owner (PO)** và **Business Analyst (BA)** từ nghiên cứu thực tế trên Pinterest, giúp thiết kế công cụ quản trị, báo cáo điều hành, đặc tả luồng và prototype chuẩn Enterprise SaaS.

---

## 1. PRODUCT ROADMAP & TIMELINE UI (DÀNH CHO PO)

### Pattern 1A · Quarterly Swimlane Roadmap (Lộ trình theo Quý & Nhóm chức năng)
- **Cấu trúc cột**: Chia theo Quý (`Q1 Jan–Mar`, `Q2 Apr–Jun`, `Q3 Jul–Sep`, `Q4 Oct–Dec`).
- **Cấu trúc hàng (Swimlanes)**: Chia theo bộ phận hoặc phân hệ (`Design`, `Development`, `Marketing` hoặc `Webstore`, `Mobile`, `CRM`, `Infrastructure`).
- **Định danh thẻ (Roadmap Card Anatomy)**:
  - Dải chú giải màu (Legend) ở đỉnh bảng.
  - Đường nối mốc thời gian (Milestone connector line) có các chấm tròn đánh dấu checkpoint.
  - Mỗi thẻ trắng gồm: Tiêu đề tính năng + Mô tả phạm vi ngắn (tối đa 2 dòng) + **Thanh tiến độ % ở đáy thẻ** (`100%`, `80%`, `40%`, `20%`) hoặc thanh accent màu trạng thái ở cạnh trái/đáy.
- **Tham chiếu thực tế**: [pin/4601975203391884608](https://www.pinterest.com/pin/4601975203391884608/), [pin/639581584568400787](https://www.pinterest.com/pin/639581584568400787/), [pin/273453008615449589](https://www.pinterest.com/pin/273453008615449589/).

### Pattern 1B · Enterprise Gantt & Release Timeline (Theo dõi Tiến độ Phát hành)
- **Thanh điều hướng 2 tầng**: Tầng trên chuyển ngữ cảnh sản phẩm; tầng dưới chuyển chế độ xem (`Roadmap`, `List`, `Release view`, nút `+ Add release`, `Configuration`).
- **Lưới Gantt**:
  - Bên trái: Cây danh mục/nhóm có thể thu gọn/mở rộng (`Marketing team`, `Design team`, `Development team`).
  - Bên phải: Trục tháng (`December – May`), các thanh ngang phân màu theo sáng kiến/trạng thái, hỗ trợ **thanh lồng nhau** (VD: chia rõ giai đoạn `Preparation` và `Live`), **biểu tượng kim cương (Diamond Milestone)** tại điểm release, và **đường thẳng đứng `Today`** làm mốc đối chiếu hiện tại.
- **Tham chiếu thực tế**: [pin/581105158169815447](https://www.pinterest.com/pin/581105158169815447/), [pin/1145462486512209978](https://www.pinterest.com/pin/1145462486512209978/).

---

## 2. SAAS ANALYTICS & CRM EXECUTIVE DASHBOARD (DÀNH CHO PO / BA / DATA)

### Khung Bố Cục Chuẩn 4 Tầng (Modular Bento Workspace)
- **Khung điều hướng**: Left Sidebar cố định (`~240px–280px`, chia nhóm `MAIN MENU` và `GENERAL`) + Header trên cùng chứa thanh tìm kiếm toàn cục, bộ chọn khoảng thời gian (`Date Range Picker`), chuông thông báo và avatar người dùng.
- **Tầng 1 — Dải 4 KPI Summary Cards ngang hàng**:
  - 4 thẻ bằng nhau trên desktop (`grid-template-columns: repeat(4, 1fr)`).
  - Mỗi thẻ gồm: Icon tròn nền pastel ở góc + Nhãn chỉ số + **Con số chính lớn (`tabular-nums`)** + **Pill delta % so với kỳ trước** (xanh lá `#009E49` khi tăng tốt, đỏ khi cảnh báo/quá hạn).
- **Tầng 2 — Lưới biểu đồ bất đối xứng (2 hoặc 3 cột)**:
  - *Cột rộng (50%–65%)*: Biểu đồ xu hướng thời gian (Stacked/Grouped Bar Chart có tooltip nền tối khi hover, Area-Line Forecast có điểm đỉnh chú thích, hoặc **Stepped Pipeline Funnel** `Leads -> Qualified -> Proposal -> Negotiation -> Closed Won` kèm danh sách số lượng & giá trị `$` từng bước).
  - *Cột hẹp (35%–50%)*: Biểu đồ phân bổ (Donut Chart cảm xúc/nguồn traffic hiển thị % trung tâm) hoặc biểu đồ cột phụ.
- **Tầng 3 — Bảng dữ liệu chi tiết & Heatmap / Activity Stream**:
  - Bảng dữ liệu sạch (`Opportunities` / `Platform Performance`): cột `#`, tên, đối tượng, **Status Pill phân màu**, giá trị căn phải (`tabular-nums`), ngày đóng, xác suất `%`, avatar người phụ trách.
  - Có thể ghép đôi bảng với **Heatmap ma trận ngày × giờ** (mức độ đậm nhạt màu cam/xanh) hoặc danh sách sự kiện theo thời gian (`Scheduled Follow-ups` / `Activity Feed`).
- **Tham chiếu thực tế**: [pin/930204498049952195](https://www.pinterest.com/pin/930204498049952195/), [pin/1091489659728706329](https://www.pinterest.com/pin/1091489659728706329/), [pin/1091489659723130710](https://www.pinterest.com/pin/1091489659723130710/).

---

## 3. PROJECT MANAGEMENT KANBAN & TEAM WORKLOAD UI

- **Khung tổng thể**: Thanh icon rail mỏng bên trái + Header dự án (`Tên dự án`, Pill `In Progress`, thanh `% Complete`, nhóm avatar thành viên, bộ lọc `Filter`, `Group by Priority`, nút `+ New Task`) + chuyển chế độ `Kanban` / `List`.
- **Dải 4 KPI tóm tắt đầu trang**: `Total Tasks` / `In Progress` / `In Review` (hoặc `Overdue Tasks` tô đỏ cảnh báo) / `Completed`.
- **Bảng Kanban 4 cột (`TO DO`, `IN PROGRESS`, `IN REVIEW`, `COMPLETED`)**:
  - Mỗi card trắng nhỏ gọn chứa đủ 6 thành phần theo thứ tự quét mắt:
    1. Tag phân loại (`Design`, `Frontend`, `Backend`, `Security`, `DevOps`) + Pill độ ưu tiên (`High` đỏ/hồng, `Medium` hổ phách, `Low` xanh dương) hoặc `Completed` (xanh lá).
    2. Tiêu đề task rõ ràng (tối đa 2 dòng).
    3. Tiến độ subtask (`4/7`) kèm thanh progress bar mảnh.
    4. Footer thẻ: Avatar người làm + số comment/file đính kèm + hạn chót (`Due date`).
- **Khu vực bổ trợ phía dưới Kanban**:
  - **Docked Sprint Timeline**: Thanh Gantt ngang theo ngày cho các mốc sprint ngay bên dưới bảng Kanban.
  - **Team Workload Cards**: Thẻ từng thành viên kèm tỷ lệ tải công việc (`8/10 tasks · 80%`) giúp PO/PM cân bằng nguồn lực.
- **Tham chiếu thực tế**: [pin/1012817403730132870](https://www.pinterest.com/pin/1012817403730132870/), [pin/1112952126702051382](https://www.pinterest.com/pin/1112952126702051382/).

---

## 4. USER FLOW & WIREFLOW ARCHITECTURE (DÀNH CHO BA)

### Pattern 4A · Low-Fidelity Wireframe Blocks
- Dùng khung xám đơn sắc (`#6B7280` / `#E5E7EB`) với khối ảnh placeholder và thanh chữ skeleton.
- **Chỉ tô màu xanh dương (`#2563EB` / `#0054A6`) duy nhất cho nút CTA chính hoặc phần tử đang được kiểm tra tương tác**, giúp stakeholder tập trung vào luồng nghiệp vụ thay vì tranh cãi màu sắc sớm.

### Pattern 4B · Two-Tier Sitemap & Annotated User Flow (Thương mại điện tử / Portal)
- **Tầng trên (Page Sitemap)**: Chuỗi hộp trang tổng quan nối trái sang phải (`HOMEPAGE` → `SHOP` → `PRODUCT` → `CART` → `SIGN IN` → `CHECKOUT` → `PAYMENT` → `COMPLETE`).
- **Tầng dưới (Detailed User Flow)**:
  - Đánh số thứ tự tròn xanh (`1`–`8`) trên đỉnh mỗi thẻ màn hình mini.
  - Liệt kê các thành phần dọc bên trong thẻ; **tô pill màu xanh lá (`#009E49` / emerald) cho đúng hành động click kích hoạt chuyển trang** (VD: `Add to cart`, `Check out as guest`, `Online payment`).
  - Nối đường gấp khúc vuông góc (orthogonal elbow connector) xuất phát chính xác từ pill kích hoạt sang thẻ màn hình kế tiếp.

### Pattern 4C · Hybrid Wireframe + BPMN Decision Flowchart
- Kết hợp màn hình wireframe nhỏ với nút điều kiện hình thoi (`Logged?`, `Valid OTP?`, `Account?`), nhãn nhánh `Yes` / `No`, điểm kết thúc thành công (pill xanh lá) và thông báo lỗi (pill đỏ).
- **Tham chiếu thực tế**: [pin/1132233162600679625](https://www.pinterest.com/pin/1132233162600679625/), [pin/515943701072505530](https://www.pinterest.com/pin/515943701072505530/), [pin/260082947227023650](https://www.pinterest.com/pin/260082947227023650/), [pin/524036106653818172](https://www.pinterest.com/pin/524036106653818172/).
