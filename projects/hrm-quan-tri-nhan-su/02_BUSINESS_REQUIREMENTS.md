# BUSINESS REQUIREMENTS
## Feature: Quản Trị Nhân Sự (HRM) — Chấm công, Nghỉ phép, Lương, Năng lực, KPI

---

## Module 1: Chấm Công (Attendance Management)

| BR ID | Requirement | Rationale | Source | Priority | Status | Notes |
|---|---|---|---|---|---|---|
| BR-ATT-001 | Hệ thống phải ghi nhận giờ vào (check-in) và giờ ra (check-out) của từng nhân viên mỗi ngày làm việc | Cơ sở tính lương, OT, đi trễ/về sớm | HR Director | Must | Approved | |
| BR-ATT-002 | Hệ thống phải tự động tính số giờ làm việc thực tế, giờ OT, số phút đi trễ/về sớm theo ca làm việc | Loại bỏ tính toán thủ công | HR Director | Must | Approved | |
| BR-ATT-003 | Hệ thống phải cho phép tích hợp dữ liệu từ máy chấm công (file CSV hoặc API) | Nguồn dữ liệu chấm công chính xác | IT Admin | Must | Approved | |
| BR-ATT-004 | HR/Admin phải có thể chỉnh sửa bản ghi chấm công thủ công khi có lỗi máy hoặc nhân viên quên chấm, với approval workflow | Kiểm soát gian lận, audit trail | HR Manager | Must | Approved | Cần ghi log người chỉnh sửa |
| BR-ATT-005 | Hệ thống phải tạo báo cáo chấm công theo ngày, tuần, tháng cho từng nhân viên và theo bộ phận | Theo dõi chuyên cần, làm cơ sở tính lương | HR Manager | Must | Approved | |
| BR-ATT-006 | Nhân viên phải có thể xem lịch sử chấm công cá nhân của mình qua giao diện self-service | Minh bạch, giảm khiếu nại HR | Employee | Should | Approved | |
| BR-ATT-007 | Hệ thống phải hỗ trợ nhiều ca làm việc (shift): sáng, chiều, tối, ca đêm, ca linh hoạt | Đáp ứng đa dạng mô hình làm việc | HR Manager | Must | Approved | |
| BR-ATT-008 | Hệ thống phải cảnh báo tự động khi phát hiện anomaly: nhân viên không chấm công >1 ngày không có đơn phép | Phát hiện vắng mặt không phép | HR Manager | Should | Approved | |

---

## Module 2: Đơn Từ Nghỉ Phép (Leave Management)

| BR ID | Requirement | Rationale | Source | Priority | Status | Notes |
|---|---|---|---|---|---|---|
| BR-LV-001 | Hệ thống phải cho phép nhân viên nộp đơn xin nghỉ phép online với các loại: Annual Leave, Sick Leave, Unpaid Leave, Maternity/Paternity Leave, Emergency Leave | Thay thế quy trình giấy tờ | HR Director | Must | Approved | |
| BR-LV-002 | Hệ thống phải hỗ trợ workflow duyệt phép đa cấp: Quản lý trực tiếp → HR Manager, có thể từ chối và yêu cầu giải trình | Kiểm soát và minh bạch | HR Director | Must | Approved | |
| BR-LV-003 | Hệ thống phải tự động tính và cập nhật số ngày phép còn lại theo từng loại phép sau mỗi lần được duyệt | Tránh vượt phép | HR Director | Must | Approved | |
| BR-LV-004 | Hệ thống phải gửi thông báo email/notification đến người duyệt khi có đơn mới và đến nhân viên khi đơn được duyệt/từ chối | Đảm bảo quy trình không bị block | PO | Must | Approved | |
| BR-LV-005 | HR phải có thể cấu hình số ngày phép cho từng loại hợp đồng (full-time: 12 ngày/năm, probation: 0, part-time: tỷ lệ) theo quy định | Tuân thủ Luật LĐ | Legal/HR | Must | Approved | |
| BR-LV-006 | Hệ thống phải cho phép chuyển phép tồn (tối đa 5 ngày) sang năm sau và reset vào ngày 31/12 | Theo chính sách nội bộ | HR Director | Must | Approved | |
| BR-LV-007 | Nhân viên phải có thể hủy đơn nghỉ phép đã được duyệt nếu chưa đến ngày nghỉ, với approval của quản lý | Linh hoạt | Employee | Should | Approved | |
| BR-LV-008 | Hệ thống phải hiển thị lịch nghỉ phép của team để tránh xung đột khi quản lý duyệt | Quản lý nhân lực | Line Manager | Should | Approved | |
| BR-LV-009 | HR phải có thể xuất báo cáo tổng hợp nghỉ phép theo bộ phận, theo tháng/quý/năm | Báo cáo quản lý | HR Manager | Must | Approved | |

