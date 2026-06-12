# USECASE BASELINE
## Feature: Quản Trị Nhân Sự (HRM)

---

## Use Case Table — Module 1: Chấm Công

| UC ID | Use Case Name | Actor(s) | Related BR | Priority | Notes |
|---|---|---|---|---|---|
| UC-ATT-001 | Đồng bộ dữ liệu từ máy chấm công | System / IT Admin | BR-ATT-001, BR-ATT-003 | Must | Scheduled job hoặc trigger thủ công |
| UC-ATT-002 | Xem bảng chấm công cá nhân | Nhân viên | BR-ATT-001, BR-ATT-006 | Must | Theo ngày/tuần/tháng |
| UC-ATT-003 | Xem & xuất báo cáo chấm công bộ phận | HR Manager, Line Manager | BR-ATT-005 | Must | |
| UC-ATT-004 | Chỉnh sửa chấm công thủ công | HR Admin | BR-ATT-004 | Must | Cần approval |
| UC-ATT-005 | Duyệt yêu cầu chỉnh sửa chấm công | Line Manager / HR Manager | BR-ATT-004 | Must | |
| UC-ATT-006 | Cấu hình ca làm việc (shift) | HR Admin | BR-ATT-007 | Must | Sáng/chiều/tối/linh hoạt |
| UC-ATT-007 | Nhận cảnh báo vắng mặt không phép | HR Manager, System | BR-ATT-008 | Should | Notification tự động |
| UC-ATT-008 | Xuất báo cáo chuyên cần tháng | HR Manager | BR-ATT-005 | Must | Dùng cho tính lương |

---

## Use Case Table — Module 2: Đơn Từ Nghỉ Phép

| UC ID | Use Case Name | Actor(s) | Related BR | Priority | Notes |
|---|---|---|---|---|---|
| UC-LV-001 | Nộp đơn xin nghỉ phép | Nhân viên | BR-LV-001 | Must | |
| UC-LV-002 | Xem trạng thái đơn nghỉ phép | Nhân viên | BR-LV-001, BR-LV-004 | Must | |
| UC-LV-003 | Duyệt đơn nghỉ phép (cấp 1 — Quản lý) | Line Manager | BR-LV-002 | Must | |
| UC-LV-004 | Duyệt đơn nghỉ phép (cấp 2 — HR) | HR Manager | BR-LV-002 | Must | |
| UC-LV-005 | Từ chối đơn nghỉ phép với lý do | Line Manager / HR Manager | BR-LV-002 | Must | |
| UC-LV-006 | Hủy đơn nghỉ phép đã duyệt | Nhân viên | BR-LV-007 | Should | Cần approval |
| UC-LV-007 | Xem số ngày phép còn lại theo loại | Nhân viên, HR Manager | BR-LV-003 | Must | |
| UC-LV-008 | Xem lịch nghỉ phép của team | Line Manager | BR-LV-008 | Should | Calendar view |
| UC-LV-009 | Cấu hình chính sách phép | HR Admin | BR-LV-005, BR-LV-006 | Must | Số ngày, loại, chuyển phép |
| UC-LV-010 | Xuất báo cáo nghỉ phép | HR Manager | BR-LV-009 | Must | |
| UC-LV-011 | Gửi thông báo duyệt/từ chối đơn | System | BR-LV-004 | Must | Email + in-app notification |

---

## Use Case Table — Module 3: Tính Lương

| UC ID | Use Case Name | Actor(s) | Related BR | Priority | Notes |
|---|---|---|---|---|---|
| UC-PAY-001 | Khởi chạy tính lương tháng | HR Manager / Payroll Accountant | BR-PAY-001 | Must | Trigger sau khi lock chấm công |
| UC-PAY-002 | Xem chi tiết bảng tính lương | HR Manager, Payroll Accountant | BR-PAY-001, BR-PAY-002, BR-PAY-003 | Must | Breakdown từng khoản |
| UC-PAY-003 | Điều chỉnh bảng lương (thưởng/khấu trừ bất thường) | HR Manager | BR-PAY-009 | Must | Trước khi lock |
| UC-PAY-004 | Phê duyệt bảng lương điều chỉnh | Payroll Accountant / HR Director | BR-PAY-009 | Must | |
| UC-PAY-005 | Lock bảng lương | Payroll Accountant | BR-PAY-008 | Must | Sau khi đã review |
| UC-PAY-006 | Phát hành phiếu lương (payslip) cho nhân viên | System / HR | BR-PAY-006 | Must | Email + xem online |
| UC-PAY-007 | Xem phiếu lương cá nhân | Nhân viên | BR-PAY-006 | Must | |
| UC-PAY-008 | Xuất file lương ngân hàng | HR Manager | BR-PAY-007 | Must | VCB, VietinBank, BIDV format |
| UC-PAY-009 | Quản lý phụ cấp nhân viên | HR Admin | BR-PAY-005 | Must | |
| UC-PAY-010 | Xuất báo cáo lương tổng hợp | HR Manager, Payroll Accountant | BR-PAY-010 | Must | |
| UC-PAY-011 | Xuất tờ khai PIT (quyết toán thuế TNCN) | HR Manager | BR-PAY-010 | Must | |
| UC-PAY-012 | Cấu hình công thức lương | HR Admin | BR-PAY-001 to BR-PAY-004 | Must | |

