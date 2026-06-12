# Phân Tích Dự Án BA-AI-Workflows

**Phiên bản:** 1.0
**Ngày:** 04/06/2026

---

## Giới Thiệu Chung

BA-AI-Workflows là một bộ hướng dẫn và công cụ được thiết kế để biến AI thành một đội Business Analyst (BA) chuyên nghiệp. Đây không phải phần mềm chạy tự động, mà là một hệ thống prompt và quy trình giúp bạn điều phối AI làm việc có tổ chức, có chất lượng, và ra tài liệu chuẩn đầu ra cho Dev, QA và Product Owner.

Hệ thống bao gồm 9 vai (agent) AI, mỗi vai chịu trách nhiệm một phần việc riêng trong quy trình BA.


## Danh Sách 9 Agents

| Tên | Vai trò |
|---|---|
| BA-0 Orchestrator | Điều phối toàn bộ, phân công công việc, đóng gói handoff |
| BA-1 Intake Checker | Kiểm tra đầu vào, xác định thông tin thiếu, ghi câu hỏi mở |
| BA-2 Requirement Analyst | Viết yêu cầu nghiệp vụ có cấu trúc từ thông tin thô |
| BA-3 Usecase Analyst | Viết use case với đầy đủ actor, luồng chính, luồng ngoại lệ |
| BA-4 Flow Modeler | Vẽ luồng nghiệp vụ, sơ đồ quyết định |
| BA-5 URD/SRS Writer | Viết đặc tả chức năng: URD (nhu cầu người dùng) và SRS (yêu cầu hệ thống) |
| BA-6 AC Writer | Viết tiêu chí chấp nhận (Acceptance Criteria) có thể kiểm thử |
| BA-7 Traceability Controller | Kiểm tra chuỗi liên kết BR → UC → SRS → AC còn thiếu ở đâu |
| BA-8 BA Reviewer | Review toàn bộ tài liệu, phân loại vấn đề theo mức độ nghiêm trọng |


---

# PHẦN 1: CẤU TRÚC THƯ MỤC

Dự án có 10 thư mục chức năng, được chia thành 4 lớp:

- Lớp 1 - Nền tảng: `core` và `roles`
- Lớp 2 - Vận hành: `workflow`, `rules`, `governance`, `memory`, `knowledge`
- Lớp 3 - Công cụ: `templates` và `skills`
- Lớp 4 - Kết quả: `projects`


## Lớp 1: Nền Tảng

### Thư mục core

Đây là thư mục AI đọc đầu tiên trước khi làm bất cứ điều gì. Nó định nghĩa nguyên tắc hoạt động, danh sách agents, và quy cách trình bày output.

Gồm 3 file:

**CORE_SYSTEM.md**
Chứa sứ mệnh hệ thống và 5 nguyên tắc bắt buộc: mọi deliverable phải có người sở hữu, mọi kết luận phải có nguồn gốc, mọi yêu cầu phải trace được, không tự chốt scope khi thiếu quyết định từ stakeholder, và nếu thông tin mơ hồ thì ghi câu hỏi mở thay vì tự đoán.

**BA_AGENT_ROLES.md**
Tóm tắt ngắn gọn 9 agents và trách nhiệm của từng agent. Đây là sơ đồ nhân sự để AI nắm nhanh ai làm gì.

**BA_OUTPUT_CONTRACT.md**
Quy định format bắt buộc cho mọi output: phải có mã agent, thông tin đầu vào đã dùng, kết quả, các giả định, câu hỏi mở, rủi ro, liên kết traceability, mức độ tin cậy, và bước tiếp theo. Đây là hợp đồng đầu ra giữa các agents.


### Thư mục roles

Mô tả chi tiết từng agent và cơ chế chọn agent phù hợp theo từng tình huống.

Gồm 3 file:

**BA_ROLE_CATALOG.md**
Mô tả đầy đủ 9 agents với 4 thông tin: mục tiêu, đầu vào cần có, đầu ra tạo ra, điều kiện kích hoạt. Đây là bản mô tả công việc chi tiết của từng agent.

**BA_ROLE_SELECTION_MATRIX.md**
Bảng tra nhanh: tình huống nào dùng agent nào. Ví dụ, khi có input mới và mơ hồ thì dùng BA-1, khi cần viết use case thì dùng BA-3.

**BA_RACI.md**
Bảng phân công trách nhiệm: agent nào thực hiện chính (R), agent nào chịu trách nhiệm cuối (A), agent nào được hỏi ý kiến (C), agent nào chỉ cần biết kết quả (I). BA-0 luôn là người chịu trách nhiệm cuối với mọi deliverable.


## Lớp 2: Vận Hành

### Thư mục workflow

Mô tả thứ tự làm việc và logic điều phối giữa các agents.

Gồm 4 file chính và 1 thư mục con:

**BA_END_TO_END_FLOW.md**
Liệt kê 9 giai đoạn từ Intake đến Handoff theo thứ tự, mỗi giai đoạn ghi rõ agent phụ trách, đầu vào cần có, và đầu ra tạo ra.

**BA_ORCHESTRATION_FLOW.md**
Hướng dẫn cách BA-0 điều phối toàn bộ quy trình, bao gồm quy tắc song song hóa: BA-3 và BA-4 có thể chạy cùng lúc khi yêu cầu đã rõ, nhưng BA-7 và BA-8 chỉ chạy ở cuối quy trình.

**BA_HANDOFF_TEMPLATE.md**
Template bàn giao giữa các agents trong quá trình làm việc, khác với template handoff cuối cùng dành cho Dev/QA/PO.

**BA_REVIEW_TEMPLATE.md**
Template BA-8 dùng khi review, có bảng phát hiện vấn đề theo 4 mức độ: P0 là blocker không thể bàn giao, P1 là vấn đề nghiêm trọng cần sửa, P2 là thiếu chi tiết nhưng có thể tạm thời chấp nhận, P3 là vấn đề nhỏ về cách trình bày.

**Thư mục con specialized**
Chứa 6 tiêu chuẩn chi tiết cho từng loại tài liệu: tiêu chuẩn phân tích intake, tiêu chuẩn use case, tiêu chuẩn URD, tiêu chuẩn SRS, tiêu chuẩn acceptance criteria, tiêu chuẩn traceability. Đây là bộ tiêu chuẩn nghề nghiệp mà mỗi agent phải tuân theo khi tạo output.