---

## Module 3: Tính Lương (Payroll)

| BR ID | Requirement | Rationale | Source | Priority | Status | Notes |
|---|---|---|---|---|---|---|
| BR-PAY-001 | Hệ thống phải tự động tính lương hàng tháng dựa trên dữ liệu chấm công, bao gồm: lương cơ bản, OT, phụ cấp, khấu trừ vắng mặt | Chính xác, nhanh chóng | Payroll Accountant | Must | Approved | |
| BR-PAY-002 | Hệ thống phải tính BHXH (8%), BHYT (1.5%), BHTN (1%) từ phía nhân viên và phần đóng góp của DN | Tuân thủ pháp luật | Legal | Must | Approved | |
| BR-PAY-003 | Hệ thống phải tính thuế Thu nhập cá nhân (TNCN) theo biểu lũy tiến 7 bậc của Việt Nam, hỗ trợ giảm trừ gia cảnh (11 triệu bản thân + 4.4 triệu/người phụ thuộc) | Tuân thủ Luật Thuế | Legal | Must | Approved | |
| BR-PAY-004 | Hệ thống phải tính lương OT theo hệ số: 1.5x ngày thường, 2x cuối tuần, 3x ngày lễ (Luật LĐ VN 2019) | Tuân thủ pháp luật | Legal | Must | Approved | |
| BR-PAY-005 | HR phải có thể khai báo và quản lý các loại phụ cấp (ăn trưa, xăng xe, điện thoại, nhà ở, chuyên cần) cho từng nhân viên | Linh hoạt phụ cấp | HR Manager | Must | Approved | |
| BR-PAY-006 | Hệ thống phải phát hành phiếu lương (payslip) điện tử cho từng nhân viên sau khi chốt lương | Minh bạch | Employee | Must | Approved | Ẩn thông tin nhạy cảm của người khác |
| BR-PAY-007 | HR phải có thể xuất file lương theo định dạng ngân hàng (Vietcombank, VietinBank, BIDV) để thanh toán hàng loạt | Tự động hóa thanh toán | Payroll Accountant | Must | Approved | |
| BR-PAY-008 | Hệ thống phải có quy trình "lock" bảng lương sau khi HR chốt, ngăn thay đổi ngẫu nhiên và ghi lại lịch sử phiên bản | Audit trail, kiểm soát | Payroll Accountant | Must | Approved | |
| BR-PAY-009 | Hệ thống phải cho phép điều chỉnh bảng lương trước khi lock (thêm khoản thưởng/khấu trừ bất thường) với approval | Linh hoạt | HR Manager | Must | Approved | |
| BR-PAY-010 | Hệ thống phải xuất báo cáo tổng hợp lương theo bộ phận, tháng, năm; PIT report (tờ khai quyết toán thuế) | Tuân thủ và quản trị | Payroll Accountant | Must | Approved | |

---

## Module 4: Khung Năng Lực (Competency Framework)

| BR ID | Requirement | Rationale | Source | Priority | Status | Notes |
|---|---|---|---|---|---|---|
| BR-COM-001 | HR phải có thể định nghĩa Competency Framework gồm: tên năng lực, mô tả, chỉ số hành vi (behavioral indicators) theo từng cấp độ (1-5) | Chuẩn hóa đánh giá | HR Director | Must | Approved | |
| BR-COM-002 | HR phải có thể gán yêu cầu năng lực (required level) cho từng vị trí công việc (Job Position) | Xác định kỳ vọng rõ ràng | HR Director | Must | Approved | |
| BR-COM-003 | Manager và nhân viên phải có thể thực hiện đánh giá năng lực định kỳ (360-degree hoặc top-down) | Phát triển nhân sự | HR Director | Must | Approved | |
| BR-COM-004 | Hệ thống phải tự động tạo Gap Analysis: so sánh mức năng lực thực tế vs yêu cầu vị trí | Xác định nhu cầu đào tạo | HR Manager | Must | Approved | |
| BR-COM-005 | HR phải có thể xem lịch sử đánh giá năng lực theo từng kỳ và theo dõi xu hướng phát triển | Theo dõi lộ trình | HR Manager | Should | Approved | |
| BR-COM-006 | Hệ thống phải gửi nhắc nhở (reminder) khi đến kỳ đánh giá năng lực | Đảm bảo đúng hạn | HR Manager | Should | Approved | |