---

## Use Case Table — Module 4: Khung Năng Lực

| UC ID | Use Case Name | Actor(s) | Related BR | Priority | Notes |
|---|---|---|---|---|---|
| UC-COM-001 | Tạo / chỉnh sửa Competency Dictionary | HR Admin | BR-COM-001 | Must | Danh mục năng lực, mức 1-5 |
| UC-COM-002 | Gán năng lực yêu cầu cho Job Position | HR Admin | BR-COM-002 | Must | |
| UC-COM-003 | Thực hiện đánh giá năng lực (Assessor) | Manager / HR | BR-COM-003 | Must | |
| UC-COM-004 | Tự đánh giá năng lực (Self-assessment) | Nhân viên | BR-COM-003 | Should | |
| UC-COM-005 | Xem kết quả đánh giá và Gap Analysis | HR Manager, Manager, Nhân viên | BR-COM-004 | Must | |
| UC-COM-006 | Xem lịch sử đánh giá năng lực | HR Manager | BR-COM-005 | Should | |
| UC-COM-007 | Nhắc nhở kỳ đánh giá năng lực | System | BR-COM-006 | Should | |

---

## Use Case Table — Module 5: KPI

| UC ID | Use Case Name | Actor(s) | Related BR | Priority | Notes |
|---|---|---|---|---|---|
| UC-KPI-001 | Thiết lập mục tiêu KPI cho nhân viên | Manager | BR-KPI-001 | Must | |
| UC-KPI-002 | Xác nhận KPI đã được thiết lập | Nhân viên | BR-KPI-001, RULE-HR-008 | Must | Acknowledge |
| UC-KPI-003 | Cập nhật tiến độ KPI (actual value) | Nhân viên | BR-KPI-002 | Must | Hàng tháng |
| UC-KPI-004 | Xem dashboard KPI cá nhân | Nhân viên | BR-KPI-004 | Must | |
| UC-KPI-005 | Xem dashboard KPI bộ phận | Manager, HR Manager | BR-KPI-004 | Must | |
| UC-KPI-006 | Chấm điểm KPI cuối kỳ | Manager | BR-KPI-003 | Must | |
| UC-KPI-007 | Tính điểm KPI tổng hợp tự động | System | BR-KPI-003 | Must | Dựa trên actual + trọng số |
| UC-KPI-008 | Liên kết điểm KPI với bonus | HR Manager | BR-KPI-005 | Should | Theo formula thưởng |
| UC-KPI-009 | Comment và feedback KPI | Manager, Nhân viên | BR-KPI-006 | Should | |
| UC-KPI-010 | Xuất báo cáo KPI tổng hợp | HR Manager | BR-KPI-004 | Must | |

---

## Actor Definitions

| Actor | Type | Description |
|---|---|---|
| Nhân viên (Employee) | Primary | Người dùng cuối — self-service |
| Line Manager / Quản lý trực tiếp | Primary | Duyệt phép, đánh giá KPI, review chấm công |
| HR Manager | Primary | Quản lý toàn bộ quy trình HR |
| HR Admin | Primary | Cấu hình hệ thống, nhập dữ liệu master |
| Payroll Accountant | Primary | Kiểm tra, chốt lương, xuất file |
| HR Director | Secondary | Xem báo cáo tổng hợp, quyết định chính sách |
| System | Internal | Tự động hóa: sync chấm công, tính lương, gửi notification |
| IT Admin | Secondary | Tích hợp máy chấm công, quản lý user |