### Thư mục rules

Bộ quy tắc kiểm soát chất lượng mà AI phải tuân theo.

Gồm 4 file:

**BA_QUALITY_GATES.md**
Định nghĩa 6 cổng kiểm soát chất lượng bắt buộc. Mỗi cổng là điều kiện phải đạt trước khi chuyển sang giai đoạn tiếp theo: scope đã rõ chưa, yêu cầu đầy đủ chưa, use case có đủ thành phần không, SRS có thể kiểm thử không, traceability đầy đủ không, và Dev/QA nhận xong có thể làm ngay không.

**BA_WRITING_RULES.md**
7 quy tắc viết tài liệu: dùng mã ID chuẩn (BR-001, UC-001...), tránh từ mơ hồ không đo được như "nhanh" hay "thân thiện", tách biệt sự thật với giả định và quyết định, mỗi yêu cầu một dòng, không trộn lẫn business rule với UI behavior, luồng ngoại lệ phải ghi rõ xử lý mong đợi, tiêu chí chấp nhận phải quan sát và kiểm tra được.

**BA_DEFINITION_OF_DONE.md**
Định nghĩa khi nào một BA package được coi là hoàn thành: yêu cầu đủ cho scope hiện tại, use case có cả luồng thường và luồng ngoại lệ, URD/SRS cho từng chức năng trong scope, acceptance criteria có thể kiểm thử, traceability không có khoảng trống nghiêm trọng, vấn đề P0/P1 đã được giải quyết hoặc chấp nhận rõ ràng, các câu hỏi mở và rủi ro đã được bàn giao.

**BA_DEFINITION_OF_READY.md**
Định nghĩa khi nào một task BA sẵn sàng để bắt đầu: mục tiêu nghiệp vụ đã biết, phạm vi đã được xác định sơ bộ, có tài liệu nguồn đầu vào, stakeholder và người quyết định đã xác định, ràng buộc quan trọng đã liệt kê. Nếu chưa đủ thì BA-1 phải tạo báo cáo thiếu thông tin thay vì bắt đầu phân tích.


### Thư mục governance

Chính sách quản trị để giải quyết xung đột quy tắc và quyết định khi nào cần hỏi người dùng.

Gồm 3 file:

**BA_RULE_PRECEDENCE.md**
Thứ tự ưu tiên khi các quy tắc mâu thuẫn nhau, từ cao đến thấp: quyết định rõ ràng từ stakeholder, tài liệu đã ký, chính sách nghiệp vụ hiện hành, bộ nhớ dự án đã được duyệt, và cuối cùng là giả định của BA. Giả định của BA không phải quyết định cuối cùng.

**BA_CONFIRMATION_POLICY.md**
Phân loại rõ hai trường hợp: những việc bắt buộc phải hỏi xác nhận (thay đổi scope, mâu thuẫn business rule, thiếu người quyết định, yêu cầu pháp lý, giả định có ảnh hưởng cao) và những việc có thể tự quyết định (vấn đề câu từ nhỏ, nhãn UI đang chờ, thứ tự không ảnh hưởng kết quả nghiệp vụ).

**BA_VERSIONING_POLICY.md**
Quy tắc đánh phiên bản: bản nháp là v0.x, bản chính thức là v1.0, thay đổi sau đó là v1.1, v1.2... Mỗi lần thay đổi phải ghi lại: cái gì thay đổi, tại sao thay đổi, ai quyết định, và ảnh hưởng đến những tài liệu nào.


### Thư mục memory

Bộ nhớ dài hạn của dự án, dùng để AI không mất context khi chuyển sang phiên làm việc mới.

**MEMORY_POLICY.md**
Quy định lưu gì (quyết định, giả định, rủi ro, câu hỏi mở, thuật ngữ), không lưu gì (không thay thế tài liệu nguồn), và format mỗi mục.

**Thư mục con project** - 5 file bộ nhớ dự án:

- ASSUMPTIONS.md: Danh sách giả định với trường "ảnh hưởng nếu sai" để buộc team nghĩ trước về rủi ro
- DECISIONS.md: Các quyết định đã chốt, ghi rõ ngày tháng, người quyết định, và tài liệu bị ảnh hưởng
- GLOSSARY.md: Thuật ngữ riêng của dự án (khác với glossary chung của tổ chức trong thư mục knowledge)
- OPEN_QUESTIONS.md: Câu hỏi chưa có trả lời, có trường liên kết đến quyết định khi đã được giải quyết
- RISKS.md: Rủi ro đã nhận diện, bắt buộc có phần kế hoạch giảm thiểu để không chỉ là danh sách lo lắng

**Thư mục con session** - SESSION_LOG_TEMPLATE.md:
Template ghi log từng phiên làm việc: ngày, người tham gia, chủ đề, tóm tắt, quyết định, câu hỏi mở, hành động tiếp theo. Đây là bản nháp để sau đó chắt lọc vào bộ nhớ dự án.


### Thư mục knowledge

Kiến thức nghiệp vụ ổn định của tổ chức, dùng được cho nhiều dự án.

Gồm 4 file:

**KNOWLEDGE_MAP.md**: Mục lục của toàn bộ knowledge base, giúp AI biết tìm thông tin gì ở đâu.

**glossary.md**: Từ điển thuật ngữ chung của tổ chức, có cột ví dụ cụ thể để tránh hiểu sai.

**business_rules.md**: Quy tắc nghiệp vụ ổn định áp dụng cho nhiều dự án, ví dụ các quy tắc về đơn hàng, chính sách giảm giá.

**sources.md**: Danh sách tài liệu tham chiếu của tổ chức với thông tin người sở hữu và vị trí lưu trữ, để tránh trích dẫn mơ hồ.


## Lớp 3: Công Cụ

### Thư mục templates

12 mẫu tài liệu được đánh số theo thứ tự sử dụng, mỗi mẫu tương ứng với output của một agent cụ thể.

