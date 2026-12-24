# Layout Blueprints & Pattern Library (`skill-designer/layouts`)

> **Nguồn tham chiếu thực nghiệm**: Tổng hợp và chuẩn hóa từ các mẫu giao diện thực tế trên Pinterest (Website, Mobile App, Website/App Demo, Slide Demo 16:9, Product Roadmap, SaaS Analytics Dashboard, Kanban & User Flow Wireframe), ánh xạ trực tiếp lên hệ thống Design Tokens của `skill-designer` (Untitled UI PRO v5.0 + Bộ 3 màu nhận diện FPT: `#0054A6`, `#F26522`, `#009E49`).

---

## 1. BẢN ĐỒ CHỌN NHANH LAYOUT THEO BÀI TOÁN

| Nhu cầu thiết kế | Tài liệu tham chiếu | Khuôn bố cục khuyến nghị |
| :--- | :--- | :--- |
| **Landing Page / Website giới thiệu sản phẩm** | [01-website-landing-layouts.md](./01-website-landing-layouts.md) | Pill Navbar + Full-Bleed/Split Hero + Bottom 3-Zone Bento KPI Strip; Alternating SaaS Scroll Bands; Embedded Live-UI Demo |
| **Ứng dụng di động (iOS / Android App)** | [02-mobile-app-layouts.md](./02-mobile-app-layouts.md) | Top Greeting & Search + Active Highlight Card + 4-Col Pastel Grid + 4–5 Tab Bottom Nav; Detail/Booking Sticky Action Footer; Fintech Area Chart |
| **Slide thuyết trình / Pitch / Demo 16:9** | [03-slide-demo-layouts.md](./03-slide-demo-layouts.md) | Modular 2-Zone / 3-Zone 16:9 Deck; Cover Split Photo/Mockup; Oversized KPI Callouts; Numbered Step & Device Showcase |
| **Product Roadmap & Timeline (PO)** | [04-po-ba-workspace-layouts.md](./04-po-ba-workspace-layouts.md) | Quarterly Swimlane Matrix (có Progress Bar); Monthly Gantt (Preparation/Live sub-bars, Diamond Milestones, Today Line); Status Matrix |
| **SaaS Analytics & CRM Dashboard (PO/BA)** | [04-po-ba-workspace-layouts.md](./04-po-ba-workspace-layouts.md) | Left Sidebar + 4 KPI Summary Cards (kèm Delta Pill) + Asymmetric Chart Grid (Trend + Funnel + Sentiment Donut) + Actionable Table |
| **Quản lý công việc Kanban & Sprint (PO/PM)** | [04-po-ba-workspace-layouts.md](./04-po-ba-workspace-layouts.md) | Slim Icon Rail + View Switcher (`Kanban`/`List`) + 4 KPI Cards + 4-Col Kanban + Bottom Sprint Gantt + Team Workload Cards |
| **User Flow & Wireflow nghiệp vụ (BA)** | [04-po-ba-workspace-layouts.md](./04-po-ba-workspace-layouts.md) | Low-Fi Monochrome Wireframe + 1 Primary Accent; Two-Tier Page Sitemap & Numbered Flow Cards + Color-Coded Trigger Pills + BPMN Decision Diamonds |

---

## 2. NGUYÊN TẮC ÁP DỤNG DESIGN TOKENS CHO MỌI LAYOUT

1. **Tỷ lệ nền & khoảng trắng**: Ưu tiên nền sáng trung tính (`#FFFFFF`, `#F5F6FA`, `#F7F5EE`) hoặc nền phân lớp tối có kiểm soát tương phản WCAG AA (`>= 4.5:1` cho chữ thường, `>= 3:1` cho chữ lớn).
2. **Kỷ luật màu nhấn**: Giữ tối đa **1 màu nhấn hành động chính** (với FPT dùng FPT Blue `#0054A6` hoặc FPT Orange `#F26522` cho CTA nổi bật) + màu semantic (`#009E49` Success, Amber Warning, Red Error/High Priority) chỉ dùng cho trạng thái, delta KPI và điểm nhấn dữ liệu.
3. **Nhịp lưới & bo góc**: Bội số `4px / 8px` (`16px` / `24px` / `32px` gutter); `radius-md` (`8px`) cho nút/tag, `radius-lg` (`12px`) cho card, `radius-xl` (`16px`) cho container/modal, `radius-full` (`9999px`) cho pill badge và floating navbar.
4. **Tính khả quét (Scannability)**: Giới hạn mỗi màn hình dashboard/slide trong **3–4 tầng thị giác rõ ràng** (Header/Filter → Dải 4 KPI tóm tắt → Khối biểu đồ/bảng chính → Chi tiết phụ/Timeline), tránh nhồi chữ dạng đoạn văn dài.