---

## Module 5: KPI

| BR ID | Requirement | Rationale | Source | Priority | Status | Notes |
|---|---|---|---|---|---|---|
| BR-KPI-001 | Manager phải có thể thiết lập mục tiêu KPI cho từng nhân viên theo kỳ (quý/năm), gồm: tên KPI, mô tả, đơn vị đo, target, trọng số (%) | Đo lường hiệu suất | HR Director | Must | Approved | Tổng trọng số = 100% |
| BR-KPI-002 | Nhân viên phải có thể cập nhật tiến độ thực hiện KPI (actual value) theo tháng | Tự chủ và minh bạch | Employee | Must | Approved | |
| BR-KPI-003 | Hệ thống phải tự động tính điểm KPI tổng hợp dựa trên kết quả thực tế và trọng số từng chỉ tiêu | Khách quan | HR Director | Must | Approved | |
| BR-KPI-004 | HR/Manager phải có thể xem dashboard KPI tổng quan theo bộ phận, nhân viên, kỳ đánh giá | Quản trị hiệu suất | HR Manager | Must | Approved | |
| BR-KPI-005 | Hệ thống phải hỗ trợ liên kết điểm KPI với chính sách thưởng (bonus formula) | Gắn kết tài chính với hiệu suất | HR Director | Should | Approved | |
| BR-KPI-006 | Manager phải có thể comment, thảo luận về KPI với nhân viên trong hệ thống | Feedback văn hóa | PO | Should | Approved | |

---

## Business Rules (Cross-Module)

| Rule ID | Rule | Applies To | Source | Notes |
|---|---|---|---|---|
| RULE-HR-001 | Ngày công tính theo lịch làm việc của công ty (bỏ qua ngày nghỉ lễ quốc gia theo lịch VN) | Attendance, Payroll | Labor Law | |
| RULE-HR-002 | OT chỉ tính khi vượt quá 8 giờ/ngày hoặc theo ca được định nghĩa | Attendance, Payroll | Labor Law | |
| RULE-HR-003 | Tổng OT không được vượt 200 giờ/năm (hoặc 300 giờ theo đặc thù ngành) | Payroll | Labor Law 2019 | |
| RULE-HR-004 | Sick Leave không quá 30 ngày/năm nếu đóng BHXH đủ 12 tháng | Leave | Labor Law | |
| RULE-HR-005 | Phép Maternity: 6 tháng cho nữ; Paternity: 5-14 ngày cho nam (tùy số con/sinh đôi) | Leave | Labor Law | |
| RULE-HR-006 | Bảng lương chỉ được lock bởi HR Manager hoặc Payroll Accountant | Payroll | Internal policy | |
| RULE-HR-007 | Dữ liệu lương và chấm công chỉ hiển thị cho: chính nhân viên đó, quản lý trực tiếp, HR, Board | Data Access | Privacy policy | |
| RULE-HR-008 | KPI phải được nhân viên xác nhận (acknowledge) sau khi Manager thiết lập | KPI | Performance policy | |
| RULE-HR-009 | Tổng trọng số KPI của một nhân viên trong 1 kỳ phải bằng 100% | KPI | Performance policy | |
| RULE-HR-010 | Đánh giá năng lực phải được thực hiện ít nhất 1 lần/năm | Competency | HR policy | |

---

## Scope Notes
- In:
  - 5 module chính: Chấm công, Nghỉ phép, Tính lương, Khung năng lực, KPI
  - Quy trình theo Luật Lao động Việt Nam
  - Self-service portal cho nhân viên
  - Dashboard và báo cáo cho HR, Manager
- Out:
  - Tuyển dụng, Onboarding
  - Đào tạo (LMS)
  - Mobile app giai đoạn 1
  - Nộp báo cáo BHXH lên cơ quan nhà nước tự động