| Số | Tên mẫu | Agent dùng | Mục đích |
|---|---|---|---|
| 01 | BA_INTAKE_TEMPLATE | BA-1 | Tiếp nhận và đánh giá yêu cầu ban đầu |
| 02 | STAKEHOLDER_QUESTION_LIST | BA-1, BA-0 | Phân công câu hỏi đến đúng người |
| 03 | BUSINESS_REQUIREMENT_TEMPLATE | BA-2 | Viết yêu cầu nghiệp vụ có ID, lý do, nguồn gốc |
| 04 | USECASE_TABLE_TEMPLATE | BA-3 | Bảng use case 10 cột đầy đủ |
| 05 | BUSINESS_FLOW_TEMPLATE | BA-4 | Luồng nghiệp vụ dạng bảng và sơ đồ |
| 06 | URD_TEMPLATE | BA-5 | Đặc tả nhu cầu người dùng |
| 07 | SRS_FUNCTION_TEMPLATE | BA-5 | Đặc tả chức năng hệ thống cho Dev |
| 08 | ACCEPTANCE_CRITERIA_TEMPLATE | BA-6 | Tiêu chí chấp nhận theo format Given/When/Then |
| 09 | TRACEABILITY_MATRIX_TEMPLATE | BA-7 | Ma trận liên kết BR → UC → SRS → AC |
| 10 | OPEN_QUESTION_LOG_TEMPLATE | Mọi agent | Danh sách câu hỏi còn mở, có deadline |
| 11 | ASSUMPTION_RISK_LOG_TEMPLATE | Mọi agent | Giả định và rủi ro cùng kế hoạch xử lý |
| 12 | BA_HANDOFF_PACKAGE_TEMPLATE | BA-0 | Gói bàn giao cuối cùng cho Dev/QA/PO |


### Thư mục skills

Hướng dẫn chi tiết cách thực hiện từng kỹ năng nghiệp vụ.

**SKILL_TEMPLATE.md**: Mẫu để tạo skill mới, có phần mô tả input và output dạng có cấu trúc để tránh định nghĩa skill mơ hồ.

**Thư mục con curated** - 2 file:
- BA_SKILL_SET.md: Danh sách 8 kỹ năng tương ứng với 8 agents
- BA_SKILL_ACTIVATION_MATRIX.md: Bảng tra nhanh "cần làm gì thì dùng kỹ năng nào", bổ sung cho Role Selection Matrix (vốn tra theo tình huống)

**Thư mục con examples** - 7 file ví dụ:
Mỗi file mô tả một kỹ năng cụ thể với mục đích và output cần tạo ra. Đây là ví dụ đã điền để AI học từ mẫu thực tế, không chỉ từ template trống.


## Lớp 4: Kết Quả

### Thư mục projects

Nơi lưu output thực tế của từng dự án BA. Hiện có 3 dự án mẫu:

**otp-login**: Demo đầy đủ với 9 file hoàn chỉnh từ bước 01 đến 09 (từ intake đến handoff), dành cho tính năng đăng nhập OTP. Đây là tài liệu tham khảo quan trọng nhất để hiểu output đúng trông như thế nào.

**quen-mat-khau**: Demo tính năng quên mật khẩu.

**hrm-quan-tri-nhan-su**: Demo module HRM với 10 file (URD và SRS tách thành 2 file riêng do nội dung phức tạp hơn), cho thấy hệ thống có thể linh hoạt tùy theo quy mô dự án.

Mỗi dự án có thư mục con word_output để chứa file Word đã xuất.


## Các File Ở Gốc Dự Án

**README.md**: Giới thiệu tổng quan trong 1 trang, dành cho người lần đầu tiếp cận dự án.

**START_HERE.md**: Checklist 5 bước để bắt đầu làm việc ngay, không giải thích nhiều, chỉ hướng dẫn làm gì.

**HUONG_DAN_SU_DUNG.md**: Hướng dẫn chi tiết cách chạy hệ thống trên các nền tảng AI khác nhau: Claude Projects, ChatGPT, Cursor và VS Code.

**convert_to_word.py**: Script Python tự động chuyển toàn bộ file Markdown trong thư mục projects thành file Word, giải quyết vấn đề stakeholder không dùng Markdown.


---

# PHẦN 2: Ý NGHĨA TỪNG FILE

Phần này giải thích chi tiết từng file trong mỗi thư mục: nội dung là gì và tại sao file đó phải tồn tại.


## Thư mục core

### CORE_SYSTEM.md

Nội dung gồm 4 phần: sứ mệnh hệ thống, 5 nguyên tắc vận hành, ngôn ngữ mặc định, và định hướng chất lượng.

Tại sao phải có: Đây là "hiến pháp" của hệ thống. Không có file này, AI sẽ tự quyết định logic, tự điền thông tin còn thiếu, và output không nhất quán giữa các phiên làm việc khác nhau.


### BA_AGENT_ROLES.md

Nội dung: Định nghĩa ngắn gọn 9 agents, mỗi agent 1 đến 2 dòng mô tả trách nhiệm chính.

Tại sao phải có: File này ngắn và nhanh, giúp AI nắm được toàn bộ "nhân sự" mà không cần đọc catalog chi tiết 56 dòng. Giống như sơ đồ tổ chức trước khi đọc mô tả công việc đầy đủ.


### BA_OUTPUT_CONTRACT.md

Nội dung: Schema bắt buộc cho mọi output của agent, gồm các trường: mã agent, công việc đang làm, tài liệu đầu vào đã dùng, kết quả đầu ra, giả định, câu hỏi mở, rủi ro, liên kết traceability, mức độ tin cậy, và bước bàn giao tiếp theo.

Tại sao phải có: Nếu không có hợp đồng output, mỗi agent sẽ trả về format khác nhau và agent tiếp theo không biết cách xử lý kết quả nhận được. Đây là giao thức giao tiếp giữa các agents.


## Thư mục roles

### BA_ROLE_CATALOG.md

Nội dung: Chi tiết 9 agents với 4 thông tin cho mỗi agent: mục tiêu, đầu vào cần có, đầu ra tạo ra, điều kiện kích hoạt.

Tại sao phải có: File tóm tắt (BA_AGENT_ROLES.md) không đủ để biết điều kiện kích hoạt hay đầu vào cụ thể. File này là mô tả công việc đầy đủ của từng agent, cho phép BA-0 phân công chính xác.


### BA_ROLE_SELECTION_MATRIX.md

Nội dung: Bảng tra nhanh từ tình huống sang agent phù hợp, gồm cả agent chính và agent hỗ trợ.

Tại sao phải có: Người dùng mới không biết bắt đầu từ đâu. Bảng này là bản đồ ra quyết định nhanh, thay vì phải đọc toàn bộ catalog 9 agents.


### BA_RACI.md

