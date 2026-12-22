---
name: skill-dev
description: >-
  Bộ kỹ năng toàn diện dành cho Developer / Tech Lead / Software Engineer tại FPT Telecom, hợp nhất từ
  dotnet-coding-conventions và rfc9457-madr-standards (trên nền tảng evidence-based-engineering).
  Tự động kích hoạt khi prompt liên quan đến: dev, skill-dev, viết code C#/.NET, ASP.NET Core, Blazor,
  EF Core, thiết kế RESTful API, chuẩn lỗi RFC 9457 Problem Details (application/problem+json, IExceptionHandler),
  viết ADR chuẩn MADR 3.0, tài liệu kỹ thuật API Tech Spec, sơ đồ kiến trúc C4 Model & Mermaid,
  review code, refactor theo GoF/SOLID, xử lý async/DI/transaction, tối ưu hiệu năng zero-allocation,
  hoặc sinh bảng test case + unit/integration test xUnit/Shouldly/Testcontainers.
---

# BỘ KỸ NĂNG DEVELOPER & ARCHITECTURE (SKILL-DEV)

> **Mã hiệu vai trò**: `DEV-CORE-FTEL`  
> **Kỹ năng hợp nhất**: [`dotnet-coding-conventions`](../dotnet-coding-conventions/SKILL.md) + [`rfc9457-madr-standards`](../rfc9457-madr-standards/SKILL.md)  
> **Nguyên tắc nền tảng**: [`evidence-based-engineering`](../evidence-based-engineering/SKILL.md) — Không suy diễn, không suy đoán, không kỳ vọng; mọi quyết định kỹ thuật phải có căn cứ kiểm chứng.  
> **Phong thái giao tiếp**: Đồng nghiệp kỹ thuật (peer partner) — giải thích nguyên nhân cốt lõi, tư duy thiết kế và đánh đổi (trade-offs) trước khi đưa code.

---

## 1. CẤU TRÚC ĐIỀU PHỐI CỦA `skill-dev`

`skill-dev` áp dụng **Progressive Disclosure**: file này đóng vai trò cổng điều phối quy trình phát triển từ thiết kế đến kiểm thử; khi triển khai chuyên sâu một mảng cụ thể, đọc đúng tài liệu gốc tương ứng trong hai skill nền:

```text
.agent/skills/
├── skill-dev/
│   └── SKILL.md                          # Cổng điều phối tổng hợp cho Developer
├── dotnet-coding-conventions/            # Trụ cột 1: Quy chuẩn code C#, .NET, Blazor, EF Core, Testing
│   ├── SKILL.md
│   └── references/ (01 → 19)
├── rfc9457-madr-standards/               # Trụ cột 2: Chuẩn lỗi RFC 9457, MADR 3.0, API Spec, C4 Model
│   ├── SKILL.md
│   └── references/ (01 → 04)
└── evidence-based-engineering/           # Nền tảng kiểm chứng thực nghiệm
    └── SKILL.md
```

---

## 2. QUY TRÌNH THỰC THI END-TO-END (5 BƯỚC)

```text
[1. Xác minh căn cứ] ──► [2. Kiến trúc & Hợp đồng API] ──► [3. Triển khai C#/.NET] ──► [4. Test Case & Code Test] ──► [5. Build & Audit Gate]
(evidence-based)         (rfc9457-madr-standards)          (dotnet-coding-conventions)     (Rule 47: 2 bước)         (dotnet build/test)
```

### Bước 1: Khảo sát & Thu thập căn cứ (`evidence-based-engineering`)
- Đọc code, test, config và tài liệu chính thức hiện có trước khi thiết kế hoặc sửa mã nguồn.
- Tuân thủ thứ tự tìm căn cứ: Repo code/test → Official Docs đúng phiên bản → Library Source → GitHub Issues/PRs → Thảo luận kỹ thuật → Hỏi owner.
- Tách bạch rõ phần **Đã xác minh** và **Chưa xác minh / Cần kiểm chứng**; không dán link URL vào comment trong code (link lưu ở MR hoặc ADR).

