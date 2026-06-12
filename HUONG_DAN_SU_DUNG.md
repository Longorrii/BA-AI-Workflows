# Hướng Dẫn Sử Dụng BA-AI-Workflows

> Hướng dẫn này giúp bạn chạy hệ thống Multi-Agent BA trên các nền tảng AI phổ biến.

---

## Mục Lục

1. [Hiểu cách hệ thống hoạt động](#1-hiểu-cách-hệ-thống-hoạt-động)
2. [Chạy trên Claude (claude.ai)](#2-chạy-trên-claude-claudeai)
3. [Chạy trên ChatGPT](#3-chạy-trên-chatgpt)
4. [Chạy trên Cursor / Windsurf / VS Code](#4-chạy-trên-cursor--windsurf--vs-code)
5. [Quy trình làm việc từng bước](#5-quy-trình-làm-việc-từng-bước)
6. [Xuất tài liệu ra Word](#6-xuất-tài-liệu-ra-word)
7. [Mẹo và lưu ý](#7-mẹo-và-lưu-ý)

---

## 1. Hiểu Cách Hệ Thống Hoạt Động

Dự án này **không phải phần mềm chạy tự động** — đây là một bộ hướng dẫn (prompt framework) để bạn nạp vào AI, biến AI thành đội BA chuyên nghiệp gồm 9 agents:

```
BA-0  Orchestrator      → Điều phối, tổng hợp
BA-1  Intake Checker    → Kiểm tra đầu vào
BA-2  Requirement       → Viết Business Requirement
BA-3  Usecase           → Viết Use Case
BA-4  Flow Modeler      → Vẽ Business Flow
BA-5  URD/SRS Writer    → Viết đặc tả chức năng
BA-6  AC Writer         → Viết Acceptance Criteria
BA-7  Traceability      → Kiểm tra trace BR→UC→SRS→AC
BA-8  BA Reviewer       → Review toàn bộ package
```

**Bạn là người điều phối** — cung cấp input và ra lệnh cho từng agent theo thứ tự.

---

## 2. Chạy Trên Claude (claude.ai)

### Cách 1: Claude Projects (Khuyến nghị)

**Bước 1 — Tạo Project**

1. Vào [claude.ai](https://claude.ai) → Đăng nhập
2. Nhấn **"New Project"** (cần tài khoản Pro hoặc Team)
3. Đặt tên: `BA Multi-Agent`

**Bước 2 — Upload Knowledge**

Trong Project, chọn **"Add content"** → Upload các file sau:

```
core/CORE_SYSTEM.md
core/BA_AGENT_ROLES.md
core/BA_OUTPUT_CONTRACT.md
roles/BA_ROLE_CATALOG.md
roles/BA_ROLE_SELECTION_MATRIX.md
roles/BA_RACI.md
rules/BA_QUALITY_GATES.md
rules/BA_WRITING_RULES.md
rules/BA_DEFINITION_OF_DONE.md
rules/BA_DEFINITION_OF_READY.md
workflow/BA_END_TO_END_FLOW.md
workflow/BA_ORCHESTRATION_FLOW.md
```

**Bước 3 — Thiết lập System Prompt**

Trong phần **"Project Instructions"**, paste đoạn sau:

```
Bạn là một hệ thống Multi-Agent BA (Business Analyst) chuyên nghiệp.
Khi tôi giao việc, hãy:
1. Xác định agent nào phù hợp theo BA_ROLE_SELECTION_MATRIX.md
2. Thông báo rõ: "Đang kích hoạt [BA-X Tên Agent]"
3. Thực hiện đúng vai trò đó theo BA_AGENT_ROLES.md
4. Output theo đúng format trong các template
5. Ghi rõ open questions, assumptions, risks nếu có
6. Kết thúc bằng: "Sẵn sàng chuyển sang [BA-X tiếp theo]"

Ngôn ngữ: Tiếng Việt (có dấu hoặc không dấu đều được, nhất quán trong project).
```

**Bước 4 — Bắt đầu làm việc**

Gửi tin nhắn đầu tiên:

```
BA-0, tôi cần làm BA cho tính năng: [mô tả tính năng của bạn]
Hãy bắt đầu từ BA-1 Intake Checker.
```

---

### Cách 2: Claude.ai Thông Thường (Không cần Pro)

Mỗi lần chat mới, paste System Prompt + nội dung file core vào đầu conversation:

```
[Paste toàn bộ nội dung CORE_SYSTEM.md]
[Paste toàn bộ nội dung BA_AGENT_ROLES.md]
[Paste toàn bộ nội dung BA_ROLE_CATALOG.md]

---
Bây giờ hãy đóng vai hệ thống BA Multi-Agent.
Task: [mô tả của bạn]
```

> ⚠️ Nhược điểm: Phải paste lại mỗi lần mở chat mới.

---

## 3. Chạy Trên ChatGPT

### Cách 1: Custom GPTs (Tối ưu nhất)

Tạo **8 Custom GPT riêng biệt** cho từng agent:

**Bước 1 — Vào GPT Builder**

1. Vào [chatgpt.com](https://chatgpt.com) → Tài khoản Plus/Team
2. Nhấn **"Explore GPTs"** → **"Create"**

**Bước 2 — Cấu hình từng GPT**

Tạo lần lượt 8 GPT theo bảng sau:

| GPT Name | Instructions (paste vào ô Configure) |
|---|---|
| `BA-1 Intake Checker` | Paste nội dung `core/CORE_SYSTEM.md` + mô tả BA-1 trong `roles/BA_ROLE_CATALOG.md` |
| `BA-2 Requirement Analyst` | Paste nội dung `core/CORE_SYSTEM.md` + mô tả BA-2 |
| `BA-3 Usecase Analyst` | Paste nội dung `core/CORE_SYSTEM.md` + mô tả BA-3 |
| `BA-4 Flow Modeler` | Paste nội dung `core/CORE_SYSTEM.md` + mô tả BA-4 |
| `BA-5 URD/SRS Writer` | Paste nội dung `core/CORE_SYSTEM.md` + mô tả BA-5 |
| `BA-6 AC Writer` | Paste nội dung `core/CORE_SYSTEM.md` + mô tả BA-6 |
| `BA-7 Traceability` | Paste nội dung `core/CORE_SYSTEM.md` + mô tả BA-7 |
| `BA-8 BA Reviewer` | Paste nội dung `core/CORE_SYSTEM.md` + mô tả BA-8 |

**Bước 3 — Upload Knowledge cho mỗi GPT**

Trong tab **"Knowledge"** của mỗi GPT, upload các template liên quan:

- BA-1 → upload `templates/01_BA_INTAKE_TEMPLATE.md`
- BA-2 → upload `templates/03_BUSINESS_REQUIREMENT_TEMPLATE.md`
- BA-3 → upload `templates/04_USECASE_TABLE_TEMPLATE.md`
- BA-4 → upload `templates/05_BUSINESS_FLOW_TEMPLATE.md`
- BA-5 → upload `templates/06_URD_TEMPLATE.md` + `07_SRS_FUNCTION_TEMPLATE.md`
- BA-6 → upload `templates/08_ACCEPTANCE_CRITERIA_TEMPLATE.md`
- BA-7 → upload `templates/09_TRACEABILITY_MATRIX_TEMPLATE.md`
- BA-8 → upload tất cả các template

**Bước 4 — Quy trình làm việc**

```
Bạn → BA-1 GPT: "Kiểm tra intake cho tính năng X"
      ↓ Copy output
Bạn → BA-2 GPT: "Dùng intake này để viết requirement" + [paste output BA-1]
      ↓ Copy output
Bạn → BA-3 GPT: "Viết use case từ requirement này" + [paste output BA-2]
      ... tiếp tục đến BA-8
```

---

### Cách 2: ChatGPT Thông Thường

Dùng **1 chat duy nhất**, thay đổi vai trò bằng lệnh:

```
Bây giờ bạn là BA-1 Intake Checker.
[Paste nội dung BA-1 từ roles/BA_ROLE_CATALOG.md]
Task của tôi là: ...
```

Sau khi xong BA-1:

```
Tốt. Bây giờ chuyển sang BA-2 Requirement Analyst.
[Paste nội dung BA-2]
Dùng intake trên để viết requirement.
```

---

## 4. Chạy Trên Cursor / Windsurf / VS Code

Đây là cách **nhanh nhất** nếu bạn đang dùng AI coding tools.

**Bước 1 — Mở project trong editor**

```bash
# Mở project
code /Users/longorrii/Antigravity/BA-AI-Workflows
# hoặc
cursor /Users/longorrii/Antigravity/BA-AI-Workflows
```

**Bước 2 — Tạo file `.cursorrules` hoặc `.windsurfrules`**

Tạo file tại gốc project với nội dung:

```
Đây là hệ thống BA Multi-Agent. Khi tôi yêu cầu làm BA:
- Đọc core/CORE_SYSTEM.md để hiểu nguyên tắc
- Đọc roles/BA_ROLE_CATALOG.md để biết từng agent làm gì
- Đọc rules/BA_QUALITY_GATES.md trước khi output
- Dùng templates/ để format output
- Lưu output vào projects/<tên-project>/
```

**Bước 3 — Chat với AI trong editor**

```
@CORE_SYSTEM.md @BA_ROLE_CATALOG.md
Tôi cần làm BA cho tính năng [X].
Bắt đầu bằng BA-1 Intake Checker, lưu output vào projects/ten-project/01_BA_INTAKE.md
```

**Bước 4 — Đặt lệnh ngắn gọn theo từng stage**

```
BA-1: Kiểm tra intake, tạo 01_BA_INTAKE.md
BA-2: Từ intake trên, viết requirement → 02_BUSINESS_REQUIREMENTS.md
BA-3: Từ requirement, viết use case → 03_USECASE_BASELINE.md
... tiếp tục
```

---

## 5. Quy Trình Làm Việc Từng Bước

### Stage 1: Chuẩn bị Input

Trước khi bắt đầu, chuẩn bị sẵn:

- ✅ Mô tả tính năng/module cần làm BA (dù thô cũng được)
- ✅ Tên project, requester, deadline (nếu có)
- ✅ Tài liệu tham khảo: meeting notes, email, mockup, PRD cũ...

### Stage 2: Chạy Theo Thứ Tự

```
INPUT CỦA BẠN
     ↓
[BA-1] Intake Checker
→ Output: 01_BA_INTAKE.md
→ Gate: Scope rõ? OQ logged? → Tiếp tục

[BA-2] Requirement Analyst
→ Input: 01_BA_INTAKE.md
→ Output: 02_BUSINESS_REQUIREMENTS.md
→ Gate: BR có ID, source, priority?

[BA-3] Usecase Analyst
→ Input: 02_BUSINESS_REQUIREMENTS.md
→ Output: 03_USECASE_BASELINE.md
→ Gate: Mỗi UC có actor, flow, exception?

[BA-4] Flow Modeler (song song với BA-3 nếu requirement đã rõ)
→ Output: 04_BUSINESS_FLOW.md

[BA-5] URD/SRS Writer
→ Input: 02 + 03 + 04
→ Output: 05_URD_SRS_DRAFT.md

[BA-6] AC Writer
→ Input: 05_URD_SRS_DRAFT.md
→ Output: 06_ACCEPTANCE_CRITERIA.md

[BA-7] Traceability Controller
→ Input: 02 + 03 + 05 + 06
→ Output: 07_TRACEABILITY_MATRIX.md
→ Gate: 100% BR covered?

[BA-8] BA Reviewer
→ Input: Tất cả file trên
→ Output: 08_BA_REVIEW_LOG.md
→ Gate: Không còn P0? P1 đã log?

[BA-0] Đóng Handoff Package
→ Output: 09_HANDOFF_PACKAGE.md
→ Giao cho Dev / QA / PO
```

### Stage 3: Xử Lý Open Questions

Khi AI trả về open questions (OQ-001, OQ-002...):

1. **Hỏi PO/Stakeholder** để lấy câu trả lời
2. **Cập nhật file tương ứng** (BA-2 update RULE, BA-5 update SRS, BA-6 update AC)
3. **Chạy lại BA-7 và BA-8** sau khi update

---

## 6. Xuất Tài Liệu Ra Word

Sau khi có đủ file markdown, chạy script convert:

```bash
# Convert 1 project
python3 convert_to_word.py projects/ten-project

# Convert tất cả projects
python3 convert_to_word.py
```

File Word sẽ xuất hiện tại `projects/ten-project/word_output/`

> Yêu cầu: Python 3.x (đã cài Xcode Command Line Tools trên Mac)

---

## 7. Mẹo và Lưu Ý

### ✅ Nên làm

- **Bắt đầu bằng BA-1** dù input có vẻ đầy đủ — thường vẫn thiếu thông tin
- **Log tất cả OQ** thay vì tự ý điền giả định — AI hay tự điền nếu không nhắc
- **Dùng ID nhất quán** (BR-001, UC-001...) từ đầu để traceability dễ hơn
- **Review output BA-3** kỹ nhất — use case sai thì mọi thứ sau đều sai
- **Lưu file ngay** sau mỗi agent để có checkpoint rõ ràng

### ❌ Không nên

- Bỏ qua BA-1 vì nghĩ "input đã rõ rồi" → thường thiếu scope, assumption
- Chạy BA-7 và BA-8 sớm trước BA-5, BA-6 → trace sẽ không đủ
- Để AI tự quyết định thay PO (scope, business rule, priority) → phải log OQ
- Dùng 1 chat quá dài → AI "quên" context, output kém chính xác

### 💡 Prompt mẫu hiệu quả

**Khi bắt đầu:**
```
Tôi cần làm BA cho [tên tính năng].
Đây là input thô: [paste note/email/yêu cầu]
Hãy kích hoạt BA-1 Intake Checker và phân tích input này.
Output theo format trong templates/01_BA_INTAKE_TEMPLATE.md
```

**Khi chuyển agent:**
```
BA-1 xong. Đây là intake report:
[paste output]

Bây giờ kích hoạt BA-2 Requirement Analyst.
Viết business requirement từ intake trên.
```

**Khi AI thiếu thông tin:**
```
Với những thông tin chưa rõ, hãy ghi vào Open Questions
thay vì tự điền giả định. Format: OQ-XXX: [câu hỏi] - Owner: [PO/Security/Dev]
```

**Khi cần review:**
```
Đây là toàn bộ BA package:
[paste hoặc liệt kê các file]
Hãy kích hoạt BA-8 BA Reviewer và phân loại findings theo P0/P1/P2/P3.
```

---

## Tài Liệu Tham Khảo Trong Dự Án

| File | Mục đích |
|---|---|
| `START_HERE.md` | Điểm bắt đầu tổng quan |
| `core/CORE_SYSTEM.md` | Nguyên tắc hoạt động của hệ thống |
| `core/BA_AGENT_ROLES.md` | Định nghĩa 9 agents |
| `roles/BA_ROLE_CATALOG.md` | Chi tiết input/output/trigger từng agent |
| `roles/BA_ROLE_SELECTION_MATRIX.md` | Ma trận chọn agent theo tình huống |
| `workflow/BA_END_TO_END_FLOW.md` | Luồng 9 stage từ đầu đến cuối |
| `rules/BA_QUALITY_GATES.md` | 6 cổng kiểm tra chất lượng |
| `templates/` | 12 template tài liệu sẵn dùng |
| `projects/sample-ba-project/` | Ví dụ mẫu tham khảo |
| `projects/otp-login/` | Demo đầy đủ đã chạy |
| `convert_to_word.py` | Script xuất Word |