Nội dung: Bảng phân công trách nhiệm cho 9 deliverable theo 9 agents, với 4 vai trò R, A, C, I.

Tại sao phải có: Tránh tình trạng hai agents cùng làm một việc (trùng lặp) hoặc không ai làm (bỏ sót). RACI là công cụ phân công trách nhiệm chuẩn trong thực tế nghề BA.


## Thư mục workflow

### BA_END_TO_END_FLOW.md

Nội dung: 9 giai đoạn từ Intake đến Handoff, mỗi giai đoạn có người phụ trách, đầu vào và đầu ra.

Tại sao phải có: Cung cấp cái nhìn toàn cục theo tuyến tính. File này nói "làm theo thứ tự này", không giải thích logic điều phối.


### BA_ORCHESTRATION_FLOW.md

Nội dung: 9 bước BA-0 thực hiện để điều phối, kèm quy tắc song song hóa (giai đoạn nào có thể chạy cùng lúc, giai đoạn nào phải chờ).

Tại sao phải có: Khác với file End-to-End (nói thứ tự là gì), file này nói cách điều phối như thế nào để tối ưu thời gian bằng cách chạy song song khi có thể.


### BA_HANDOFF_TEMPLATE.md

Nội dung: Template bàn giao giữa các agents trong quá trình làm việc, nhẹ hơn handoff cuối cùng, tập trung vào "agent tiếp theo cần làm gì".

Tại sao phải có (tách riêng với template số 12): File này dùng giữa agents với nhau, còn template số 12 dành cho bàn giao cuối cùng ra Dev/QA/PO. Mức độ chi tiết và đối tượng nhận khác nhau.


### BA_REVIEW_TEMPLATE.md

Nội dung: Bảng ghi phát hiện vấn đề khi review, phân theo 4 mức độ: P0 là blocker, P1 là nghiêm trọng, P2 là thiếu chi tiết, P3 là nhỏ.

Tại sao phải có: Không có template chuẩn, review sẽ theo cảm tính. Phân loại mức độ giúp stakeholder biết chính xác đâu là vấn đề phải sửa trước khi bàn giao và đâu có thể chấp nhận tạm thời.


### Thư mục con specialized

6 file tiêu chuẩn chuyên sâu, mỗi file dành cho một loại tài liệu:

**INTAKE_ANALYSIS_STANDARD.md**: Checklist 7 điểm BA-1 phải chủ động kiểm tra khi nhận đầu vào, thay vì chỉ điền form trống.

**USECASE_STANDARD.md**: Danh sách 11 trường bắt buộc mỗi use case phải có, đảm bảo không bỏ sót luồng ngoại lệ hay điều kiện sau.

**URD_STANDARD.md**: 5 câu hỏi URD phải trả lời được, nhắc AI giữ URD ở ngôn ngữ nghiệp vụ, không đi sâu vào kỹ thuật khi chưa cần.

**SRS_FUNCTION_STANDARD.md**: 11 thành phần SRS cần có, đảm bảo không thiếu validation rule hay error handling, hai mục hay bị bỏ qua nhất.

**ACCEPTANCE_CRITERIA_STANDARD.md**: 4 tiêu chuẩn AC phải đạt: có thể kiểm thử, không mơ hồ, bao gồm cả luồng thành công và luồng thất bại, liên kết đến UC/SRS.

**TRACEABILITY_STANDARD.md**: Quy định prefix ID chuẩn cho toàn hệ thống (BR, UC, SRS, AC, RSK, OQ) và yêu cầu tối thiểu: mỗi SRS phải liên kết đến ít nhất 1 BR, 1 UC, và 1 AC.


## Thư mục rules

### BA_QUALITY_GATES.md

Nội dung: 6 cổng kiểm soát chất lượng bắt buộc.

| Cổng | Câu hỏi kiểm tra |
|---|---|
| Cổng 1 - Scope | Phạm vi đã rõ chưa? Stakeholder đã xác định chưa? |
| Cổng 2 - Yêu cầu | Yêu cầu có đủ mã ID, nguồn gốc, mức độ ưu tiên không? |
| Cổng 3 - Use Case | Mỗi UC có đủ 11 thành phần không? |
| Cổng 4 - Testability | SRS có thể kiểm thử không? Acceptance criteria đã có chưa? |
| Cổng 5 - Traceability | BR → UC → SRS → AC có liên kết đầy đủ không? |
| Cổng 6 - Handoff | Dev/QA nhận xong có thể làm việc ngay không? |

Tại sao phải có: Không có cổng kiểm soát, AI có thể chuyển sang giai đoạn tiếp theo dù kết quả trước chưa đạt. Các cổng này là điều kiện bắt buộc trước khi tiến thêm.


### BA_WRITING_RULES.md

Nội dung: 7 quy tắc viết cụ thể.

Tại sao phải có: AI có xu hướng viết những câu mơ hồ như "hệ thống phản hồi nhanh" hay "giao diện thân thiện". Những câu này vô nghĩa với QA và Dev. Bộ quy tắc này là bộ lọc loại bỏ cách viết không rõ ràng.


### BA_DEFINITION_OF_DONE.md

Nội dung: 7 điều kiện để BA package được coi là hoàn thành.

Tại sao phải có: Không có định nghĩa cụ thể, "xong" là khái niệm chủ quan, mỗi người hiểu khác nhau. File này đưa ra định nghĩa khách quan và có thể kiểm chứng được.


### BA_DEFINITION_OF_READY.md

Nội dung: 5 điều kiện để task BA sẵn sàng bắt đầu, và hành động cần thực hiện khi chưa đủ.

Tại sao phải có: Ngăn chặn việc bắt đầu phân tích khi đầu vào còn thiếu, tránh lãng phí công sức vì phải làm lại.


## Thư mục governance

### BA_RULE_PRECEDENCE.md

Nội dung: Thứ tự ưu tiên từ cao đến thấp: quyết định của stakeholder, tài liệu đã ký, chính sách nghiệp vụ, bộ nhớ dự án, giả định của BA.

Tại sao phải có: Trong thực tế, stakeholder nói một đằng, tài liệu cũ nói một nẻo, chính sách công ty nói thứ ba. Không có thứ tự ưu tiên, AI sẽ chọn tùy tiện. File này là quy tắc phân xử khi có mâu thuẫn.


### BA_CONFIRMATION_POLICY.md

Nội dung: Phân loại rõ khi nào phải hỏi xác nhận và khi nào có thể tự quyết.