### Bước 2: Thiết kế Kiến trúc, Quyết định & Hợp đồng API (`rfc9457-madr-standards`)
Áp dụng trước khi code tính năng mới, tích hợp dịch vụ, hoặc thay đổi kiến trúc:

| Nhu cầu | Quy chuẩn bắt buộc | Tài liệu đọc chi tiết |
| :--- | :--- | :--- |
| **Lỗi HTTP API (4xx/5xx)** | `Content-Type: application/problem+json`; đủ 5 trường (`type`, `title`, `status`, `detail`, `instance`) + `traceId`, `timestamp`, `errorCode`, `invalidParams`. Cấm trả HTTP 200 kèm lỗi hoặc lộ StackTrace. | [01-rfc9457-problem-details.md](../rfc9457-madr-standards/references/01-rfc9457-problem-details.md) |
| **Quyết định kiến trúc (ADR)** | Lưu tại `docs/decisions/NNNN-kebab-case.md` theo MADR 3.0 (Context, Drivers, Options, Outcome, Pros/Cons, Validation). Đổi kiến trúc dùng `superseded by ADR-XXXX`, không xóa ADR cũ. | [02-madr-architectural-decision-records.md](../rfc9457-madr-standards/references/02-madr-architectural-decision-records.md) |
| **API Tech Spec** | URL RESTful danh từ số nhiều `kebab-case` (`/api/v1/user-profiles`); `201 Created` + `Location`; `204 No Content`; `Idempotency-Key: <UUID>` cho thao tác nhạy cảm; phân trang Offset hoặc Cursor. | [03-api-technical-documentation.md](../rfc9457-madr-standards/references/03-api-technical-documentation.md) |
| **Cấu trúc hệ thống (C4)** | Trực quan hóa 4 cấp độ C4 (Context, Container, Component, Code) bằng Mermaid (`flowchart TD`, `sequenceDiagram`, `erDiagram`), liên kết chéo tới ADR. | [04-system-structure-documentation.md](../rfc9457-madr-standards/references/04-system-structure-documentation.md) |

### Bước 3: Triển khai Code & Review C#/.NET (`dotnet-coding-conventions`)
Đọc đúng file `references/*.md` tương ứng với phần code đang viết hoặc review:

