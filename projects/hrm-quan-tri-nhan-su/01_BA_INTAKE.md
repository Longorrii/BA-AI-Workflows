# BA INTAKE

## Project
- Project name: Human Resource Management System (HRM)
- Module/feature: Quản Trị Nhân Sự — Chấm công, Đơn từ nghỉ phép, Tính lương, Khung năng lực, KPI
- Request date: 2026-05-29
- Requester: HR Director / Product Owner
- BA owner: BA-AI-Workflows

---

## Business Context
- Problem statement: Doanh nghiệp đang quản lý nhân sự thủ công qua Excel và giấy tờ, dẫn đến sai sót chấm công, tính lương không chính xác, quy trình duyệt phép chậm trễ, thiếu dữ liệu đánh giá năng lực và KPI. Chi phí vận hành HR cao, thiếu minh bạch và khó audit.
- Business goal: Xây dựng hệ thống HRM tập trung, tự động hóa toàn bộ quy trình: chấm công → tính lương → quản lý nghỉ phép → đánh giá năng lực → theo dõi KPI, giúp HR tiết kiệm 60% thời gian xử lý thủ công và đảm bảo tính chính xác, minh bạch.
- Current process: Nhân viên chấm công bằng thẻ từ/vân tay (dữ liệu không tích hợp) → HR xuất báo cáo cuối tháng thủ công → tính lương Excel → gửi phiếu lương email cá nhân → duyệt phép qua email/giấy → không có hệ thống đánh giá KPI tập trung.
- Target process: Nhân viên chấm công tự động (app/máy chấm công) → dữ liệu chấm công tích hợp real-time → tính lương tự động cuối tháng → nhân viên nộp đơn phép online → quản lý duyệt online → HR quản lý khung năng lực → Manager đặt và theo dõi KPI → hệ thống tổng hợp báo cáo.

---

## Scope
- In scope:
  - **Module 1 - Chấm công**: Ghi nhận giờ vào/ra, tính giờ làm, OT, đi trễ/về sớm; tích hợp máy chấm công; báo cáo chấm công tháng
  - **Module 2 - Đơn từ nghỉ phép**: Nộp đơn xin nghỉ (Annual Leave, Sick Leave, Unpaid Leave, Maternity/Paternity); workflow duyệt đa cấp (quản lý trực tiếp → HR); quản lý số ngày phép tồn
  - **Module 3 - Tính lương**: Tự động tính lương dựa trên chấm công (lương cơ bản + OT + phụ cấp - khấu trừ - bảo hiểm - thuế TNCN); phát hành payslip; xuất file ngân hàng
  - **Module 4 - Khung năng lực**: Định nghĩa competency framework theo vị trí; đánh giá năng lực nhân viên định kỳ; gap analysis
  - **Module 5 - KPI**: Thiết lập mục tiêu KPI (OKR/BSC); tracking tiến độ; đánh giá kết quả cuối kỳ; liên kết KPI với lương thưởng
- Out of scope:
  - Tuyển dụng (Recruitment) và onboarding tự động
  - Hệ thống đào tạo (LMS/e-learning)
  - Quản lý tài sản nhân viên
  - BHXH tự động nộp lên cơ quan nhà nước
  - Mobile app (giai đoạn 1)
- Dependencies:
  - Hệ thống máy chấm công (vân tay/thẻ từ) — cần API hoặc file export
  - Hệ thống ngân hàng (xuất file lương)
  - Email/notification service
  - Active Directory / SSO (đăng nhập nhân viên)
  - Hệ thống kế toán (liên kết bảng lương)
- Constraints:
  - Tuân thủ Luật Lao động Việt Nam (Bộ luật lao động 2019, Nghị định 145/2020/NĐ-CP)
  - Thuế TNCN tính theo biểu lũy tiến 7 bậc Việt Nam
  - BHXH: 17.5% DN + 8% NV; BHYT: 3% DN + 1.5% NV; BHTN: 1% DN + 1% NV
  - Dữ liệu nhân sự phải bảo mật theo quy định PDPA/nội bộ
  - Hệ thống phải xử lý đồng thời ít nhất 500 nhân viên

---

## Stakeholders
| Name/Role | Responsibility | Decision Power | Notes |
|---|---|---|---|
| HR Director | Xác nhận scope, quy trình, nghiệm thu | High | Người yêu cầu chính |
| HR Manager | Vận hành hàng ngày, nhập liệu, phê duyệt | Medium | Key user |
| Line Manager / Quản lý bộ phận | Duyệt đơn nghỉ phép, đánh giá KPI | Medium | Approver trong workflow |
| Nhân viên (Employee) | Self-service: xem lương, nộp đơn, xem KPI | Low | End user |
| Payroll Accountant | Kiểm tra tính lương, xuất báo cáo kế toán | High | Subject matter expert |
| IT Admin | Tích hợp máy chấm công, SSO, hạ tầng | Medium | Technical dependency |
| Product Owner | Ưu tiên backlog, sign-off release | High | |
| BA | Phân tích, tài liệu hóa | Medium | |
| Dev Team | Implement | Medium | |
| QA Team | Test | Medium | |
| Legal/Compliance | Review tuân thủ pháp luật lao động | High | Cần sign-off trước go-live |