Tại sao phải có: AI thường hoặc tự quyết quá nhiều hoặc hỏi quá nhiều. File này thiết lập ranh giới rõ ràng, giảm gián đoạn không cần thiết mà vẫn đảm bảo quyết định quan trọng được con người phê duyệt.


### BA_VERSIONING_POLICY.md

Nội dung: Quy tắc đánh phiên bản và yêu cầu ghi lại lý do thay đổi mỗi khi sửa tài liệu.

Tại sao phải có: Khi tài liệu thay đổi lần thứ ba, không ai nhớ tại sao. Audit trail bắt buộc đảm bảo mọi thay đổi đều có thể truy vết.


## Thư mục memory

### MEMORY_POLICY.md

Nội dung: Quy định lưu gì, không lưu gì, và format từng mục.

Tại sao phải có: Không có chính sách, bộ nhớ sẽ thành nơi ghi mọi thứ lộn xộn. Chính sách đảm bảo bộ nhớ nhỏ gọn, có thể dán vào đầu phiên chat mới để AI hiểu đúng ngữ cảnh.


### Thư mục con project (5 file bộ nhớ)

**ASSUMPTIONS.md**: Lưu giả định với trường "ảnh hưởng nếu sai" để đánh giá rủi ro ngay từ đầu thay vì khi sự cố xảy ra.

**DECISIONS.md**: Lưu quyết định đã chốt với ngày tháng, người quyết định, và danh sách tài liệu bị ảnh hưởng. Khi quyết định thay đổi, biết ngay cần cập nhật file nào.

**GLOSSARY.md**: Từ điển thuật ngữ riêng của dự án. Khác với glossary chung của tổ chức trong thư mục knowledge, file này ghi nghĩa cụ thể của từng thuật ngữ trong bối cảnh dự án này.

**OPEN_QUESTIONS.md**: Câu hỏi chưa có câu trả lời, có trường liên kết đến quyết định khi đã được giải quyết để biết câu hỏi này đã đóng và đóng bằng quyết định nào.

**RISKS.md**: Danh sách rủi ro với phần kế hoạch giảm thiểu bắt buộc. Không có kế hoạch giảm thiểu thì chỉ là danh sách lo lắng, không có giá trị thực tế.


### Thư mục con session

**SESSION_LOG_TEMPLATE.md**: Template ghi nhanh kết quả từng phiên làm việc, bao gồm quyết định và hành động tiếp theo. Đây là bản nháp để sau đó chắt lọc vào các file bộ nhớ dự án.


## Thư mục knowledge

### KNOWLEDGE_MAP.md

Nội dung: Mục lục và hướng dẫn dùng 3 file trong thư mục knowledge.

Tại sao phải có: Khi knowledge base lớn dần, AI cần biết tìm thông tin gì ở đâu. File này là mục lục để tra cứu nhanh.


### glossary.md

Nội dung: Từ điển thuật ngữ nghiệp vụ chung của tổ chức, có cột ví dụ cụ thể bên cạnh định nghĩa.

Tại sao có cột ví dụ: Định nghĩa trừu tượng hay bị hiểu sai trong các bối cảnh khác nhau. Ví dụ cụ thể giúp hiểu đúng ngữ cảnh sử dụng.


### business_rules.md

Nội dung: Quy tắc nghiệp vụ ổn định áp dụng được cho nhiều dự án của tổ chức.

Tại sao tách riêng với rules trong template: Business rules trong template là của từng dự án cụ thể. File này là rules cấp tổ chức, có thể tái sử dụng qua nhiều dự án khác nhau.


### sources.md

Nội dung: Danh sách tài liệu tham chiếu với thông tin người sở hữu và vị trí lưu trữ.

Tại sao phải có: Khi tài liệu trích dẫn "theo chính sách bảo mật hiện tại" mà không ghi rõ nguồn, không ai biết chính sách đó ở đâu. File này là thư mục địa chỉ của mọi nguồn thông tin.


## Thư mục templates (12 mẫu)

### Template 01: BA_INTAKE_TEMPLATE.md

Cấu trúc: Thông tin dự án, bối cảnh nghiệp vụ, phạm vi, stakeholders, tài liệu nguồn, câu hỏi ban đầu, giả định, rủi ro, đánh giá sẵn sàng.

Tại sao theo thứ tự này: Phải hiểu bối cảnh trước khi xác định phạm vi, phải có phạm vi trước khi liệt kê stakeholders, có stakeholders rồi mới biết ai sẽ trả lời câu hỏi mở. Đây là thứ tự tự nhiên của quy trình tiếp nhận BA.


### Template 02: STAKEHOLDER_QUESTION_LIST_TEMPLATE.md

Nội dung: Bảng câu hỏi ghi rõ câu hỏi nào cần hỏi stakeholder nào.

Tại sao tách riêng với template 01: Template 01 liệt kê câu hỏi chung. Template 02 là bản phân công để gửi đúng câu hỏi đến đúng người như PO, nhóm bảo mật, hay team kỹ thuật.


### Template 03: BUSINESS_REQUIREMENT_TEMPLATE.md

Cấu trúc: Bảng yêu cầu nghiệp vụ với cột lý do và cột nguồn gốc, bảng business rules, và ghi chú phạm vi.

Tại sao có cả lý do và nguồn gốc: Lý do trả lời "tại sao yêu cầu này tồn tại". Nguồn gốc trả lời "ai nói, tài liệu nào". Không có hai cột này, yêu cầu chỉ là lệnh từ trên xuống mà không ai hiểu gốc rễ.


### Template 04: USECASE_TABLE_TEMPLATE.md

Cấu trúc: Bảng 10 cột bao gồm mã UC, tên, actor, điều kiện kích hoạt, điều kiện trước, luồng chính, luồng ngoại lệ, điều kiện sau, business rules, và yêu cầu liên quan.

Cột quan trọng nhất: Luồng ngoại lệ là phần hay bị bỏ qua nhất trong thực tế và thường là nguồn gốc của nhiều bug nhất.


### Template 05: BUSINESS_FLOW_TEMPLATE.md

Cấu trúc: Tóm tắt luồng, bảng các bước, sơ đồ dạng text (Mermaid), và câu hỏi logic còn mở.

Tại sao có cả bảng và sơ đồ: Bảng cho phép đọc chi tiết và liên kết với mã UC. Sơ đồ cho cái nhìn tổng thể về điểm quyết định và luồng ngoại lệ. Hai dạng bổ sung nhau.