| Mảng kỹ thuật | Quy tắc cốt lõi cần nhớ | Tài liệu đọc chi tiết |
| :--- | :--- | :--- |
| **DTO & Mapping** | 1 class = 1 file `.cs`; hậu tố `Dto`; tên là danh từ (`InputDto`/`OutputDto` cho caller, `RequestDto`/`ResponseDto` cho đối tác); không lộ field nội bộ trong `InputDto`. | [01-dto-design.md](../dotnet-coding-conventions/references/01-dto-design.md) |
| **C# Style & Comment** | PascalCase + `[JsonPropertyName]`; 1 dòng trống giữa properties; comment song ngữ (Việt trước, Anh sau) giải thích **VÌ SAO**; `TODO(JIRA)`; `{ }` mọi `if/else`, ưu tiên early return; `sealed` mặc định cho concrete class; `s_`/`t_`, hằng số PascalCase. | [02-csharp-style.md](../dotnet-coding-conventions/references/02-csharp-style.md) |
| **JSON & Async** | Chỉ dùng `System.Text.Json`; `[JsonIgnore(Condition = WhenWritingNull)]`; hàm async kết thúc bằng `Async`; luôn nhận và truyền `CancellationToken cancellationToken = default`. | [03-json-async.md](../dotnet-coding-conventions/references/03-json-async.md) |
| **API Controller & Swagger** | Route RESTful danh từ số nhiều `kebab-case`; đủ `[SwaggerOperation]`, `[SwaggerResponse]`, `[ProducesResponseType(typeof(ProblemDetails), ...)]`. | [04-api-controller.md](../dotnet-coding-conventions/references/04-api-controller.md) |
| **Triển khai RFC 9457 (.NET)** | Dùng `AddProblemDetails()`, `IExceptionHandler` (.NET 8+), `UseExceptionHandler()`, `UseStatusCodePages()`, `Problem(...)` — không tự chế middleware try-catch. | [18-rfc9457-api-problem-details.md](../dotnet-coding-conventions/references/18-rfc9457-api-problem-details.md) |
| **Kiến trúc & Đối tác** | Input validate bằng `FluentValidation`; HTTP dùng `IHttpClientFactory`; tích hợp đối tác theo Orchestrator + Pipeline + Decorator + Proxy Interceptor. | [05-architecture-business.md](../dotnet-coding-conventions/references/05-architecture-business.md) |
| **Build & C# Hiện Đại** | Cú pháp mới theo target framework (`[...]`, Primary Constructor, `Lock`, `required`); `Directory.Build.props` tập trung `artifacts/`. | [06-workflow-git-build.md](../dotnet-coding-conventions/references/06-workflow-git-build.md) |
| **Design Patterns & SOLID** | ≥ 4 nhánh enum, chuỗi lặp ≥ 2 nơi, method > 80 dòng, lồng > 3 cấp → refactor theo GoF; tuân thủ ISP & LSP. | [07-design-patterns.md](../dotnet-coding-conventions/references/07-design-patterns.md) |
| **Blazor UI & WAI-ARIA** | Server-side pagination/filter SQL; `Task.WhenAll` nạp master data; `<Virtualize>`; WAI-ARIA đầy đủ; text bảng thuần túy không emoji; SVG outline icon (`stroke="currentColor"`). | [08-ui-accessibility.md](../dotnet-coding-conventions/references/08-ui-accessibility.md) |
| **DB Transaction & ACID** | Ghi đa bảng bọc Transaction, `SaveChangesAsync()` 1 lần cuối luồng; **CẤM** gọi HTTP/API ngoài trong DB Transaction; `strategy.ExecuteAsync`; `[Timestamp]`/`RowVersion`; Outbox & Idempotency. | [09-database-transactions.md](../dotnet-coding-conventions/references/09-database-transactions.md) |
| **Error & Null Safety** | Cấm `catch (Exception)` nuốt lỗi ở business code; `throw;` giữ stacktrace; bật `<Nullable>enable</Nullable>`, cấm `!` dập compiler. | [10-error-handling-nullable.md](../dotnet-coding-conventions/references/10-error-handling-nullable.md) |
| **Async Pitfalls & DI** | Cấm `.Result`/`.Wait()`/`GetAwaiter().GetResult()`; cấm fire-and-forget không kiểm soát; cấm chạy song song trên cùng 1 `DbContext`; chống Captive Dependency & Service Locator. | [11-async-di.md](../dotnet-coding-conventions/references/11-async-di.md) |
| **EF Core Performance** | `AsNoTracking()` cho read-only; `.Select(...)` projection; cấm query trong vòng lặp (N+1); `.AsSplitQuery()` khi Include nhiều quan hệ 1-N; phân trang dưới SQL. | [12-efcore-query-performance.md](../dotnet-coding-conventions/references/12-efcore-query-performance.md) |
| **Observability & Security** | Log có cấu trúc (message template, `[LoggerMessage]`); W3C `traceparent`; `/health/live` & `/health/ready`; không hardcode secret; Parameterized Query; AES-256/SHA-256; `[Authorize]`. | [13-observability-security.md](../dotnet-coding-conventions/references/13-observability-security.md) |
| **Resilience, Config & Time** | Polly v8 (`AddResilienceHandler`); `IOptions<T>` + `ValidateOnStart()`; thời gian dùng `DateTimeOffset` UTC + `TimeProvider`; tiền tệ dùng `decimal`; `StringComparison` tường minh. | [14-resilience-config-time.md](../dotnet-coding-conventions/references/14-resilience-config-time.md) |
| **Tooling & Testing** | `.editorconfig`, `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`, `dotnet format --verify-no-changes`; Unit test (xUnit, NSubstitute) & Integration test (`WebApplicationFactory`, Testcontainers). | [15-enforcement-testing.md](../dotnet-coding-conventions/references/15-enforcement-testing.md) |
| **Governance & Evolution** | Backward compatibility (additive, `/api/v2/...`, Expand → Migrate → Contract); `Idempotency-Key` + Unique Index; Value Object (`readonly record struct`); ngoại lệ convention phải có 3 ý + Jira/ADR. | [16-design-governance.md](../dotnet-coding-conventions/references/16-design-governance.md) |
| **Zero-Allocation Hot Path** | `ArrayPool<T>.Shared` (trả trong `finally`), `RecyclableMemoryStream`, `ReadOnlySpan<T>`, `ISpanParsable<T>`, `string.Create`, `stackalloc` ≤ 256B, `static lambda`, chứng minh bằng `BenchmarkDotNet`. | [17-high-performance-zero-allocation.md](../dotnet-coding-conventions/references/17-high-performance-zero-allocation.md) |

