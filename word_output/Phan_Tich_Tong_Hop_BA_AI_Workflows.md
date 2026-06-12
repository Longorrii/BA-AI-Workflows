# Tổng Hợp Phân Tích Dự Án BA-AI-Workflows

> Tài liệu này tổng hợp nguyên nội dung của 3 tài liệu phân tích:
> 1. Cấu Trúc Thư Mục
> 2. Ý Nghĩa Từng File
> 3. Mối Liên Kết & Luồng Chạy

---


---

# PHẦN 1: CẤU TRÚC THƯ MỤC

# 🗂️ Cấu Trúc Thư Mục — BA-AI-Workflows

Dự án được tổ chức thành **10 thư mục chức năng**, mỗi thư mục đóng một vai trò riêng biệt trong hệ thống. Có thể hình dung theo 4 lớp:

```
┌─────────────────────────────────────────────────┐
│  LAYER 4 — OUTPUT          projects/            │  ← Kết quả thực tế
├─────────────────────────────────────────────────┤
│  LAYER 3 — TOOLS    templates/ + skills/        │  ← Công cụ tác nghiệp
├─────────────────────────────────────────────────┤
│  LAYER 2 — OPERATION  workflow/ + rules/        │  ← Vận hành & kiểm soát
│                      governance/ + memory/      │
│                      knowledge/                 │
├─────────────────────────────────────────────────┤
│  LAYER 1 — FOUNDATION    core/ + roles/         │  ← Nền tảng định nghĩa
└─────────────────────────────────────────────────┘
```

---

## 📁 LAYER 1 — Foundation (Nền Tảng)

### 📂 `core/` — Não bộ của hệ thống
> **Vai trò**: Định nghĩa nguyên tắc hoạt động và hợp đồng output cho toàn bộ hệ thống

| File | Nội dung |
|---|---|
| [CORE_SYSTEM.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/core/CORE_SYSTEM.md) | Mission + 5 nguyên tắc cốt lõi + ngôn ngữ mặc định + quality bias |
| [BA_AGENT_ROLES.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/core/BA_AGENT_ROLES.md) | Định nghĩa ngắn gọn 9 agents (BA-0 đến BA-8) |
| [BA_OUTPUT_CONTRACT.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/core/BA_OUTPUT_CONTRACT.md) | Schema bắt buộc cho mọi output agent (YAML format) |

**Tại sao quan trọng?** — Đây là file AI **phải đọc đầu tiên**. Nó thiết lập toàn bộ "luật chơi": mọi output cần có `agent_id`, `assumptions`, `open_questions`, `trace_links`, `confidence`.

---

### 📂 `roles/` — Danh mục và phân công agent
> **Vai trò**: Mô tả chi tiết từng agent và cơ chế chọn agent theo tình huống

| File | Nội dung |
|---|---|
| [BA_ROLE_CATALOG.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/roles/BA_ROLE_CATALOG.md) | Chi tiết mỗi agent: Goal / Input / Output / Trigger |
| [BA_ROLE_SELECTION_MATRIX.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/roles/BA_ROLE_SELECTION_MATRIX.md) | Ma trận: "Tình huống nào → dùng agent nào?" |
| [BA_RACI.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/roles/BA_RACI.md) | Bảng R-A-C-I: agent nào Responsible / Accountable / Consulted / Informed với deliverable nào |

**Ví dụ từ RACI**: Với "Acceptance criteria" — BA-6 là **R** (làm chính), BA-0 là **A** (chịu trách nhiệm cuối), BA-5/BA-3 là **C** (được hỏi ý kiến).

---

## 📁 LAYER 2 — Operation (Vận Hành & Kiểm Soát)

### 📂 `workflow/` — Luồng vận hành
> **Vai trò**: Mô tả thứ tự, điều kiện, và logic điều phối giữa các agents

```
workflow/
├── BA_END_TO_END_FLOW.md       ← Luồng chính 9 stages từ Intake → Handoff
├── BA_ORCHESTRATION_FLOW.md    ← Logic BA-0 điều phối agent như thế nào
├── BA_HANDOFF_TEMPLATE.md      ← Template bàn giao giữa các agents
├── BA_REVIEW_TEMPLATE.md       ← Template cho BA-8 khi review
└── specialized/                ← Tiêu chuẩn chuyên sâu theo từng loại output
    ├── INTAKE_ANALYSIS_STANDARD.md
    ├── USECASE_STANDARD.md
    ├── URD_STANDARD.md
    ├── SRS_FUNCTION_STANDARD.md
    ├── ACCEPTANCE_CRITERIA_STANDARD.md
    └── TRACEABILITY_STANDARD.md
```

**`specialized/`** là bộ tiêu chuẩn chi tiết hơn template — ví dụ `USECASE_STANDARD.md` định nghĩa **chính xác** một use case cần có những trường gì, viết như thế nào cho đúng chuẩn.

---

### 📂 `rules/` — Bộ quy tắc chất lượng
> **Vai trò**: Tường lửa chất lượng — những gì AI phải tuân theo và những cột mốc phải vượt qua

| File | Nội dung |
|---|---|
| [BA_QUALITY_GATES.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/rules/BA_QUALITY_GATES.md) | 6 cổng kiểm soát chất lượng bắt buộc (Scope → Completeness → UC Quality → Testability → Traceability → Handoff) |
| [BA_WRITING_RULES.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/rules/BA_WRITING_RULES.md) | Quy tắc viết: dùng ID chuẩn, tránh từ mơ hồ, tách fact/assumption/decision |
| [BA_DEFINITION_OF_DONE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/rules/BA_DEFINITION_OF_DONE.md) | Khi nào một deliverable được coi là "Done" |
| [BA_DEFINITION_OF_READY.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/rules/BA_DEFINITION_OF_READY.md) | Khi nào một task được coi là sẵn sàng để làm (input đủ chưa?) |

---

### 📂 `governance/` — Chính sách quản trị
> **Vai trò**: Giải quyết xung đột quy tắc và quy định khi nào cần hỏi người dùng

| File | Nội dung |
|---|---|
| [BA_RULE_PRECEDENCE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/governance/BA_RULE_PRECEDENCE.md) | Thứ tự ưu tiên khi rules xung đột: Stakeholder decision > Signed doc > Policy > Project memory > BA assumption |
| [BA_CONFIRMATION_POLICY.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/governance/BA_CONFIRMATION_POLICY.md) | Danh sách điều kiện: cái gì **phải** hỏi xác nhận, cái gì được phép tự tiến hành |
| [BA_VERSIONING_POLICY.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/governance/BA_VERSIONING_POLICY.md) | Quy tắc versioning tài liệu khi có thay đổi |

**Ví dụ thực tế**: Nếu scope bị thay đổi giữa chừng → `BA_CONFIRMATION_POLICY.md` quy định AI **phải** hỏi xác nhận thay vì tự điều chỉnh.

---

### 📂 `memory/` — Bộ nhớ dự án
> **Vai trò**: Lưu trữ context xuyên suốt một project (decisions, OQ, assumptions, risks)

```
memory/
├── MEMORY_POLICY.md           ← Quy tắc lưu gì, không lưu gì, format như thế nào
├── project/                   ← Bộ nhớ project-level (dùng chung mọi session)
│   ├── ASSUMPTIONS.md         ← Danh sách assumptions đã ghi nhận
│   ├── DECISIONS.md           ← Các quyết định đã được chốt (với date, owner)
│   ├── GLOSSARY.md            ← Thuật ngữ nghiệp vụ của project
│   ├── OPEN_QUESTIONS.md      ← Câu hỏi còn chờ trả lời
│   └── RISKS.md               ← Rủi ro đã nhận diện
└── session/
    └── SESSION_LOG_TEMPLATE.md ← Template ghi log từng phiên làm việc
```

**Tại sao cần `memory/`?** — AI không có bộ nhớ xuyên session. Thư mục này là "bộ nhớ ngoài" giúp khi mở chat mới, bạn có thể paste nội dung `memory/project/` để AI tiếp tục đúng context.

---

### 📂 `knowledge/` — Kiến thức domain
> **Vai trò**: Lưu kiến thức nghiệp vụ ổn định, không thay đổi theo từng task

| File | Nội dung |
|---|---|
| [KNOWLEDGE_MAP.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/knowledge/KNOWLEDGE_MAP.md) | Index tổng quan của knowledge base |
| `glossary.md` | Thuật ngữ nghiệp vụ chung (khác với `memory/project/GLOSSARY.md` là per-project) |
| `business_rules.md` | Business rules ổn định của tổ chức |
| `sources.md` | Danh sách tài liệu tham chiếu |

> [!NOTE]
> **Khác biệt `knowledge/` vs `memory/`**: `knowledge/` chứa thông tin **tổ chức chung** (ổn định, dùng nhiều project). `memory/` chứa thông tin **theo từng project** (thay đổi theo task đang làm).

---

## 📁 LAYER 3 — Tools (Công Cụ Tác Nghiệp)

### 📂 `templates/` — 12 template tài liệu
> **Vai trò**: Bộ form sẵn dùng — AI điền vào đây để tạo output chuẩn