### Template 06: URD_TEMPLATE.md

Cấu trúc: Tổng quan chức năng, nhu cầu người dùng theo format "Với tư cách là / Tôi muốn / Để", mô tả nghiệp vụ, business rules, ngoại lệ, và ghi chú acceptance.

Tại sao dùng format user story: Giữ URD ở góc nhìn người dùng, tránh bị kéo sang mô tả kỹ thuật khi chưa cần.


### Template 07: SRS_FUNCTION_TEMPLATE.md

Cấu trúc: Thông tin chức năng, điều kiện trước, hành vi chức năng, bảng UI/tương tác, bảng trường dữ liệu, business rules, xử lý lỗi, và liên kết traceability.

Tại sao bảng trường dữ liệu phải có cột quy tắc và nguồn gốc: Danh sách trường không có quy tắc validation thì vô nghĩa với Dev. Cột nguồn gốc đảm bảo không ai tự nghĩ ra trường mới, mọi trường đều phải có căn cứ.


### Template 08: ACCEPTANCE_CRITERIA_TEMPLATE.md

Cấu trúc: Bảng tiêu chí chấp nhận theo format Given/When/Then và bảng trường hợp thất bại riêng biệt.

Tại sao tách riêng trường hợp thất bại: Trường hợp thành công và thất bại có cấu trúc khác nhau. Trường hợp thất bại cần ghi rõ kết quả mong đợi cụ thể như thông báo lỗi hoặc hành động chặn. Nếu gộp chung sẽ lộn xộn và dễ bỏ sót.


### Template 09: TRACEABILITY_MATRIX_TEMPLATE.md

Cấu trúc: Bảng liên kết BR → UC → URD → SRS → AC với trạng thái, và bảng danh sách khoảng trống riêng biệt.

Tại sao có bảng khoảng trống riêng: Nếu chỉ để ô trống trong bảng chính, dễ bỏ qua. Bảng khoảng trống tập trung mọi vấn đề vào một chỗ, ghi rõ người chịu trách nhiệm và trạng thái xử lý.


### Template 10: OPEN_QUESTION_LOG_TEMPLATE.md

Cấu trúc: Bảng câu hỏi với cột deadline và cột liên kết đến quyết định khi đã trả lời.

Tại sao có deadline: Câu hỏi không có deadline sẽ tồn tại mãi. Deadline tạo áp lực và giúp biết câu hỏi nào phải giải quyết trước để không chặn giai đoạn tiếp theo.


### Template 11: ASSUMPTION_RISK_LOG_TEMPLATE.md

Cấu trúc: Bảng giả định và bảng rủi ro trong cùng một file.

Tại sao gộp hai loại vào một file: Giả định sai đồng nghĩa rủi ro xảy ra. Hai khái niệm có quan hệ nhân quả, đặt cạnh nhau giúp thấy rõ mối liên hệ.


### Template 12: BA_HANDOFF_PACKAGE_TEMPLATE.md

Cấu trúc: Thông tin gói bàn giao, danh sách tài liệu, checklist 8 điểm sẵn sàng, và ghi chú cuối.

Tại sao có checklist 8 điểm: Đây là bước kiểm tra cuối cùng trước khi bàn giao. 8 điểm này là điều kiện tối thiểu để Dev/QA nhận tài liệu và làm việc được ngay, không phải quay lại hỏi BA.


## Thư mục skills

### SKILL_TEMPLATE.md

Cấu trúc: Mục đích, điều kiện kích hoạt, schema đầu vào, schema đầu ra, và định nghĩa hoàn thành.

Tại sao có schema đầu vào và đầu ra: Buộc người viết skill phải nghĩ rõ "nhận gì, trả ra gì" trước khi viết. Không thể định nghĩa skill theo kiểu mơ hồ.


### Thư mục con curated

**BA_SKILL_SET.md**: Danh sách 8 kỹ năng tương ứng với 8 agents. Đây là mục lục nhẹ giúp AI biết toàn bộ portfolio kỹ năng mà không cần load hết chi tiết.

**BA_SKILL_ACTIVATION_MATRIX.md**: Bảng "cần làm gì thì dùng kỹ năng nào". Khác với Role Selection Matrix (tra theo tình huống), file này tra theo nhu cầu cụ thể của công việc.


### Thư mục con examples (7 file)

Mỗi file là ví dụ đã điền sẵn cho một kỹ năng, gồm mục đích và output cần tạo ra. AI học từ ví dụ cụ thể tốt hơn từ template trống, giống như học từ bài giải mẫu thay vì chỉ có công thức.


## Thư mục projects

### otp-login (9 file hoàn chỉnh)

Demo đầy đủ nhất, là tài liệu tham khảo quan trọng nhất của dự án. Đọc các file này trước khi bắt đầu dự án mới để biết output đúng trông như thế nào ở từng giai đoạn.

### hrm-quan-tri-nhan-su (10 file)

Demo với URD và SRS tách thành 2 file riêng do nội dung phức tạp hơn. Cho thấy hệ thống linh hoạt, số lượng file không cố định mà điều chỉnh theo quy mô dự án.


---

# PHẦN 3: LUỒNG CHẠY VÀ MỐI LIÊN KẾT

Phần này giải thích cách các thư mục và file kết nối với nhau, và dữ liệu chạy từ đâu đến đâu.


## Hai Loại Luồng Song Song

Hệ thống có hai luồng hoạt động đồng thời:

**Luồng 1: Cấu hình** - AI đọc các file trong core, roles, rules, governance, workflow, knowledge và memory để biết cách hoạt động. Luồng này xảy ra một lần khi bắt đầu phiên làm việc.

**Luồng 2: Dữ liệu** - Thông tin thô của bạn chạy qua từng agent, được biến đổi thành tài liệu BA hoàn chỉnh. Luồng này xảy ra liên tục trong quá trình làm việc.


## Luồng Cấu Hình - AI Đọc Gì Khi Bắt Đầu