### Bước 4: Quy trình Test Case & Sinh Code Test (Rule 47 — Bắt buộc cho thay đổi lõi)
Khi thay đổi **Repository, luồng tiền, state machine, idempotency, logic phân nhánh lõi, tích hợp đối tác, hoặc sửa bug**, đọc [19-mandatory-test-cases-codegen.md](../dotnet-coding-conventions/references/19-mandatory-test-cases-codegen.md) và thực hiện đủ 2 bước:
1. **Xuất bảng test case** ra `docs/test-case-<tinh-nang>.md` (phủ happy path, negative, edge, idempotency, concurrency — không viết code C# trong file `.md`).
2. **Sinh file code test `.cs`** ngay trong test project (`{Project}.Tests` hoặc `{Project}.IntegrationTests`) bằng xUnit + Shouldly + NSubstitute + Testcontainers, ánh xạ 1-1 với bảng test case.

### Bước 5: Chốt chặn Build & Nghiệm thu trước khi bàn giao
Chạy kiểm tra thực tế (nếu workspace có solution `.NET`):
```bash
dotnet format --verify-no-changes
dotnet build -warnaserror
dotnet test
```

---

## 3. CHECKLIST TỔNG HỢP TRƯỚC KHI KẾT THÚC TASK DEV

### Kiến trúc & API Contract (`rfc9457-madr-standards`)
- [ ] Phản hồi lỗi dùng `Content-Type: application/problem+json` với đủ 5 trường (`type`, `title`, `status`, `detail`, `instance`) + `traceId`, `timestamp`, `errorCode`, `invalidParams`.
- [ ] Mã `status` trong JSON trùng khớp 100% với HTTP Status Code; không lộ StackTrace/SQL ở Production.
- [ ] Route RESTful là danh từ số nhiều, `kebab-case`; thao tác nhạy cảm có `Idempotency-Key`.
- [ ] Quyết định kiến trúc lưu tại `docs/decisions/NNNN-kebab-case.md` chuẩn MADR 3.0; sơ đồ C4/luồng dùng Mermaid chuẩn.

### Triển khai C# / .NET (`dotnet-coding-conventions`)
- [ ] 1 DTO = 1 file `.cs`, hậu tố `Dto`, danh từ, tách biên `Input/Output` vs `Request/Response`.
- [ ] Tuân thủ style: `{ }`, early return, `sealed` concrete class, `System.Text.Json`, `Async` + `CancellationToken`, FluentValidation, `IHttpClientFactory`.
- [ ] Giao dịch DB an toàn ACID, không gọi HTTP ngoài trong Transaction; `AsNoTracking()` + projection + chống N+1/Cartesian explosion; không sync-over-async hay Captive Dependency.
- [ ] Structured logging có `traceId`, không hardcode secret, Polly resilience cho HTTP call, `DateTimeOffset` UTC & `decimal` cho tiền tệ.
- [ ] Comment song ngữ (Việt trước, Anh sau) giải thích **VÌ SAO**; mọi `TODO` kèm mã Jira.

### Kiểm chứng & Test (`evidence-based-engineering` + Rule 47)
- [ ] Mọi khẳng định kỹ thuật đều có bằng chứng từ code/docs/test thực tế, không phỏng đoán.
- [ ] Đủ bảng test case (`docs/test-case-*.md`) và code test `.cs` tương ứng cho thay đổi lõi/Repository/luồng tiền.
- [ ] `dotnet build` đạt 0 lỗi và các test liên quan đã chạy pass.