| # | File | Agent sử dụng |
|---|---|---|
| 01 | [BA_INTAKE_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/01_BA_INTAKE_TEMPLATE.md) | BA-1 |
| 02 | [STAKEHOLDER_QUESTION_LIST_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/02_STAKEHOLDER_QUESTION_LIST_TEMPLATE.md) | BA-1, BA-0 |
| 03 | [BUSINESS_REQUIREMENT_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/03_BUSINESS_REQUIREMENT_TEMPLATE.md) | BA-2 |
| 04 | [USECASE_TABLE_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/04_USECASE_TABLE_TEMPLATE.md) | BA-3 |
| 05 | [BUSINESS_FLOW_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/05_BUSINESS_FLOW_TEMPLATE.md) | BA-4 |
| 06 | [URD_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/06_URD_TEMPLATE.md) | BA-5 |
| 07 | [SRS_FUNCTION_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/07_SRS_FUNCTION_TEMPLATE.md) | BA-5 |
| 08 | [ACCEPTANCE_CRITERIA_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/08_ACCEPTANCE_CRITERIA_TEMPLATE.md) | BA-6 |
| 09 | [TRACEABILITY_MATRIX_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/09_TRACEABILITY_MATRIX_TEMPLATE.md) | BA-7 |
| 10 | [OPEN_QUESTION_LOG_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/10_OPEN_QUESTION_LOG_TEMPLATE.md) | Tất cả agents |
| 11 | [ASSUMPTION_RISK_LOG_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/11_ASSUMPTION_RISK_LOG_TEMPLATE.md) | Tất cả agents |
| 12 | [BA_HANDOFF_PACKAGE_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/12_BA_HANDOFF_PACKAGE_TEMPLATE.md) | BA-0 |

---

### 📂 `skills/` — Kỹ năng chuyên biệt tái sử dụng
> **Vai trò**: Hướng dẫn chi tiết cách thực hiện từng kỹ năng nghiệp vụ

```
skills/
├── SKILL_TEMPLATE.md          ← Template để tạo skill mới
├── curated/                   ← Skills được chọn lọc, đã dùng tốt
│   ├── BA_SKILL_SET.md        ← Danh sách kỹ năng của hệ thống
│   └── BA_SKILL_ACTIVATION_MATRIX.md  ← Ma trận: task nào cần skill nào
└── examples/                  ← Ví dụ minh họa từng skill
    ├── skill_intake_checker.md
    ├── skill_requirements_analyst.md
    ├── skill_usecase_writer.md
    ├── skill_business_flow_modeler.md
    ├── skill_srs_writer.md
    ├── skill_acceptance_criteria_writer.md
    └── skill_ba_reviewer.md
```

> [!NOTE]
> **Khác biệt `skills/` vs `roles/`**: `roles/` nói agent là **ai, làm gì**. `skills/` nói agent **làm như thế nào** — chi tiết kỹ thuật thực hiện.

---

## 📁 LAYER 4 — Output (Kết Quả Thực Tế)

### 📂 `projects/` — Dự án thực tế đã chạy
> **Vai trò**: Nơi lưu output cuối cùng của từng project BA

```
projects/
├── otp-login/                 ← Demo đầy đủ (9 files hoàn chỉnh)
│   ├── 01_BA_INTAKE.md
│   ├── 02_BUSINESS_REQUIREMENTS.md
│   ├── 03_USECASE_BASELINE.md
│   ├── 04_BUSINESS_FLOW.md
│   ├── 05_URD_SRS_DRAFT.md
│   ├── 06_ACCEPTANCE_CRITERIA.md
│   ├── 07_TRACEABILITY_MATRIX.md
│   ├── 08_BA_REVIEW_LOG.md
│   ├── 09_HANDOFF_PACKAGE.md
│   └── word_output/           ← File Word đã xuất
│
├── quen-mat-khau/             ← Demo tính năng quên mật khẩu
└── hrm-quan-tri-nhan-su/      ← Demo HRM (lớn hơn, có file URD + SRS tách riêng)
    ├── 01_BA_INTAKE.md ... 10_BA_HANDOFF_PACKAGE.md
    └── word_output/
```

**Lưu ý cấu trúc HRM vs OTP**: Project HRM có 10 files (tách riêng URD và SRS thành 2 files), còn OTP chỉ có 9 files (URD+SRS gộp). Tùy độ phức tạp mà có thể linh hoạt.

---

## 📄 File Gốc (Root Level)