```
Bước 1: Nắm luật chơi và nhân sự
  core/CORE_SYSTEM.md
  core/BA_AGENT_ROLES.md
  core/BA_OUTPUT_CONTRACT.md

Bước 2: Biết chi tiết từng agent
  roles/BA_ROLE_CATALOG.md
  roles/BA_ROLE_SELECTION_MATRIX.md
  roles/BA_RACI.md

Bước 3: Biết thứ tự và cách điều phối
  workflow/BA_END_TO_END_FLOW.md
  workflow/BA_ORCHESTRATION_FLOW.md

Bước 4: Biết tiêu chuẩn chất lượng
  rules/BA_QUALITY_GATES.md
  rules/BA_WRITING_RULES.md
  rules/BA_DEFINITION_OF_DONE.md
  rules/BA_DEFINITION_OF_READY.md

Bước 5: Biết xử lý xung đột và ngoại lệ
  governance/BA_RULE_PRECEDENCE.md
  governance/BA_CONFIRMATION_POLICY.md
  governance/BA_VERSIONING_POLICY.md

Bước 6: Nắm context dự án
  knowledge/ (3 file kiến thức tổ chức)
  memory/project/ (5 file bộ nhớ dự án)
```


## Luồng Dữ Liệu - 9 Giai Đoạn Từ Input Đến Output

### Giai đoạn 1: Tiếp Nhận - BA-1 Intake Checker

Đầu vào: Thông tin thô từ bạn (email, meeting notes, yêu cầu bằng lời).

AI đọc thêm: workflow/specialized/INTAKE_ANALYSIS_STANDARD.md để biết 7 điểm phải kiểm tra, và skills/examples/skill_intake_checker.md để biết cách thực hiện.

Mẫu dùng: templates/01_BA_INTAKE_TEMPLATE.md và templates/02_STAKEHOLDER_QUESTION_LIST_TEMPLATE.md.

Kiểm tra đạt: rules/BA_QUALITY_GATES.md Cổng 1 - phạm vi đã rõ, câu hỏi mở đã ghi, stakeholder đã xác định.

Kết quả tạo ra: projects/tên-dự-án/01_BA_INTAKE.md

Cập nhật bộ nhớ: memory/project/OPEN_QUESTIONS.md, ASSUMPTIONS.md, RISKS.md


### Giai đoạn 2: Viết Yêu Cầu - BA-2 Requirement Analyst

Đầu vào: 01_BA_INTAKE.md từ giai đoạn trước.

AI đọc thêm: knowledge/glossary.md, knowledge/business_rules.md để hiểu context tổ chức.

Mẫu dùng: templates/03_BUSINESS_REQUIREMENT_TEMPLATE.md.

Kiểm tra đạt: rules/BA_QUALITY_GATES.md Cổng 2 - yêu cầu có mã ID, nguồn gốc, mức độ ưu tiên.

Kết quả tạo ra: projects/tên-dự-án/02_BUSINESS_REQUIREMENTS.md

Cập nhật bộ nhớ: memory/project/DECISIONS.md


### Giai đoạn 3 và 4 - Có Thể Chạy Song Song

Hai giai đoạn này có thể thực hiện cùng lúc khi yêu cầu từ giai đoạn 2 đã đủ rõ.

**Giai đoạn 3: Viết Use Case - BA-3 Usecase Analyst**

Đầu vào: 02_BUSINESS_REQUIREMENTS.md.

Tiêu chuẩn áp dụng: workflow/specialized/USECASE_STANDARD.md - 11 trường bắt buộc.

Mẫu dùng: templates/04_USECASE_TABLE_TEMPLATE.md.

Kiểm tra đạt: Cổng 3 - mỗi UC có đủ thành phần bao gồm luồng ngoại lệ.

Kết quả tạo ra: projects/tên-dự-án/03_USECASE_BASELINE.md


**Giai đoạn 4: Vẽ Luồng Nghiệp Vụ - BA-4 Flow Modeler**

Đầu vào: 02_BUSINESS_REQUIREMENTS.md.

Mẫu dùng: templates/05_BUSINESS_FLOW_TEMPLATE.md (bảng bước + sơ đồ).

Kết quả tạo ra: projects/tên-dự-án/04_BUSINESS_FLOW.md


### Giai đoạn 5: Viết Đặc Tả - BA-5 URD/SRS Writer

Đầu vào: 02 + 03 + 04 (yêu cầu + use case + luồng).

Tiêu chuẩn áp dụng: workflow/specialized/URD_STANDARD.md và SRS_FUNCTION_STANDARD.md.

Mẫu dùng: templates/06_URD_TEMPLATE.md và 07_SRS_FUNCTION_TEMPLATE.md.

Kiểm tra xung đột: governance/BA_RULE_PRECEDENCE.md nếu có quy tắc mâu thuẫn, governance/BA_CONFIRMATION_POLICY.md nếu cần hỏi xác nhận.

Kiểm tra đạt: Cổng 4 - đặc tả có thể kiểm thử.

Kết quả tạo ra: projects/tên-dự-án/05_URD_SRS_DRAFT.md (hoặc 2 file riêng nếu phức tạp)


### Giai đoạn 6: Viết Tiêu Chí Chấp Nhận - BA-6 AC Writer

Đầu vào: 05_URD_SRS_DRAFT.md.

Tiêu chuẩn áp dụng: workflow/specialized/ACCEPTANCE_CRITERIA_STANDARD.md.

Mẫu dùng: templates/08_ACCEPTANCE_CRITERIA_TEMPLATE.md.

Kiểm tra đạt: Cổng 4 - tiêu chí có thể kiểm thử và quan sát được.

Kết quả tạo ra: projects/tên-dự-án/06_ACCEPTANCE_CRITERIA.md


### Giai đoạn 7: Kiểm Tra Liên Kết - BA-7 Traceability Controller

Đầu vào: 02 + 03 + 05 + 06 (toàn bộ tài liệu chính).

Tiêu chuẩn áp dụng: workflow/specialized/TRACEABILITY_STANDARD.md - mỗi SRS phải có ít nhất 1 BR, 1 UC, 1 AC.

Mẫu dùng: templates/09_TRACEABILITY_MATRIX_TEMPLATE.md.

Kiểm tra đạt: Cổng 5 - BR → UC → SRS → AC liên kết 100%, khoảng trống đã ghi rõ người chịu trách nhiệm.

Kết quả tạo ra: projects/tên-dự-án/07_TRACEABILITY_MATRIX.md

Nếu có khoảng trống: Tạo danh sách khoảng trống, gán người phụ trách, sửa rồi chạy lại.


### Giai đoạn 8: Review Toàn Bộ - BA-8 BA Reviewer

