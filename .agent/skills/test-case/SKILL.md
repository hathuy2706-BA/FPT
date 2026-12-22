---
name: test-case
description: >-
  Skill bắt buộc khi viết, tạo, review, hoặc rà soát test case / testcase / kịch bản kiểm thử.
  Auto-triggers whenever the prompt involves: test case, testcase, test scenario, QA, kiểm thử,
  acceptance criteria, happy path, negative case, edge case, idempotent test, UI test, API test,
  test coverage, test matrix, viết TC, bảng test case, QC.
  Tự động kích hoạt khi prompt tiếng Việt liên quan đến: viết test case, tạo testcase, viết kịch bản kiểm thử,
  liệt kê test case, review test case, bổ sung case còn thiếu, cover happy path / negative / edge case,
  sinh test case từ tài liệu đặc tả, từ ticket, hoặc từ summary yêu cầu.
  Agent MUST read this SKILL.md và tuân theo template + quy tắc trước khi sinh bất kỳ test case nào.
  Agent MUST luôn xuất kết quả test case cuối cùng ra một file .md trong thư mục docs/.
---

# Skill Viết Testcase

## ⚠️ Quy tắc bắt buộc về đầu ra (Output)

**Kết quả cuối cùng BẮT BUỘC phải được ghi ra một file `.md` trong thư mục `docs/`.**

- Đường dẫn: `docs/test-case-<ten-tinh-nang-hoac-ma-ticket>.md`
  - Ví dụ: `docs/test-case-xac-thuc-tai-khoan.md`, `docs/test-case-PAYMENT-1234.md`
  - Tên file dùng chữ thường, không dấu, nối bằng dấu `-` (kebab-case).
- Nếu thư mục `docs/` chưa tồn tại thì tạo mới.
- Nếu file đã tồn tại: hỏi người dùng muốn ghi đè hay tạo file mới với hậu tố `-v2`, `-v3`...
- KHÔNG chỉ in bảng test case ra chat rồi dừng lại. Việc tạo file `.md` là bước hoàn thành bắt buộc.
- Sau khi tạo file, báo lại cho người dùng đường dẫn file đã xuất.

### Cấu trúc file .md cần có

```markdown
# Test Case — <Tên tính năng / Mã ticket>

- **Phạm vi / Tham chiếu**: <Tên tính năng / Mã ticket>
- **Ngày tạo**: <yyyy-mm-dd>
- **Người tạo**: AI Agent

## Bảng Test Case

| TC Name | Expected | Note |
|---------|----------|------|
| ... | ... | ... |
```

Nếu có nhiều nhóm scenario, chia thành nhiều mục `## <Tên nhóm>` riêng, mỗi mục một bảng.

## Template

| TC Name | Expected | Note |
|---------|----------|------|
| | | |

## Quy tắc viết testcase

- **TC Name**: Luôn bắt đầu bằng **"Kiểm tra"** + mô tả scenario. Ví dụ: `Kiểm tra người dùng chưa thuộc nhóm hợp lệ truy cập xác thực`
- **Expected**: Kết quả mong đợi sau khi thực hiện
- **Note**: Ghi chú thêm nếu cần (edge case, điều kiện đặc biệt, cần confirm BA)

## Đầu vào để viết testcase

1. **Từ tài liệu đặc tả** — đọc phần Mô tả UI / Acceptance Criteria
2. **Từ Ticket yêu cầu** — đọc Description (Steps, Expected, Actual)
3. **Từ Summary yêu cầu** — suy luận các case happy path + negative

## Các loại testcase cần cover

- ✅ Happy path — luồng thành công
- ❌ Negative — luồng thất bại, lỗi
- 🔄 Edge case — giá trị biên, dữ liệu đặc biệt
- 🔁 Idempotent — thực hiện nhiều lần kết quả không đổi
- 📱 UI — hiển thị đúng design, ẩn/hiện đúng điều kiện
- 🔌 API — payload đúng, response đúng

## Ví dụ minh họa

### Nhóm 1 — Xác thực định danh trực tuyến

| TC Name | Expected | Note |
|---------|----------|------|
| Kiểm tra người dùng chưa đăng nhập tài khoản hợp lệ truy cập xác thực | Hiển thị popup yêu cầu đăng nhập tài khoản | |
| Kiểm tra tài khoản không thuộc đối tượng cần xác thực | Hiển thị thông báo không thuộc đối tượng cần xác thực | Cần confirm lại flow với BA |
| Kiểm tra người dùng chọn phương thức xác thực định danh | Hiển thị danh sách phương thức, chọn được phương thức mong muốn | Phương thức hiển thị theo cấu hình |
| Kiểm tra nhập số định danh đúng định dạng | Chuyển sang màn xác nhận chia sẻ thông tin | |
| Kiểm tra nhập số định danh sai định dạng | Hiển thị thông báo lỗi, không cho tiếp tục | |
| Kiểm tra người dùng xác nhận chia sẻ thông tin | Gọi API chia sẻ thành công, chuyển sang bước kiểm tra sinh trắc học | |
| Kiểm tra người dùng từ chối chia sẻ thông tin | Quay lại màn chọn phương thức xác thực | |
| Kiểm tra đối chiếu khuôn mặt thành công | Chụp ảnh thành công, chuyển sang bước đối soát dữ liệu | |
| Kiểm tra đối chiếu khuôn mặt thất bại | Hiển thị thông báo lỗi, cho phép thử lại | Ánh sáng kém, che mặt, ảnh không hợp lệ |
| Kiểm tra đối soát khớp dữ liệu | Hiển thị trạng thái cập nhật hồ sơ thành công | |
| Kiểm tra đối soát không khớp dữ liệu | Hiển thị trạng thái thất bại, hướng dẫn thử lại | |
| Kiểm tra cấu hình tắt phương thức xác thực | Phương thức đó không hiển thị trong danh sách | |

### Nhóm 2 — Điểm thưởng thành viên khi đăng nhập ứng dụng

| TC Name | Expected | Note |
|---------|----------|------|
| Kiểm tra đã đăng nhập web, chưa đăng nhập app, chưa theo dõi kênh OA → Đăng nhập app | `isMobileApp = TRUE`, `isSocialOA = FALSE` | Chỉ cập nhật `isMobileApp = TRUE` |
| Kiểm tra đã đăng nhập web, chưa đăng nhập app, đã theo dõi kênh OA → Đăng nhập app | `isMobileApp = TRUE`, `isSocialOA = TRUE` (giữ nguyên) | Đăng nhập app không reset `isSocialOA` |
| Kiểm tra đăng nhập app thành công → Kiểm tra dùng điểm thưởng | Cho phép sử dụng điểm thưởng | `isMobileApp = TRUE` là điều kiện đủ |
| Kiểm tra chưa đăng nhập app, chưa theo dõi kênh OA → Dùng điểm thưởng | Không cho phép sử dụng điểm thưởng | |
| Kiểm tra đăng nhập app nhiều lần liên tiếp | Trạng thái không thay đổi, vẫn cho phép dùng điểm thưởng | Idempotent |