---

## Source Documents
| Source | Type | Owner | Link/Location | Notes |
|---|---|---|---|---|
| Bộ luật lao động 2019 | Legal | Chính phủ VN | /docs/labor-law-2019.pdf | Nghỉ phép, OT, lương tối thiểu |
| Nghị định 145/2020/NĐ-CP | Legal | Bộ LĐ-TB-XH | /docs/nd145-2020.pdf | Chi tiết quy định lao động |
| Quy chế lương thưởng nội bộ | Internal policy | HR Director | /docs/payroll-policy-v2.pdf | Phụ cấp, thưởng, công thức tính OT |
| Máy chấm công — tài liệu kỹ thuật | Technical spec | IT Admin | /docs/attendance-device-api.pdf | Format export dữ liệu |
| Khung năng lực hiện tại | HR document | HR Manager | /docs/competency-framework-draft.xlsx | Draft, cần hoàn thiện |
| Mẫu KPI 2025 | HR document | HR Director | /docs/kpi-template-2025.xlsx | Áp dụng cho năm hiện tại |

---

## Initial Questions
- OQ-001: Quy trình duyệt nghỉ phép có bao nhiêu cấp phê duyệt? Chỉ quản lý trực tiếp hay cần HR duyệt thêm?
- OQ-002: OT (tăng ca) có cần phê duyệt trước hay chỉ ghi nhận sau thực tế?
- OQ-003: Công thức tính lương OT theo Luật LĐ hay có chính sách riêng của công ty?
- OQ-004: Số ngày phép năm được phép chuyển sang năm sau không? Giới hạn bao nhiêu ngày?
- OQ-005: KPI được đánh giá theo chu kỳ nào: tháng, quý, hay năm?
- OQ-006: Khung năng lực áp dụng cho tất cả các vị trí hay chỉ một số cấp bậc nhất định?
- OQ-007: Hệ thống cần tích hợp với phần mềm kế toán nào hiện tại? (MISA, Fast Accounting, SAP…)
- OQ-008: Thuế TNCN có áp dụng cho người nước ngoài không? Cần xử lý riêng không?
- OQ-009: Nhân viên part-time/hợp đồng ngắn hạn có tính lương theo cách khác không?
- OQ-010: Ai có quyền chỉnh sửa chấm công thủ công khi máy lỗi? Cần approval workflow không?

---

## Assumptions
- ASM-001: Máy chấm công hiện tại có thể export file CSV hoặc có API để tích hợp.
- ASM-002: Mỗi nhân viên có 1 tài khoản duy nhất trong hệ thống, định danh bằng mã nhân viên (Employee ID).
- ASM-003: Quy trình duyệt nghỉ phép 2 cấp: Quản lý trực tiếp → HR Manager.
- ASM-004: Lương cơ bản tính theo tháng (30 ngày), trả vào ngày 15 tháng sau.
- ASM-005: OT được tính: 150% lương ngày thường, 200% ngày cuối tuần, 300% ngày lễ (theo Luật LĐ VN).
- ASM-006: Mỗi nhân viên full-time được 12 ngày phép năm theo luật; phép tích lũy, chuyển tối đa 5 ngày sang năm sau.
- ASM-007: KPI được đánh giá theo quý (Q1, Q2, Q3, Q4).
- ASM-008: Hệ thống sẽ dùng SSO qua Active Directory của công ty.
- ASM-009: Ngôn ngữ hệ thống: Tiếng Việt (primary), có thể mở rộng tiếng Anh sau.
- ASM-010: Dữ liệu nhân viên hiện tại sẽ được migration từ Excel/hệ thống cũ.

---

## Risks
- RSK-001: Tích hợp máy chấm công phức tạp nếu thiết bị không có API chuẩn → Cần đánh giá kỹ thiết bị trước khi thiết kế.
- RSK-002: Công thức tính lương phức tạp, dễ sai lệch nếu không được nghiệm thu kỹ bởi kế toán → Cần UAT chặt chẽ với Payroll Accountant.
- RSK-003: Nhân viên không quen công nghệ, khó áp dụng self-service → Cần training và tài liệu hướng dẫn.
- RSK-004: Thay đổi pháp luật lao động/thuế trong quá trình phát triển → Cần thiết kế linh hoạt, có cấu hình rule động.
- RSK-005: Migration dữ liệu từ Excel có thể sai sót → Cần data validation và parallel run trước go-live.
- RSK-006: Performance khi tính lương đồng loạt cuối tháng cho 500+ nhân viên → Cần xử lý batch job.

---

## Intake Readiness
- Ready for requirement analysis: Yes
- Reason: Business context rõ ràng, 5 module được xác định, stakeholders đầy đủ, legal framework xác định. Một số open questions cần làm rõ nhưng không block phân tích yêu cầu cốt lõi.