Đầu vào: Toàn bộ tài liệu từ giai đoạn 1 đến 7.

Mẫu dùng: workflow/BA_REVIEW_TEMPLATE.md.

Kiểm tra đạt: rules/BA_DEFINITION_OF_DONE.md - không còn P0, P1 đã được ghi nhận.

Kết quả tạo ra: projects/tên-dự-án/08_BA_REVIEW_LOG.md

Nếu có P0 hoặc P1: Quay về giai đoạn có vấn đề, sửa, chạy lại BA-7 và BA-8.


### Giai đoạn 9: Đóng Gói Bàn Giao - BA-0 Orchestrator

Đầu vào: Toàn bộ tài liệu đã qua review, không còn P0.

Bổ sung từ bộ nhớ: memory/project/ (5 file) để đưa vào gói bàn giao.

Mẫu dùng: templates/11_ASSUMPTION_RISK_LOG_TEMPLATE.md và 12_BA_HANDOFF_PACKAGE_TEMPLATE.md.

Kiểm tra cuối: Cổng 6 - Dev/QA nhận xong có thể làm việc ngay.

Kết quả tạo ra: projects/tên-dự-án/09_HANDOFF_PACKAGE.md

Bước cuối: Chạy convert_to_word.py để xuất ra file Word trong thư mục word_output.


## Sơ Đồ Liên Kết Giữa Các Thư Mục

```
core (nền tảng)
  |
  +--> roles (phân công)
        |
        +--> governance (xử lý ngoại lệ)
        +--> rules (kiểm soát chất lượng)
        +--> workflow (thứ tự làm việc)
              |
              +--> knowledge (kiến thức tổ chức)
              +--> memory (bộ nhớ dự án)
                    |
                    +--> skills (cách thực hiện)
                    +--> templates (mẫu tài liệu)
                          |
                          +--> projects (kết quả cuối)
```


## Chuỗi Traceability Xuyên Suốt Toàn Dự Án

Một trong những đặc điểm quan trọng nhất của hệ thống là chuỗi liên kết chạy xuyên suốt từ yêu cầu nghiệp vụ đến tiêu chí kiểm thử:

BR-001 (file 02) --> UC-001 (file 03) --> SRS-001 (file 05) --> AC-001 (file 06)

Mỗi yêu cầu nghiệp vụ phải có use case tương ứng. Mỗi use case phải có đặc tả chức năng. Mỗi đặc tả chức năng phải có tiêu chí chấp nhận. BA-7 kiểm tra toàn bộ chuỗi này và ghi rõ bất kỳ chỗ nào bị gãy.


## Cơ Chế Xử Lý Khi Có Vấn Đề

Khi BA-8 phát hiện vấn đề nghiêm trọng:

- Nếu vấn đề trong use case: Quay về giai đoạn 3, sửa, rồi chạy lại giai đoạn 5, 6, 7, 8.
- Nếu vấn đề trong đặc tả: Quay về giai đoạn 5, sửa, rồi chạy lại giai đoạn 6, 7, 8.
- Nếu tiêu chí chấp nhận không đúng: Quay về giai đoạn 6, sửa, rồi chạy lại giai đoạn 7, 8.
- Nếu thiếu liên kết traceability: Quay về giai đoạn 7, bổ sung, rồi chạy lại giai đoạn 8.

Khi AI gặp câu hỏi chưa có câu trả lời: Ghi vào memory/project/OPEN_QUESTIONS.md, đánh dấu trạng thái "Mở", chờ bạn hỏi PO hoặc stakeholder, nhận câu trả lời, ghi vào DECISIONS.md, cập nhật file liên quan, rồi tiếp tục.


---

# PHẦN 4: HƯỚNG DẪN SỬ DỤNG NHANH

## Cách Bắt Đầu Một Dự Án Mới

**Bước 1**: Tạo thư mục mới trong projects với tên dự án, ví dụ projects/ten-du-an/.

**Bước 2**: Chuẩn bị thông tin đầu vào: mô tả tính năng cần phân tích, tên dự án, người yêu cầu, deadline (nếu có), tài liệu tham chiếu như email hay ghi chú cuộc họp.

**Bước 3**: Cung cấp thông tin cho AI và yêu cầu bắt đầu từ BA-1 Intake Checker, lưu kết quả vào file 01_BA_INTAKE.md.

**Bước 4**: Lần lượt thực hiện từng giai đoạn, lưu kết quả vào các file 02 đến 09.

**Bước 5**: Sau khi có đủ file Markdown, chạy lệnh sau để xuất ra Word:
```
python3 convert_to_word.py projects/ten-du-an
```


## Thứ Tự Đọc Để Hiểu Hệ Thống

Nếu bạn muốn hiểu hệ thống từ gốc, đọc theo thứ tự này:

1. core/CORE_SYSTEM.md - hiểu nguyên tắc hoạt động
2. core/BA_AGENT_ROLES.md - biết có những agent nào
3. core/BA_OUTPUT_CONTRACT.md - biết format output bắt buộc
4. roles/BA_ROLE_CATALOG.md - hiểu chi tiết từng agent
5. workflow/BA_END_TO_END_FLOW.md - hiểu thứ tự làm việc
6. Xem projects/otp-login/ - thấy kết quả thực tế trông như thế nào


## Lưu Ý Quan Trọng Khi Sử Dụng

Nên làm:
- Luôn bắt đầu bằng BA-1 dù input có vẻ đầy đủ, vì thường vẫn thiếu thông tin.
- Ghi tất cả câu hỏi mở thay vì tự điền giả định.
- Dùng mã ID nhất quán từ đầu để traceability dễ kiểm tra.
- Lưu file sau mỗi giai đoạn để có checkpoint rõ ràng.
- Đọc file otp-login trước khi bắt đầu dự án đầu tiên.

Không nên làm:
- Bỏ qua BA-1 vì nghĩ input đã rõ ràng.
- Chạy BA-7 và BA-8 trước khi hoàn thành BA-5 và BA-6.
- Để AI tự quyết định những việc thuộc quyền PO như phạm vi, quy tắc nghiệp vụ, mức độ ưu tiên.
- Để một phiên chat kéo dài quá nhiều nội dung vì AI sẽ mất context.


---

*Tài liệu này tổng hợp phân tích từ toàn bộ cấu trúc dự án BA-AI-Workflows.*
*Phiên bản 1.0 - Ngày 04/06/2026*