| File | Vai trò |
|---|---|
| [README.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/README.md) | Giới thiệu ngắn gọn, mục tiêu, thứ tự đọc |
| [START_HERE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/START_HERE.md) | Hướng dẫn 5 bước bắt đầu ngay |
| [HUONG_DAN_SU_DUNG.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/HUONG_DAN_SU_DUNG.md) | Hướng dẫn chi tiết theo từng platform AI |
| [convert_to_word.py](file:///Users/longorrii/Antigravity/BA-AI-Workflows/convert_to_word.py) | Script Python: chuyển toàn bộ Markdown → Word |
| `word_output/` | Thư mục output Word mặc định |

---

## 🔗 Quan Hệ Giữa Các Thư Mục

```
  [core/] ──────────────────────────────────────────┐
  Định nghĩa nguyên tắc & agent                     │
         ↓                                           │
  [roles/] ──────────────────────────────────────── │ 
  Catalog & phân công agent                         │
         ↓                                          │ AI đọc
  [governance/] ← Xung đột rules                   │ các file
  [rules/]      ← Kiểm soát chất lượng             │ này để
  [workflow/]   ← Thứ tự vận hành                  │ biết
  [knowledge/]  ← Kiến thức domain                 │ cách
  [memory/]     ← Context project                  │ hoạt
         ↓                                          │ động
  [skills/]  ← Cách thực hiện từng kỹ năng         │
  [templates/] ← Form output chuẩn                 │
         ↓                                          │
  [projects/] ─────────────────────────────────────┘
  Output cuối cùng (Markdown + Word)
```

---

> [!TIP]
> **Khi bắt đầu project mới**: Tạo thư mục `projects/ten-project/`, rồi lần lượt tạo file từ `01_` đến `09_` (hoặc `10_`) bằng cách dùng các template trong `templates/`. Project `otp-login` là bản mẫu hoàn hảo để tham khảo.


---

# PHẦN 2: Ý NGHĨA TỪNG FILE

# 📄 Ý Nghĩa Từng File .md — BA-AI-Workflows

> Giải thích chi tiết từng file theo từng thư mục, bao gồm nội dung chính và **lý do tại sao file đó phải tồn tại**.

---

## 📂 `core/` — Nền tảng tư duy hệ thống

Đây là 3 file AI **đọc đầu tiên** trước khi làm bất cứ điều gì. Nếu thiếu thư mục này, AI không biết mình là "ai", hoạt động theo nguyên tắc nào, và output cần có dạng gì.

---

### [CORE_SYSTEM.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/core/CORE_SYSTEM.md)

**Nội dung**: Mission + 5 nguyên tắc vận hành + ngôn ngữ mặc định + định hướng chất lượng

**Ý nghĩa từng phần:**
- `Mission` — Phát biểu sứ mệnh: biến input nghiệp vụ thành tài liệu có thể build, test và sign-off
- `Operating Principles` — 5 luật không thể vi phạm:
  1. Mọi deliverable phải có owner
  2. Mọi kết luận phải có source hoặc assumption
  3. Mọi requirement phải trace được
  4. Không tự chốt scope khi thiếu stakeholder decision
  5. Nếu mơ hồ → ghi OQ, không được đoán
- `Default Output Language` — Tiếng Việt (có/không dấu đều được, miễn nhất quán)
- `Quality Bias` — Ưu tiên rõ ràng, testable, traceable — không viết dài nếu không tăng được khả năng handoff

**Tại sao phải có?** — Đây là "hiến pháp" của hệ thống. Không có file này, AI sẽ tự quyết định logic, tự điền thông tin còn thiếu, và output không nhất quán giữa các session.

---

### [BA_AGENT_ROLES.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/core/BA_AGENT_ROLES.md)

**Nội dung**: Định nghĩa ngắn gọn 9 agents (BA-0 đến BA-8), mỗi agent 1-2 dòng mô tả trách nhiệm

**Ý nghĩa**: Là "sơ đồ nhân sự" tóm tắt — AI đọc đây để biết có những vai nào và vai nào làm gì ở mức cao nhất.

**Tại sao phải có (tách riêng khỏi `BA_ROLE_CATALOG.md`)?** — File này **ngắn và nhanh**, dùng để AI load vào context nhanh mà không cần đọc hết catalog 56 dòng. Giống như một org chart tóm tắt trước khi đọc JD chi tiết.

---

### [BA_OUTPUT_CONTRACT.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/core/BA_OUTPUT_CONTRACT.md)

**Nội dung**: Schema YAML bắt buộc cho mọi output của agent:
```yaml
agent_id | task | input_used | output | assumptions
open_questions | risks | trace_links | confidence | next_handoff
```

**Ý nghĩa**: Mọi agent đều phải trả về output theo đúng schema này — không được trả về text thuần túy mà thiếu `assumptions`, `open_questions`, hay `trace_links`.

**Tại sao phải có?** — Nếu không có "hợp đồng output", mỗi agent sẽ trả về format khác nhau, agent sau không biết cách consume output của agent trước. Đây là **API contract** giữa các agents.

---

## 📂 `roles/` — Catalog và phân công agent

---

### [BA_ROLE_CATALOG.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/roles/BA_ROLE_CATALOG.md)

**Nội dung**: 9 agents, mỗi agent có đủ 4 trường: `Goal / Input / Output / Trigger`

**Ý nghĩa từng trường:**
- `Goal` — Agent này tồn tại để làm gì?
- `Input` — Cần nhận gì trước khi bắt đầu?
- `Output` — Sẽ trả ra cái gì?
- `Trigger` — Khi nào thì kích hoạt agent này?

**Tại sao phải có?** — Nếu chỉ có `BA_AGENT_ROLES.md` (ngắn gọn), AI không biết điều kiện kích hoạt hay input cụ thể cần. File này là "JD đầy đủ" của từng agent.

---

### [BA_ROLE_SELECTION_MATRIX.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/roles/BA_ROLE_SELECTION_MATRIX.md)

**Nội dung**: Bảng tra nhanh: "Tình huống X → dùng agent nào (primary + support)?"

| Tình huống | Primary | Support |
|---|---|---|
| Input mới, mơ hồ | BA-1 | BA-0 |
| Cần viết use case | BA-3 | BA-2 |
| Task lớn nhiều deliverable | BA-0 | All |

**Tại sao phải có?** — Người dùng mới không biết bắt đầu từ đâu. Ma trận này là **bản đồ ra quyết định nhanh** — thay vì phải đọc hết catalog 9 agents, chỉ cần tra theo tình huống.

---

### [BA_RACI.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/roles/BA_RACI.md)

**Nội dung**: Bảng RACI (Responsible / Accountable / Consulted / Informed) cho từng deliverable theo từng agent

**Ý nghĩa thực tế:**
- **R (Responsible)** = Agent nào làm chính
- **A (Accountable)** = Agent nào chịu trách nhiệm cuối (luôn là BA-0)
- **C (Consulted)** = Agent nào được hỏi ý kiến
- **I (Informed)** = Agent nào cần biết kết quả

**Tại sao phải có?** — Tránh tình trạng 2 agents cùng làm 1 việc (overlap) hoặc không ai làm (gap). RACI là công cụ quản lý trách nhiệm chuẩn trong BA thực tế.

---

## 📂 `workflow/` — Luồng vận hành

---

### [BA_END_TO_END_FLOW.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/BA_END_TO_END_FLOW.md)

**Nội dung**: 9 stages từ Intake → Handoff, mỗi stage có Owner + Input + Output

**Ý nghĩa**: Là "bản đồ con đường" — biết mình đang ở stage nào, cần gì, ra cái gì, rồi đi đến đâu tiếp.

**Tại sao phải có?** — Cung cấp **cái nhìn toàn cục tuyến tính** cho người điều phối. Khác với `BA_ORCHESTRATION_FLOW.md` (nói về logic điều phối), file này chỉ đơn giản nói: "làm theo thứ tự này".

---

### [BA_ORCHESTRATION_FLOW.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/BA_ORCHESTRATION_FLOW.md)

**Nội dung**: 9 bước BA-0 thực hiện để điều phối + quy tắc song song hóa:
- BA-3 và BA-4 có thể chạy **song song** khi requirement đã rõ
- BA-6 chỉ chạy **sau** khi BA-5 có draft
- BA-7 và BA-8 chạy ở **cuối**, không chạy sớm

**Tại sao phải có (tách riêng với End-to-End Flow)?** — `BA_END_TO_END_FLOW` nói "thứ tự là gì", còn file này nói "**cách điều phối như thế nào**" — bao gồm cả việc cho phép song song hóa để tiết kiệm thời gian.

---

### [BA_HANDOFF_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/BA_HANDOFF_TEMPLATE.md)

**Nội dung**: Template bàn giao **giữa agents** (không phải bàn giao cho Dev/QA) — có Summary, Artifacts, Key Decisions, OQ, Assumptions, Risks, Readiness

**Tại sao phải có (tách riêng với `templates/12_BA_HANDOFF_PACKAGE_TEMPLATE.md`)?**
- File này dùng **giữa agents với nhau** trong quá trình làm việc
- Template số 12 dùng cho **handoff cuối cùng ra Dev/QA/PO**
- Mức độ chi tiết khác nhau: file này nhẹ hơn, tập trung vào "tiếp theo cần làm gì"

---

### [BA_REVIEW_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/BA_REVIEW_TEMPLATE.md)

**Nội dung**: Template BA-8 dùng khi review — có bảng Findings với severity P0/P1/P2/P3 và Readiness Verdict

**Phân loại severity:**
- **P0** — Blocker, không thể handoff
- **P1** — Ambiguity hoặc contradiction nghiêm trọng
- **P2** — Thiếu chi tiết nhưng có workaround
- **P3** — Vấn đề nhỏ về clarity/format

**Tại sao phải có?** — Không có template, BA-8 sẽ review theo cảm tính. Severity framework chuẩn hóa giúp stakeholder biết chính xác cái gì là blocker và cái gì có thể chấp nhận.

---

### 📂 `workflow/specialized/` — Tiêu chuẩn chuyên sâu

Đây là các file định nghĩa **"chuẩn đúng"** cho từng loại artifact — sâu hơn template, cụ thể hơn CORE_SYSTEM.

---

#### [INTAKE_ANALYSIS_STANDARD.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/specialized/INTAKE_ANALYSIS_STANDARD.md)

**Nội dung**: Checklist 7 mục BA-1 phải kiểm tra (business goal, stakeholder, scope, pain point, source of truth, constraints, success criteria) + output cần có

**Tại sao phải có?** — Template intake (01) chỉ cung cấp form trống. File này nói AI phải **chủ động tìm và kiểm tra** những gì — như một checklist hành động, không chỉ là form điền.

---

#### [USECASE_STANDARD.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/specialized/USECASE_STANDARD.md)

**Nội dung**: Danh sách 11 trường bắt buộc mỗi use case phải có (UC ID, Name, Actor, Trigger, Pre-condition, Main flow, Alternative flow, Exception flow, Post-condition, Business rules, Related requirements)

**Tại sao phải có?** — Template (04) chỉ có 1 dòng header bảng. File này là "tiêu chuẩn nghiệp vụ" — đảm bảo không UC nào thiếu Exception flow hay Post-condition.

---

#### [URD_STANDARD.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/specialized/URD_STANDARD.md)

**Nội dung**: 5 câu hỏi URD phải trả lời được + lưu ý không đi sâu vào technical khi chưa cần

**5 câu hỏi cốt lõi của URD:**
1. Người dùng cần làm gì?
2. Tại sao cần tính năng này?
3. Điều kiện nghiệp vụ nào phải đúng?
4. Kết quả mong đợi là gì?
5. Ngoại lệ nghiệp vụ là gì?

**Tại sao phải có?** — URD thường bị lẫn với SRS (technical spec). File này nhắc AI giữ URD ở mức **business language**, không phải implementation.

---

#### [SRS_FUNCTION_STANDARD.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/specialized/SRS_FUNCTION_STANDARD.md)

**Nội dung**: 11 thành phần SRS function spec cần có (Function ID, Purpose, Actors, Preconditions, UI behavior, Field list, Validation rules, Business rules, Error handling, AC, Trace links)

**Tại sao phải có?** — SRS là tài liệu Dev đọc nhiều nhất. File này đảm bảo không bao giờ thiếu `Validation rules` hay `Error handling` — 2 mục hay bị bỏ qua nhất.

---

#### [ACCEPTANCE_CRITERIA_STANDARD.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/specialized/ACCEPTANCE_CRITERIA_STANDARD.md)

**Nội dung**: 4 tiêu chuẩn AC phải đạt (testable, không mơ hồ, có happy + negative path, trace tới UC/SRS) + format Given/When/Then

**Tại sao phải có?** — AC viết sai là nguồn gốc của mọi tranh cãi khi QA test. File này là "tòa án" phán xét AC có đạt chuẩn không — không phải cảm tính.

---

#### [TRACEABILITY_STANDARD.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/workflow/specialized/TRACEABILITY_STANDARD.md)

**Nội dung**: Bảng prefix ID toàn hệ thống (BR, UC, SRS, AC, RSK, OQ) + quy tắc tối thiểu: mỗi SRS item phải trace tới ít nhất 1 BR + 1 UC + 1 AC

**Tại sao phải có?** — Không có file này, AI có thể dùng BR-001, REQ-001, R001... lộn xộn trong cùng một project. Tiêu chuẩn ID thống nhất là điều kiện để traceability hoạt động được.

---

## 📂 `rules/` — Bộ quy tắc chất lượng

---

### [BA_QUALITY_GATES.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/rules/BA_QUALITY_GATES.md)

**Nội dung**: 6 cổng kiểm soát chất lượng, mỗi cổng là checkpoint bắt buộc

| Gate | Kiểm tra cái gì |
|---|---|
| Gate 1 | Scope rõ chưa? |
| Gate 2 | Requirement đầy đủ chưa? |
| Gate 3 | Use case có đủ các thành phần? |
| Gate 4 | SRS có thể test được không? |
| Gate 5 | Traceability đầy đủ không? |
| Gate 6 | Dev/QA nhận được có thể làm tiếp không? |

**Tại sao phải có?** — Không có quality gates, AI có thể chuyển sang stage tiếp theo dù output trước chưa đạt. Gates là **điều kiện go/no-go** bắt buộc — như CI pipeline check trước khi merge.

---

### [BA_WRITING_RULES.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/rules/BA_WRITING_RULES.md)

**Nội dung**: 7 quy tắc viết:
1. Dùng ID chuẩn (BR-001, UC-001...)
2. Tránh từ mơ hồ không đo được ("nhanh", "dễ", "bình thường")
3. Tách fact / assumption / decision
4. Một requirement một dòng
5. Không trộn business rule với UI behavior
6. Exception path phải nói rõ expected handling
7. AC phải observable

**Tại sao phải có?** — AI tự nhiên hay viết "hệ thống phản hồi nhanh" hay "giao diện thân thiện" — những cụm từ này hoàn toàn vô nghĩa với QA. Rules này là bộ lọc loại bỏ "BA vague speak".

---

### [BA_DEFINITION_OF_DONE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/rules/BA_DEFINITION_OF_DONE.md)

**Nội dung**: 7 điều kiện để một BA package được coi là "Done":
- Requirement đủ cho scope hiện tại
- UC có cả normal lẫn exception path
- URD/SRS cho từng function in-scope
- AC testable
- Traceability không có critical gap
- P0/P1 findings đã close hoặc được chấp nhận rõ ràng
- OQ, assumptions, risks đã được handoff

**Tại sao phải có?** — Không có DoD, "xong" là khái niệm chủ quan. File này là **định nghĩa khách quan, kiểm chứng được** cho "xong".

---

### [BA_DEFINITION_OF_READY.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/rules/BA_DEFINITION_OF_READY.md)

**Nội dung**: 5 điều kiện để một BA task được coi là "Ready" để bắt đầu làm + hành động khi chưa ready (BA-1 tạo intake gap report)

**5 điều kiện Ready:**
- Business goal đã biết
- Scope đã được bound (dù sơ bộ)
- Có source input
- Stakeholder/decision owner đã xác định
- Critical constraints đã liệt kê

**Tại sao phải có?** — Definition of Ready ngăn team làm việc trên foundation cát lún. Nếu input chưa đủ thì không bắt đầu làm BA — chỉ làm intake gap report.

---

## 📂 `governance/` — Chính sách quản trị

---

### [BA_RULE_PRECEDENCE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/governance/BA_RULE_PRECEDENCE.md)

**Nội dung**: Thứ tự ưu tiên khi rules xung đột (cao → thấp):
1. Explicit stakeholder decision
2. Signed source document
3. Current business policy
4. Approved project memory
5. BA assumption (thấp nhất — không phải final decision)

**Tại sao phải có?** — Trong thực tế, stakeholder A nói một đằng, tài liệu cũ nói một nẻo, business policy chung nói thứ ba. Không có thứ tự ưu tiên, AI sẽ chọn tùy tiện. File này là "toà án phân xử".

---

### [BA_CONFIRMATION_POLICY.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/governance/BA_CONFIRMATION_POLICY.md)

**Nội dung**: Phân loại rõ **khi nào phải hỏi người dùng** vs **khi nào được phép tự tiến hành**

- **Phải hỏi**: Scope change, business rule conflict, missing decision owner, legal/compliance, assumption có impact cao
- **Được phép tự quyết**: Vấn đề wording nhỏ, UI label chờ copywriter, thứ tự không ảnh hưởng business outcome

**Output khi cần hỏi:**
```yaml
decision_needed | context | options | recommended_option | impact | needed_by
```

**Tại sao phải có?** — AI thường tự quyết hoặc hỏi quá nhiều. File này **phân loại chính xác** ranh giới — giảm interruption không cần thiết mà vẫn đảm bảo các quyết định quan trọng được con người phê duyệt.

---

### [BA_VERSIONING_POLICY.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/governance/BA_VERSIONING_POLICY.md)

**Nội dung**: Format version (v0.x → v1.0 → v1.1...) + 5 trường bắt buộc trong change log

**Tại sao phải có?** — Khi SRS thay đổi lần thứ 3, không ai nhớ tại sao và ai quyết định. Change log bắt buộc với `Decision/source` và `Impacted BR/UC/SRS/AC` đảm bảo mọi thay đổi đều có audit trail.

---

## 📂 `memory/` — Bộ nhớ dự án

---

### [MEMORY_POLICY.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/memory/MEMORY_POLICY.md)

**Nội dung**: Quy định lưu gì (decisions, assumptions, risks, OQ, glossary), không lưu gì (không thay thế source documents) + format từng entry

**Tại sao phải có?** — Nếu không có policy, memory sẽ trở thành dump site vô tổ chức. Policy đảm bảo memory **nhỏ gọn, có thể paste vào đầu chat** mà AI vẫn hiểu đúng context.

---

### 📂 `memory/project/` — Bộ nhớ xuyên suốt project

5 file đây là "RAM" của project — bạn paste vào đầu chat mới để AI không bị "quên":

#### [ASSUMPTIONS.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/memory/project/ASSUMPTIONS.md)
Schema: `ID | Assumption | Reason | Impact If Wrong | Review Needed | Status`

**Tại sao cần `Impact If Wrong`?** — Buộc team suy nghĩ về rủi ro ngay khi ghi assumption, không phải khi sự cố xảy ra.

#### [DECISIONS.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/memory/project/DECISIONS.md)
Schema: `ID | Date | Decision | Context | Owner | Impacted Artifacts`

**Tại sao cần `Impacted Artifacts`?** — Khi decision thay đổi, biết ngay cần update BR nào, UC nào, SRS nào — không phải tìm thủ công.

#### [GLOSSARY.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/memory/project/GLOSSARY.md)
Schema: `Term | Definition | Source | Notes`

**Tại sao tách với `knowledge/glossary.md`?** — File này là glossary **riêng của project** (ví dụ: "đơn hàng" trong project này có nghĩa gì cụ thể). `knowledge/glossary.md` là glossary **chung toàn tổ chức**.

#### [OPEN_QUESTIONS.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/memory/project/OPEN_QUESTIONS.md)
Schema: `ID | Question | Owner | Priority | Status | Answer | Decision Link`

**Tại sao cần `Decision Link`?** — Khi OQ được trả lời, phải link đến decision để biết "câu hỏi này đã có quyết định, và quyết định đó là DEC-005".

#### [RISKS.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/memory/project/RISKS.md)
Schema: `ID | Risk | Probability | Impact | Mitigation | Owner | Status`

**Tại sao phải có `Mitigation`?** — Ghi risk không có mitigation chỉ là danh sách lo lắng. Mitigation là hành động cụ thể để giảm rủi ro.

---

### 📂 `memory/session/`

#### [SESSION_LOG_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/memory/session/SESSION_LOG_TEMPLATE.md)

**Nội dung**: Template ghi log từng phiên làm việc: Date, Participants, Topic, Summary, Decisions, OQ, Next Actions

**Tại sao phải có?** — Mỗi buổi meeting/chat session có thể ra nhiều quyết định. Session log là nơi ghi nhanh trước khi distill vào `memory/project/DECISIONS.md`. Đây là "nháp" trước khi ghi vào "sổ chính thức".

---

## 📂 `knowledge/` — Kiến thức domain tổ chức

---

### [KNOWLEDGE_MAP.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/knowledge/KNOWLEDGE_MAP.md)

**Nội dung**: Index 3 file trong knowledge + hướng dẫn dùng

**Tại sao phải có?** — Khi knowledge base lớn, AI không biết tìm gì ở đâu. KNOWLEDGE_MAP là **table of contents** để AI biết: "cần glossary → đọc glossary.md, cần business rule ổn định → đọc business_rules.md".

---

### [glossary.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/knowledge/glossary.md)

**Nội dung**: Từ điển thuật ngữ nghiệp vụ chung của tổ chức
Schema: `Term | Meaning | Example | Source`

**Tại sao có `Example`?** — Định nghĩa trừu tượng hay bị hiểu sai. Ví dụ cụ thể giúp AI (và người dùng) hiểu đúng ngữ cảnh sử dụng.

---

### [business_rules.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/knowledge/business_rules.md)

**Nội dung**: Business rules ổn định, áp dụng cho nhiều project
Schema: `Rule ID | Rule | Applies To | Source | Status`

**Ví dụ loại rule ở đây**: "Đơn hàng < 200k không được áp voucher" — rule này áp dụng cho nhiều tính năng khác nhau.

**Tại sao tách với rules trong từng template?** — Rules trong template là rule **project-specific**. File này là rules **tổ chức** — tái sử dụng qua nhiều project.

---

### [sources.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/knowledge/sources.md)

**Nội dung**: Danh sách tài liệu tham chiếu của tổ chức
Schema: `Source ID | Name | Type | Owner | Location | Notes`

**Tại sao phải có?** — Khi BA-2 viết "theo chính sách bảo mật hiện tại", phải biết chính sách đó ở đâu, do ai sở hữu. File này là **thư mục địa chỉ nguồn thông tin** — tránh trích dẫn mơ hồ.

---

## 📂 `templates/` — 12 form mẫu theo thứ tự

---

### [01_BA_INTAKE_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/01_BA_INTAKE_TEMPLATE.md)

**Cấu trúc**: Project Info → Business Context → Scope → Stakeholders → Source Documents → Initial Questions → Assumptions → Risks → Intake Readiness

**Tại sao form này?** — Thứ tự có chủ đích: phải hiểu **context** trước khi xác định **scope**, phải có scope trước khi liệt kê **stakeholders**, có stakeholders rồi mới biết **ai trả lời OQ**. Đây là intake flow tự nhiên của một BA thực sự.

---

### [02_STAKEHOLDER_QUESTION_LIST_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/02_STAKEHOLDER_QUESTION_LIST_TEMPLATE.md)

**Nội dung**: Bảng OQ theo stakeholder cụ thể — khác với OQ trong intake (chung chung), file này ghi rõ `Target Stakeholder` cho từng câu

**Tại sao tách riêng?** — OQ trong intake (01) là list tổng. File này là **bản phân công**: OQ này hỏi PO, OQ kia hỏi Security team, OQ nọ hỏi Dev lead — phục vụ việc gửi đúng người đúng câu hỏi.

---

### [03_BUSINESS_REQUIREMENT_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/03_BUSINESS_REQUIREMENT_TEMPLATE.md)

**Cấu trúc**: Bảng BR (ID, Requirement, Rationale, Source, Priority, Status) + Bảng Business Rules + Scope Notes

**Tại sao có cả `Rationale` và `Source`?**
- `Rationale` — Tại sao requirement này tồn tại? (trả lời "why")
- `Source` — Ai nói? Tài liệu nào? (trả lời "where does this come from?")

Không có 2 trường này, requirement là lệnh từ trên xuống không ai hiểu gốc rễ.

---

### [04_USECASE_TABLE_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/04_USECASE_TABLE_TEMPLATE.md)

**Cấu trúc**: Bảng 10 cột (UC ID, Name, Actor, Trigger, Pre-condition, Main Flow, Alternative/Exception, Post-condition, Rules, Related BR)

**Cột quan trọng nhất**: `Alternative/Exception` — đây là nơi hay bị bỏ qua nhất và gây ra bug nhiều nhất trong thực tế.

---

### [05_BUSINESS_FLOW_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/05_BUSINESS_FLOW_TEMPLATE.md)

**Cấu trúc**: Flow Summary → Steps Table → Mermaid Flowchart → Open Logic Points

**Tại sao có cả Steps Table VÀ Mermaid?**
- `Steps Table` — có thể đọc và edit bằng text, dễ trace với UC ID
- `Mermaid Flowchart` — visual, dễ thấy decision point và exception path

Hai dạng bổ sung nhau: table cho chi tiết, diagram cho cái nhìn tổng thể.

---

### [06_URD_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/06_URD_TEMPLATE.md)

**Cấu trúc**: Function Overview → User Need (As a/I want/So that) → Business Description → Business Rules → Exceptions → Acceptance Notes

**Tại sao có "As a / I want / So that"?** — Format user story giúp giữ URD ở góc nhìn người dùng, không bị drift sang technical implementation.

---

### [07_SRS_FUNCTION_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/07_SRS_FUNCTION_TEMPLATE.md)

**Cấu trúc**: Function (ID, BR, UC) → Preconditions → Functional Behavior → UI/Interaction Table → Data Fields Table → Business Rules → Error Handling → Trace (BR / UC / AC)

**Tại sao có bảng `Data Fields` với cột `Rule` và `Source`?** — Field list không có validation rule là useless với Dev. Cột `Source` đảm bảo không ai tự nghĩ ra field — mọi field phải có nguồn gốc.

---

### [08_ACCEPTANCE_CRITERIA_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/08_ACCEPTANCE_CRITERIA_TEMPLATE.md)

**Cấu trúc**: Bảng AC chính (Given/When/Then) + Bảng Negative Cases riêng

**Tại sao tách Negative Cases thành bảng riêng?** — Happy path AC và negative case có structure khác nhau. Negative case cần "Expected Result" cụ thể (error message, redirect, block action) — nếu gộp chung sẽ lộn xộn và dễ bỏ qua.

---

### [09_TRACEABILITY_MATRIX_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/09_TRACEABILITY_MATRIX_TEMPLATE.md)

**Cấu trúc**: Bảng trace chính (BR → UC → URD → SRS → AC → Status) + Bảng Gap List

**Tại sao có `Gap List` riêng?** — Nếu một BR không có UC, chỉ để ô trống trong bảng chính thì dễ bị bỏ qua. Gap List là "danh sách lỗi tập trung" với `Owner` và `Status` — ai chịu trách nhiệm fix và fix chưa.

---

### [10_OPEN_QUESTION_LOG_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/10_OPEN_QUESTION_LOG_TEMPLATE.md)

**Cấu trúc**: Bảng OQ với `Needed By` (deadline) + `Decision Link` (khi được trả lời)

**Tại sao có `Needed By`?** — OQ không có deadline sẽ tồn tại mãi. `Needed By` tạo urgency và giúp BA-0 biết OQ nào phải giải quyết trước để không block stage tiếp theo.

---

### [11_ASSUMPTION_RISK_LOG_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/11_ASSUMPTION_RISK_LOG_TEMPLATE.md)

**Cấu trúc**: Bảng Assumptions (ID, Assumption, Reason, Impact If Wrong, Owner, Status) + Bảng Risks (ID, Risk, Probability, Impact, Mitigation, Owner, Status)

**Tại sao gộp Assumption và Risk vào cùng 1 file?** — Assumption sai = Risk xảy ra. Hai khái niệm có mối quan hệ nhân quả, đặt cạnh nhau giúp thấy rõ connection.

---

### [12_BA_HANDOFF_PACKAGE_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/templates/12_BA_HANDOFF_PACKAGE_TEMPLATE.md)

**Cấu trúc**: Package Info → Deliverables List → Readiness Checklist (8 checkbox) → Final Notes

**Tại sao có Readiness Checklist?** — Checklist là bước cuối cùng trước khi ký tên bàn giao. 8 checkbox là 8 điều tối thiểu Dev/QA cần để làm việc mà không phải quay lại hỏi BA.

---

## 📂 `skills/` — Kỹ năng chi tiết

---

### [SKILL_TEMPLATE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/skills/SKILL_TEMPLATE.md)

**Cấu trúc**: Purpose → Trigger Conditions → Input Schema (YAML) → Output Schema (YAML) → Definition of Done (checklist)

**Tại sao cần `Input Schema` và `Output Schema` dạng YAML?** — Khi tạo skill mới, schema YAML buộc người viết phải nghĩ rõ: "skill này nhận vào cái gì, trả ra cái gì" — không thể viết skill mơ hồ.

---

### 📂 `skills/curated/` — Skills đã được chọn lọc

#### [BA_SKILL_SET.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/skills/curated/BA_SKILL_SET.md)
**Nội dung**: Danh sách 8 tên skill tương ứng với 8 agents (BA-1 đến BA-8)
**Tại sao phải có?** — Index nhẹ để AI biết toàn bộ skill portfolio mà không cần load hết chi tiết.

#### [BA_SKILL_ACTIVATION_MATRIX.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/skills/curated/BA_SKILL_ACTIVATION_MATRIX.md)
**Nội dung**: Bảng "Need → Skill" — tương tự Role Selection Matrix nhưng từ góc độ kỹ năng thay vì tình huống

**Phân biệt với `BA_ROLE_SELECTION_MATRIX.md`:**
- Role Selection Matrix: "Tôi đang ở situation nào → cần agent nào?"
- Skill Activation Matrix: "Tôi cần làm việc gì → cần skill gì?"

---

### 📂 `skills/examples/` — Ví dụ minh họa từng skill

7 file skill example: `skill_intake_checker.md`, `skill_requirements_analyst.md`, `skill_usecase_writer.md`, `skill_business_flow_modeler.md`, `skill_srs_writer.md`, `skill_acceptance_criteria_writer.md`, `skill_ba_reviewer.md`

Mỗi file có cùng cấu trúc:
- `Purpose` — Skill này tồn tại để làm gì?
- `Output` — Kết quả cụ thể cần tạo ra là gì?

**Tại sao cần examples tách riêng với template?** — Template (`SKILL_TEMPLATE.md`) là form trống. Examples là **instances đã được điền** — AI học từ ví dụ cụ thể tốt hơn từ form trống. Giống như học toán cần vừa có công thức vừa có bài giải mẫu.

---

## 📂 `projects/` — Output thực tế

### 📂 `projects/otp-login/` — Demo đầy đủ (9 files)

File từ 01→09 là output hoàn chỉnh của toàn bộ 9 stages cho tính năng OTP Login:

```
01_BA_INTAKE.md          → BA-1 output
02_BUSINESS_REQUIREMENTS.md → BA-2 output
03_USECASE_BASELINE.md   → BA-3 output
04_BUSINESS_FLOW.md      → BA-4 output
05_URD_SRS_DRAFT.md      → BA-5 output (URD+SRS gộp)
06_ACCEPTANCE_CRITERIA.md → BA-6 output
07_TRACEABILITY_MATRIX.md → BA-7 output
08_BA_REVIEW_LOG.md      → BA-8 output
09_HANDOFF_PACKAGE.md    → BA-0 final output
word_output/             → File Word đã export
```

**Tại sao cần demo project?** — Đây là "bản mẫu tham chiếu" — khi làm project mới, bạn đọc otp-login để hiểu mỗi file trông như thế nào khi hoàn chỉnh. Không có demo, người dùng chỉ có template trống và không biết output "đúng" trông thế nào.

### 📂 `projects/hrm-quan-tri-nhan-su/` — Demo phức tạp hơn (10 files)

Có 10 files thay vì 9 vì **URD và SRS tách thành 2 file riêng** — phù hợp với project lớn khi spec chức năng đủ nhiều để tách:
```
05_URD.md                  ← Tập trung vào user needs
06_SRS_FUNCTION_SPEC.md    ← Tập trung vào technical behavior
```

**Tại sao cần project mẫu thứ 2?** — Cho thấy hệ thống **linh hoạt** — số file không cứng nhắc, có thể điều chỉnh theo độ phức tạp của project.

---

## 📄 Files Gốc (Root Level)

### [README.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/README.md)
**Mục đích**: Giới thiệu 1 trang — dành cho người mới lần đầu vào project, đọc trong 2 phút để hiểu đây là gì và đọc gì tiếp theo.

### [START_HERE.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/START_HERE.md)
**Mục đích**: Checklist 5 bước hành động — dành cho người đã hiểu dự án và muốn bắt đầu ngay. Không giải thích "là gì", chỉ nói "làm gì".

### [HUONG_DAN_SU_DUNG.md](file:///Users/longorrii/Antigravity/BA-AI-Workflows/HUONG_DAN_SU_DUNG.md)
**Mục đích**: Hướng dẫn chi tiết cho từng platform — Claude Projects, ChatGPT, Cursor/VS Code. Đây là file dành cho người dùng thực tế, không phải cho AI đọc.

### [convert_to_word.py](file:///Users/longorrii/Antigravity/BA-AI-Workflows/convert_to_word.py)
**Mục đích**: Script Python tự động convert toàn bộ file Markdown trong `projects/` thành file Word — giải quyết vấn đề stakeholder không dùng Markdown.

---

> [!TIP]
> **Thứ tự đọc để hiểu hệ thống từ gốc**: `core/CORE_SYSTEM.md` → `core/BA_AGENT_ROLES.md` → `core/BA_OUTPUT_CONTRACT.md` → `roles/BA_ROLE_CATALOG.md` → `workflow/BA_END_TO_END_FLOW.md` → xem `projects/otp-login/` để thấy kết quả thực tế


---

# PHẦN 3: MỐI LIÊN KẾT & LUỒNG CHẠY

# 🔗 Mối Liên Kết & Luồng Chạy — BA-AI-Workflows

---

## 🗺️ Bức Tranh Tổng Thể

Hệ thống này có **2 loại luồng** hoạt động song song:

```
LUỒNG 1 — AI đọc để biết cách hoạt động (Setup / Config)
LUỒNG 2 — Dữ liệu chạy qua các agents để tạo ra output (Runtime)
```

---

## LUỒNG 1 — AI Đọc Gì Trước Khi Làm Việc?

```
Khi bạn paste vào AI / tạo Claude Project:

core/CORE_SYSTEM.md          ─┐
core/BA_AGENT_ROLES.md        ├─→ AI nắm "luật chơi" + biết mình là ai
core/BA_OUTPUT_CONTRACT.md   ─┘

         ↓

roles/BA_ROLE_CATALOG.md          → AI biết chi tiết từng agent làm gì
roles/BA_ROLE_SELECTION_MATRIX.md → AI biết chọn agent nào theo tình huống
roles/BA_RACI.md                  → AI biết ai chịu trách nhiệm gì

         ↓

workflow/BA_END_TO_END_FLOW.md     → AI biết thứ tự 9 stages
workflow/BA_ORCHESTRATION_FLOW.md  → AI biết cách điều phối (song song hóa)

         ↓

rules/BA_QUALITY_GATES.md    ─┐
rules/BA_WRITING_RULES.md     ├─→ AI biết tiêu chuẩn chất lượng
rules/BA_DEFINITION_OF_DONE.md│
rules/BA_DEFINITION_OF_READY.md┘

         ↓

governance/BA_RULE_PRECEDENCE.md    → AI biết ưu tiên rule nào khi xung đột
governance/BA_CONFIRMATION_POLICY.md → AI biết khi nào phải hỏi người dùng
governance/BA_VERSIONING_POLICY.md  → AI biết cách version tài liệu

         ↓

knowledge/ (glossary, business_rules, sources)  → AI biết context domain
memory/project/ (DECISIONS, OQ, ASSUMPTIONS...) → AI biết context project hiện tại

══════════════════════════
AI ĐÃ SẴN SÀNG LÀM VIỆC
══════════════════════════
```

---

## LUỒNG 2 — Dữ Liệu Chạy Như Thế Nào? (Runtime)

```
👤 BẠN (Input thô)
   │
   │  Note, email, yêu cầu miệng, meeting notes...
   ▼
┌────────────────────────────────────────────────────────────────┐
│  STAGE 1 — BA-1 Intake Checker                                 │
│                                                                │
│  Đọc:   workflow/specialized/INTAKE_ANALYSIS_STANDARD.md       │
│         skills/examples/skill_intake_checker.md                │
│                                                                │
│  Dùng:  templates/01_BA_INTAKE_TEMPLATE.md  (form)            │
│         templates/02_STAKEHOLDER_QUESTION_LIST_TEMPLATE.md     │
│                                                                │
│  Kiểm tra: rules/BA_DEFINITION_OF_READY.md                    │
│            rules/BA_QUALITY_GATES.md (Gate 1: Scope Clarity)  │
│                                                                │
│  Ghi vào: projects/<tên>/01_BA_INTAKE.md          ← OUTPUT    │
│           memory/project/OPEN_QUESTIONS.md         ← Update   │
│           memory/project/ASSUMPTIONS.md            ← Update   │
│           memory/project/RISKS.md                  ← Update   │
└────────────────────────────────────────────────────────────────┘
   │
   │  01_BA_INTAKE.md (đã có scope, OQ, assumptions, risks)
   ▼
┌────────────────────────────────────────────────────────────────┐
│  STAGE 2 — BA-2 Requirement Analyst                            │
│                                                                │
│  Đọc:   skills/examples/skill_requirements_analyst.md          │
│         knowledge/glossary.md                                  │
│         knowledge/business_rules.md                            │
│         knowledge/sources.md                                   │
│         memory/project/GLOSSARY.md   (project-specific terms) │
│                                                                │
│  Dùng:  templates/03_BUSINESS_REQUIREMENT_TEMPLATE.md          │
│                                                                │
│  Kiểm tra: rules/BA_WRITING_RULES.md                          │
│            rules/BA_QUALITY_GATES.md (Gate 2: Requirement)    │
│            workflow/specialized/INTAKE_ANALYSIS_STANDARD.md   │
│                                                                │
│  Ghi vào: projects/<tên>/02_BUSINESS_REQUIREMENTS.md ← OUTPUT │
│           memory/project/DECISIONS.md               ← Update  │
└────────────────────────────────────────────────────────────────┘
   │
   │  02_BUSINESS_REQUIREMENTS.md (BR list + Business Rules)
   ▼
┌──────────────────────────────────┐  ┌──────────────────────────────────┐
│  STAGE 3 — BA-3 Usecase Analyst  │  │  STAGE 4 — BA-4 Flow Modeler     │
│                                  │  │       (SONG SONG với BA-3)        │
│  Đọc:                            │  │                                  │
│  workflow/specialized/           │  │  Đọc:                            │
│    USECASE_STANDARD.md           │  │  skills/examples/                │
│  skills/examples/                │  │    skill_business_flow_modeler.md │
│    skill_usecase_writer.md       │  │                                  │
│                                  │  │  Dùng:                           │
│  Dùng:                           │  │  templates/                      │
│  templates/                      │  │    05_BUSINESS_FLOW_TEMPLATE.md  │
│    04_USECASE_TABLE_TEMPLATE.md  │  │    (có Mermaid flowchart)        │
│                                  │  │                                  │
│  Kiểm tra:                       │  │  Kiểm tra:                       │
│  rules/BA_QUALITY_GATES.md       │  │  workflow/specialized/           │
│    (Gate 3: UC Quality)          │  │    TRACEABILITY_STANDARD.md      │
│                                  │  │                                  │
│  Ghi vào:                        │  │  Ghi vào:                        │
│  projects/<tên>/                 │  │  projects/<tên>/                 │
│    03_USECASE_BASELINE.md        │  │    04_BUSINESS_FLOW.md           │
└──────────────────────────────────┘  └──────────────────────────────────┘
   │                                            │
   └────────────────────┬───────────────────────┘
                        │
                        │  02 + 03 + 04 (BR + UC + Flow)
                        ▼
┌────────────────────────────────────────────────────────────────┐
│  STAGE 5 — BA-5 URD/SRS Writer                                 │
│                                                                │
│  Đọc:   workflow/specialized/URD_STANDARD.md                   │
│         workflow/specialized/SRS_FUNCTION_STANDARD.md          │
│         skills/examples/skill_srs_writer.md                    │
│                                                                │
│  Dùng:  templates/06_URD_TEMPLATE.md                           │
│         templates/07_SRS_FUNCTION_TEMPLATE.md                  │
│                                                                │
│  Kiểm tra: rules/BA_QUALITY_GATES.md (Gate 4: Testability)    │
│            rules/BA_WRITING_RULES.md                           │
│            governance/BA_CONFIRMATION_POLICY.md (nếu xung đột)│
│            governance/BA_RULE_PRECEDENCE.md (nếu rule conflict)│
│                                                                │
│  Ghi vào: projects/<tên>/05_URD_SRS_DRAFT.md      ← OUTPUT    │
│           (hoặc 05_URD.md + 06_SRS_FUNCTION_SPEC.md nếu lớn)  │
└────────────────────────────────────────────────────────────────┘
   │
   │  05_URD_SRS_DRAFT.md (Function spec đầy đủ)
   ▼
┌────────────────────────────────────────────────────────────────┐
│  STAGE 6 — BA-6 Acceptance Criteria Writer                     │
│                                                                │
│  Đọc:   workflow/specialized/ACCEPTANCE_CRITERIA_STANDARD.md   │
│         skills/examples/skill_acceptance_criteria_writer.md    │
│                                                                │
│  Dùng:  templates/08_ACCEPTANCE_CRITERIA_TEMPLATE.md           │
│         templates/10_OPEN_QUESTION_LOG_TEMPLATE.md (nếu cần)  │
│                                                                │
│  Kiểm tra: rules/BA_QUALITY_GATES.md (Gate 4: Testability)    │
│            rules/BA_WRITING_RULES.md (AC phải observable)      │
│                                                                │
│  Ghi vào: projects/<tên>/06_ACCEPTANCE_CRITERIA.md ← OUTPUT   │
└────────────────────────────────────────────────────────────────┘
   │
   │  Gom toàn bộ: 02 + 03 + 05 + 06 (BR + UC + SRS + AC)
   ▼
┌────────────────────────────────────────────────────────────────┐
│  STAGE 7 — BA-7 Traceability Controller                        │
│                                                                │
│  Đọc:   workflow/specialized/TRACEABILITY_STANDARD.md          │
│         (prefix ID: BR, UC, SRS, AC, RSK, OQ)                 │
│         (rule: mỗi SRS → ít nhất 1 BR + 1 UC + 1 AC)         │
│                                                                │
│  Dùng:  templates/09_TRACEABILITY_MATRIX_TEMPLATE.md           │
│                                                                │
│  Kiểm tra: rules/BA_QUALITY_GATES.md (Gate 5: Traceability)   │
│            → Nếu có gap: tạo Gap List, gán Owner              │
│                                                                │
│  Ghi vào: projects/<tên>/07_TRACEABILITY_MATRIX.md ← OUTPUT   │
└────────────────────────────────────────────────────────────────┘
   │
   │  Toàn bộ BA package (01 → 07)
   ▼
┌────────────────────────────────────────────────────────────────┐
│  STAGE 8 — BA-8 BA Reviewer                                    │
│                                                                │
│  Đọc:   skills/examples/skill_ba_reviewer.md                   │
│                                                                │
│  Dùng:  workflow/BA_REVIEW_TEMPLATE.md                         │
│                                                                │
│  Kiểm tra: rules/BA_QUALITY_GATES.md (Gate 6: Handoff Ready)  │
│            rules/BA_DEFINITION_OF_DONE.md                      │
│            → Phân loại findings: P0 / P1 / P2 / P3            │
│                                                                │
│  Ghi vào: projects/<tên>/08_BA_REVIEW_LOG.md      ← OUTPUT    │
│                                                                │
│  ⚠️ Nếu có P0/P1:                                              │
│     → Quay về stage có vấn đề, fix, chạy lại BA-7 + BA-8     │
└────────────────────────────────────────────────────────────────┘
   │
   │  Package đã reviewed, không còn P0
   ▼
┌────────────────────────────────────────────────────────────────┐
│  STAGE 9 — BA-0 Đóng Handoff Package                           │
│                                                                │
│  Đọc:   workflow/BA_HANDOFF_TEMPLATE.md                        │
│         memory/project/ (tất cả 5 files)                       │
│                                                                │
│  Dùng:  templates/11_ASSUMPTION_RISK_LOG_TEMPLATE.md           │
│         templates/12_BA_HANDOFF_PACKAGE_TEMPLATE.md            │
│                                                                │
│  Kiểm tra: rules/BA_QUALITY_GATES.md (Gate 6 — lần cuối)      │
│            rules/BA_DEFINITION_OF_DONE.md                      │
│                                                                │
│  Ghi vào: projects/<tên>/09_HANDOFF_PACKAGE.md    ← FINAL     │
│                                                                │
│  Sau đó: convert_to_word.py → word_output/ (file .docx)       │
└────────────────────────────────────────────────────────────────┘
   │
   ▼
📦 Dev / QA / PO nhận package
```

---

## 🕸️ Dependency Graph — Thư Mục Nào Phụ Thuộc Vào Thư Mục Nào

```
                     ┌─────────┐
                     │  core/  │ ← Entry point — ai cũng phụ thuộc vào đây
                     └────┬────┘
                          │ định nghĩa nguyên tắc + output schema
              ┌───────────┼───────────┐
              ▼           ▼           ▼
         ┌────────┐  ┌──────────┐  ┌─────────────┐
         │ roles/ │  │  rules/  │  │ governance/ │
         └───┬────┘  └────┬─────┘  └──────┬──────┘
             │             │               │
             │ ai / phân công  │ tiêu chuẩn   │ khi xung đột
             └─────────────┼───────────────┘
                           ▼
                    ┌─────────────┐
                    │  workflow/  │ ← điều phối + thứ tự
                    └──────┬──────┘
                           │ khi làm việc
              ┌────────────┼────────────┐
              ▼            ▼            ▼
        ┌──────────┐  ┌──────────┐  ┌───────────┐
        │knowledge/│  │ memory/  │  │  skills/  │
        └────┬─────┘  └────┬─────┘  └─────┬─────┘
             │              │               │
             │ context       │ project state  │ cách làm
             └──────────────┼───────────────┘
                            ▼
                     ┌────────────┐
                     │ templates/ │ ← form đầu ra
                     └─────┬──────┘
                            │ output được điền vào
                            ▼
                     ┌────────────┐
                     │ projects/  │ ← kết quả cuối cùng
                     └────────────┘
```

---

## 🔄 Mối Liên Kết File-to-File Quan Trọng Nhất

### 1. Chuỗi "Quy Tắc" — Rules cascade từ trên xuống

```
core/CORE_SYSTEM.md
    └─→ quy định "không tự chốt scope, ghi OQ thay vì đoán"
            └─→ governance/BA_CONFIRMATION_POLICY.md
                    └─→ "Must Confirm khi scope change, business rule conflict"
                            └─→ governance/BA_RULE_PRECEDENCE.md
                                    └─→ "Stakeholder decision > BA assumption"
```

### 2. Chuỗi "Agent → Template → Output"

```
roles/BA_ROLE_CATALOG.md  (BA-2: output = Business requirement list)
    └─→ templates/03_BUSINESS_REQUIREMENT_TEMPLATE.md  (form để điền)
            └─→ projects/<tên>/02_BUSINESS_REQUIREMENTS.md  (file thực tế)
```

```
roles/BA_ROLE_CATALOG.md  (BA-3: output = Use case table)
    └─→ workflow/specialized/USECASE_STANDARD.md  (phải có 11 trường)
    └─→ templates/04_USECASE_TABLE_TEMPLATE.md  (form 10 cột)
            └─→ projects/<tên>/03_USECASE_BASELINE.md  (file thực tế)
```

### 3. Chuỗi "Standard → Template → Output" (Flow BA-5 chi tiết nhất)

```
workflow/specialized/URD_STANDARD.md
    "URD phải trả lời: user cần làm gì? Tại sao? Điều kiện? Kết quả? Ngoại lệ?"
        └─→ templates/06_URD_TEMPLATE.md
                "Function Overview + User Need + Business Rules + Exceptions"
                    └─→ projects/<tên>/05_URD_SRS_DRAFT.md (section URD)

workflow/specialized/SRS_FUNCTION_STANDARD.md
    "SRS cần: Function ID + Actors + UI behavior + Fields + Validation + Error handling"
        └─→ templates/07_SRS_FUNCTION_TEMPLATE.md
                "UI/Interaction table + Data Fields table + Error Handling table + Trace"
                    └─→ projects/<tên>/05_URD_SRS_DRAFT.md (section SRS)
```

### 4. Chuỗi "Quality Gate" — Khi nào được phép đi tiếp?

```
BA-1 output: 01_BA_INTAKE.md
    → Kiểm tra: rules/BA_QUALITY_GATES.md Gate 1
        → Scope rõ? OQ logged? Stakeholder biết?
            ✅ Pass → BA-2 bắt đầu
            ❌ Fail → BA-1 làm lại

BA-2 output: 02_BUSINESS_REQUIREMENTS.md
    → Kiểm tra: rules/BA_QUALITY_GATES.md Gate 2
        → BR có ID + source + priority? Business rules captured?
            ✅ Pass → BA-3 + BA-4 bắt đầu (song song)
            ❌ Fail → BA-2 làm lại

BA-3 + BA-5 output: 03 + 05
    → Kiểm tra: rules/BA_QUALITY_GATES.md Gate 3 + Gate 4
        → UC đủ 11 thành phần? SRS testable?
            ✅ Pass → BA-6 bắt đầu
            ❌ Fail → Quay về agent tương ứng

BA-6 output: 06_ACCEPTANCE_CRITERIA.md
    → BA-7 chạy traceability check
        → Kiểm tra: rules/BA_QUALITY_GATES.md Gate 5
            → BR→UC→SRS→AC 100% covered?
                ✅ Pass → BA-8 review
                ❌ Fail → BA-7 tạo Gap List, fix rồi chạy lại

BA-8 output: 08_BA_REVIEW_LOG.md
    → Kiểm tra: rules/BA_QUALITY_GATES.md Gate 6
        → Không còn P0? P1 đã log?
            ✅ Pass → BA-0 đóng Handoff Package
            ❌ Fail → Fix → chạy lại BA-7 + BA-8
```

### 5. Chuỗi "Memory" — Cập nhật liên tục xuyên suốt

```
Mọi agent khi gặp thông tin mới:

    Assumption mới → memory/project/ASSUMPTIONS.md
    Decision được chốt → memory/project/DECISIONS.md
    Câu hỏi chưa trả lời → memory/project/OPEN_QUESTIONS.md
    Rủi ro phát hiện → memory/project/RISKS.md
    Thuật ngữ mới → memory/project/GLOSSARY.md

Chính sách quản lý memory: memory/MEMORY_POLICY.md
    "Memory không thay thế source document"
    "Mỗi decision phải có date + owner + context"
    "OQ đã đóng phải link đến decision"
```

### 6. Chuỗi "Traceability" — Sợi chỉ xuyên suốt toàn bộ

```
BR-001 (trong 02_BUSINESS_REQUIREMENTS.md)
    └─→ UC-001 (trong 03_USECASE_BASELINE.md, cột "Related BR")
            └─→ SRS-001 (trong 05_URD_SRS_DRAFT.md, trường "Related BR + UC")
                    └─→ AC-001 (trong 06_ACCEPTANCE_CRITERIA.md, cột "Related SRS")
                            │
                            ▼
                    07_TRACEABILITY_MATRIX.md
                    "BR-001 → UC-001 → SRS-001 → AC-001 → Status: Covered"
                            │
                            ▼ Nếu có gap:
                    Gap List: "BR-002 → UC-002 → SRS-002 → AC: MISSING → Owner: BA-6"
```

---

## 📊 Ma Trận: File Nào Được Dùng Ở Stage Nào

```
File                                    S1  S2  S3  S4  S5  S6  S7  S8  S9
─────────────────────────────────────────────────────────────────────────────
core/CORE_SYSTEM.md                     ██  ██  ██  ██  ██  ██  ██  ██  ██
core/BA_AGENT_ROLES.md                  ██  ██  ██  ██  ██  ██  ██  ██  ██
core/BA_OUTPUT_CONTRACT.md              ██  ██  ██  ██  ██  ██  ██  ██  ██
roles/BA_ROLE_CATALOG.md                ██  ██  ██  ██  ██  ██  ██  ██  ██
rules/BA_WRITING_RULES.md               ██  ██  ██  ██  ██  ██  ░░  ░░  ░░
rules/BA_QUALITY_GATES.md               ██  ██  ██  ██  ██  ██  ██  ██  ██
rules/BA_DEFINITION_OF_READY.md         ██  ░░  ░░  ░░  ░░  ░░  ░░  ░░  ░░
rules/BA_DEFINITION_OF_DONE.md          ░░  ░░  ░░  ░░  ░░  ░░  ░░  ██  ██
governance/BA_RULE_PRECEDENCE.md        ░░  ██  ██  ██  ██  ░░  ░░  ░░  ░░
governance/BA_CONFIRMATION_POLICY.md    ██  ██  ██  ██  ██  ░░  ░░  ░░  ░░
governance/BA_VERSIONING_POLICY.md      ░░  ░░  ░░  ░░  ██  ██  ██  ██  ██
workflow/BA_END_TO_END_FLOW.md          ██  ██  ██  ██  ██  ██  ██  ██  ██
workflow/BA_ORCHESTRATION_FLOW.md       ██  ░░  ░░  ░░  ░░  ░░  ░░  ░░  ░░
workflow/BA_REVIEW_TEMPLATE.md          ░░  ░░  ░░  ░░  ░░  ░░  ░░  ██  ░░
workflow/BA_HANDOFF_TEMPLATE.md         ░░  ░░  ░░  ░░  ░░  ░░  ░░  ░░  ██
workflow/specialized/INTAKE_ANALYSIS*   ██  ░░  ░░  ░░  ░░  ░░  ░░  ░░  ░░
workflow/specialized/USECASE_STANDARD*  ░░  ░░  ██  ░░  ░░  ░░  ░░  ░░  ░░
workflow/specialized/URD_STANDARD*      ░░  ░░  ░░  ░░  ██  ░░  ░░  ░░  ░░
workflow/specialized/SRS_FUNCTION*      ░░  ░░  ░░  ░░  ██  ░░  ░░  ░░  ░░
workflow/specialized/AC_STANDARD*       ░░  ░░  ░░  ░░  ░░  ██  ░░  ░░  ░░
workflow/specialized/TRACEABILITY*      ░░  ░░  ░░  ░░  ░░  ░░  ██  ░░  ░░
knowledge/glossary.md                   ░░  ██  ░░  ░░  ██  ░░  ░░  ░░  ░░
knowledge/business_rules.md             ░░  ██  ██  ░░  ██  ░░  ░░  ░░  ░░
memory/project/OPEN_QUESTIONS.md        ██  ██  ██  ██  ██  ██  ██  ██  ██
memory/project/DECISIONS.md             ░░  ██  ██  ██  ██  ░░  ░░  ░░  ██
memory/project/ASSUMPTIONS.md           ██  ██  ░░  ░░  ██  ░░  ░░  ░░  ██
templates/01_BA_INTAKE_TEMPLATE*        ██  ░░  ░░  ░░  ░░  ░░  ░░  ░░  ░░
templates/03_BUSINESS_REQUIREMENT*      ░░  ██  ░░  ░░  ░░  ░░  ░░  ░░  ░░
templates/04_USECASE_TABLE*             ░░  ░░  ██  ░░  ░░  ░░  ░░  ░░  ░░
templates/05_BUSINESS_FLOW*             ░░  ░░  ░░  ██  ░░  ░░  ░░  ░░  ░░
templates/06_URD_TEMPLATE*              ░░  ░░  ░░  ░░  ██  ░░  ░░  ░░  ░░
templates/07_SRS_FUNCTION*              ░░  ░░  ░░  ░░  ██  ░░  ░░  ░░  ░░
templates/08_ACCEPTANCE_CRITERIA*       ░░  ░░  ░░  ░░  ░░  ██  ░░  ░░  ░░
templates/09_TRACEABILITY_MATRIX*       ░░  ░░  ░░  ░░  ░░  ░░  ██  ░░  ░░
templates/12_BA_HANDOFF_PACKAGE*        ░░  ░░  ░░  ░░  ░░  ░░  ░░  ░░  ██

Chú thích: ██ = dùng ở stage này  ░░ = không dùng
S1=Intake  S2=Req  S3=UC  S4=Flow  S5=URD/SRS  S6=AC  S7=Trace  S8=Review  S9=Handoff
```

---

## 🎯 Sơ Đồ Input → Process → Output Từng Stage

```
INPUT                    PROCESS                          OUTPUT
───────────────────────────────────────────────────────────────────
[Bạn: note thô]
        │
        ├── INTAKE_ANALYSIS_STANDARD.md  ──→ [01_BA_INTAKE.md]
        │   (7-point checklist)              scope + OQ + ASM + RSK
        │
[01_BA_INTAKE.md]
        │
        ├── BA_WRITING_RULES.md          ──→ [02_BUSINESS_REQUIREMENTS.md]
        │   BA_QUALITY_GATES.md Gate 2       BR-001, RULE-001, scope
        │
[02_BUSINESS_REQUIREMENTS.md]
        │
        ├── USECASE_STANDARD.md          ──→ [03_USECASE_BASELINE.md]
        │   (11 trường bắt buộc)             UC-001..N (có exception)
        │
        ├── BUSINESS_FLOW_TEMPLATE.md    ──→ [04_BUSINESS_FLOW.md]
        │   (Steps Table + Mermaid)           flow + decision points
        │
[02 + 03 + 04]
        │
        ├── URD_STANDARD.md              ──→ [05_URD_SRS_DRAFT.md]
        │   SRS_FUNCTION_STANDARD.md          URD (why) + SRS (how)
        │   BA_QUALITY_GATES.md Gate 4        fields + validation + errors
        │
[05_URD_SRS_DRAFT.md]
        │
        ├── AC_STANDARD.md               ──→ [06_ACCEPTANCE_CRITERIA.md]
        │   (testable + GWT + negative)       AC-001..N happy + negative
        │
[02 + 03 + 05 + 06]
        │
        ├── TRACEABILITY_STANDARD.md     ──→ [07_TRACEABILITY_MATRIX.md]
        │   (BR→UC→SRS→AC, min 1 each)        matrix + gap list
        │
[01 → 07 (toàn bộ)]
        │
        ├── BA_REVIEW_TEMPLATE.md        ──→ [08_BA_REVIEW_LOG.md]
        │   BA_DEFINITION_OF_DONE.md          findings P0-P3 + verdict
        │
[08 = Pass (không còn P0)]
        │
        ├── BA_HANDOFF_TEMPLATE.md       ──→ [09_HANDOFF_PACKAGE.md]
        │   memory/project/* (5 files)         checklist 8 điểm + final notes
        │
        └── convert_to_word.py           ──→ [word_output/*.docx]
```

---

## ⚡ Vòng Lặp Feedback (Khi Có Vấn Đề)

```
Phát hiện P0/P1 tại BA-8:
        │
        ├─ Ambiguity trong UC?
        │       → Quay về BA-3 (Stage 3) → Fix → Chạy lại BA-5, BA-6, BA-7, BA-8
        │
        ├─ Missing business rule trong SRS?
        │       → Quay về BA-5 (Stage 5) → Fix → Chạy lại BA-6, BA-7, BA-8
        │
        ├─ AC không testable?
        │       → Quay về BA-6 (Stage 6) → Fix → Chạy lại BA-7, BA-8
        │
        └─ Gap trong traceability?
                → Quay về BA-7 (Stage 7) → Fix gap → Chạy lại BA-8

Phát hiện OQ chưa trả lời khi chạy BA-5:
        │
        └─ Ghi vào memory/project/OPEN_QUESTIONS.md
           Hỏi PO/Stakeholder
           Nhận answer → ghi vào DECISIONS.md + link OQ → Decision
           Cập nhật file liên quan → tiếp tục
```

---

> [!IMPORTANT]
> **Điểm quan trọng nhất**: Dự án này không có "code gọi code". Tất cả "giao tiếp" đều thông qua **nội dung file Markdown** — AI đọc file này để biết cách xử lý, rồi ghi vào file kia làm output. Bạn (người điều phối) là "runtime" thực sự — copy output từ file này paste làm input cho agent tiếp theo.
