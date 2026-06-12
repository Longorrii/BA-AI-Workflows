# URD — USER REQUIREMENT DOCUMENT
## Feature: Quản Trị Nhân Sự (HRM)

---

## URD-ATT-001: Đồng Bộ Dữ Liệu Chấm Công

### Function Overview
- Function ID: URD-ATT-001
- Function name: Đồng bộ dữ liệu từ máy chấm công
- Business goal: Tự động lấy dữ liệu chấm công từ thiết bị vật lý vào HRM system để làm cơ sở tính lương
- Users: System (auto), IT Admin (manual trigger)
- Related BR/UC: BR-ATT-001, BR-ATT-003 / UC-ATT-001

### User Need
- As a: HR Manager
- I want: Dữ liệu chấm công từ máy vân tay/thẻ từ được tự động đồng bộ lên hệ thống hàng ngày
- So that: Không cần nhập liệu thủ công, đảm bảo chính xác và kịp thời

### Business Description
Hệ thống kết nối với máy chấm công qua API hoặc file CSV export định kỳ. Mỗi bản ghi bao gồm: Employee ID, timestamp check-in, timestamp check-out, device ID. Hệ thống mapping với ca làm việc được assign và tính toán giờ công.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-HR-001 | Ngày công tính theo lịch làm việc, bỏ qua ngày nghỉ lễ | Labor Law | UC-ATT-001 |
| RULE-HR-002 | OT chỉ tính khi vượt 8 giờ/ngày hoặc theo ca | Labor Law | UC-ATT-001 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-ATT-001 | Máy chấm công offline/lỗi | Log lỗi, alert IT Admin, cho phép import thủ công | UC-ATT-001 |
| EXC-ATT-002 | Nhân viên quên chấm ra/vào | Tạo bản ghi "Incomplete" — cần chỉnh sửa thủ công | UC-ATT-001 |
| EXC-ATT-003 | Employee ID không khớp trong hệ thống | Log lỗi, bỏ qua bản ghi, báo cáo cho HR Admin | UC-ATT-001 |

### Acceptance Notes
- Sync tự động chạy lúc 23:59 mỗi ngày
- IT Admin có thể trigger sync thủ công bất cứ lúc nào
- Lịch sử sync phải được log (timestamp, số bản ghi, lỗi nếu có)

---

## URD-ATT-002: Chỉnh Sửa Chấm Công Thủ Công

### Function Overview
- Function ID: URD-ATT-002
- Function name: Chỉnh sửa chấm công có approval
- Business goal: Xử lý sai sót chấm công do máy lỗi hoặc nhân viên quên chấm
- Users: HR Admin (tạo yêu cầu), Line Manager (duyệt)
- Related BR/UC: BR-ATT-004 / UC-ATT-004, UC-ATT-005

### User Need
- As a: HR Admin
- I want: Chỉnh sửa được bản ghi chấm công sai với workflow approval
- So that: Dữ liệu chấm công chính xác làm cơ sở tính lương công bằng

### Business Description
HR Admin chọn bản ghi chấm công cần sửa, nhập giá trị mới kèm lý do và đính kèm bằng chứng (hình ảnh, email...). Line Manager nhận notification, xem xét và duyệt/từ chối. Mọi thao tác ghi vào audit log.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-HR-007 | Dữ liệu chấm công chỉ HR/Manager trực tiếp được chỉnh sửa | Privacy policy | UC-ATT-004 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-ATT-004 | Bảng chấm công tháng đã lock | Không cho phép chỉnh sửa | UC-ATT-004 |
| EXC-ATT-005 | Line Manager không duyệt trong 48h | Escalate lên HR Manager | UC-ATT-005 |

### Acceptance Notes
- Audit log không thể xóa hoặc chỉnh sửa
- Nhân viên được notify sau khi có thay đổi chấm công của mình

---

## URD-LV-001: Nộp Đơn Xin Nghỉ Phép

### Function Overview
- Function ID: URD-LV-001
- Function name: Nộp đơn xin nghỉ phép online
- Business goal: Số hóa quy trình xin nghỉ phép, thay thế email/giấy tờ
- Users: Nhân viên
- Related BR/UC: BR-LV-001, BR-LV-003 / UC-LV-001

### User Need
- As a: Nhân viên
- I want: Nộp đơn nghỉ phép online với đầy đủ loại phép
- So that: Không cần gửi email hoặc điền giấy tờ thủ công, theo dõi trạng thái realtime

### Business Description
Nhân viên vào màn hình "Nghỉ phép" → Nhấn "Tạo đơn mới" → Chọn loại phép (Annual/Sick/Unpaid/Maternity/Paternity/Emergency) → Chọn ngày → Nhập lý do → Submit. Hệ thống tự kiểm tra số ngày phép còn lại trước khi cho phép submit.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-HR-004 | Sick Leave tối đa 30 ngày/năm | Labor Law | UC-LV-001 |
| RULE-HR-005 | Maternity 6 tháng (nữ), Paternity 5-14 ngày (nam) | Labor Law | UC-LV-001 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-LV-001 | Không đủ số ngày phép | Thông báo số ngày phép còn lại, gợi ý chuyển sang Unpaid Leave | UC-LV-001 |
| EXC-LV-002 | Ngày nghỉ đã qua | Không cho phép đặt đơn trong quá khứ (trừ Sick Leave) | UC-LV-001 |
| EXC-LV-003 | Ngày bắt đầu > ngày kết thúc | Báo lỗi validation inline | UC-LV-001 |
| EXC-LV-004 | Có đơn phép trùng lặp ngày đang pending/approved | Cảnh báo conflict, vẫn cho phép submit | UC-LV-001 |

### Acceptance Notes
- Phải hiển thị số ngày phép còn lại theo từng loại trước khi submit
- Sick Leave: cho phép nộp đơn sau ngày bắt đầu (hồi tố 1 ngày)

---

## URD-LV-002: Workflow Duyệt Đơn Nghỉ Phép

### Function Overview
- Function ID: URD-LV-002
- Function name: Duyệt đơn nghỉ phép đa cấp
- Business goal: Kiểm soát việc nghỉ phép, đảm bảo nhân lực bộ phận
- Users: Line Manager (cấp 1), HR Manager (cấp 2)
- Related BR/UC: BR-LV-002, BR-LV-004 / UC-LV-003, UC-LV-004, UC-LV-005

### User Need
- As a: Line Manager
- I want: Nhận notification và duyệt/từ chối đơn phép của nhân viên trong team với thông tin đầy đủ (lịch team, số ngày phép còn)
- So that: Đảm bảo nhân lực bộ phận không bị thiếu hụt

### Business Description
Khi đơn được submit, Line Manager nhận email + in-app notification. Manager xem lịch team (calendar view) để kiểm tra xung đột nhân lực. Manager duyệt hoặc từ chối (bắt buộc nhập lý do khi từ chối). Nếu duyệt cấp 1, đơn chuyển đến HR Manager. HR Manager duyệt/từ chối, kết quả được gửi thông báo đến nhân viên.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-HR-007 | Chỉ quản lý trực tiếp và HR mới thấy thông tin chi tiết đơn phép | Privacy policy | UC-LV-003 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-LV-005 | Line Manager không duyệt trong 48h | Nhắc nhở tự động, sau 72h escalate HR Manager | UC-LV-003 |
| EXC-LV-006 | HR Manager không duyệt trong 24h | Nhắc nhở tự động | UC-LV-004 |

### Acceptance Notes
- Từ chối phải có lý do (mandatory field)
- Lịch sử duyệt (ai duyệt, lúc nào) phải hiển thị trên đơn

---

## URD-PAY-001: Tính Lương Tháng

### Function Overview
- Function ID: URD-PAY-001
- Function name: Tính lương tháng tự động
- Business goal: Tự động hóa toàn bộ quy trình tính lương, giảm sai sót và công sức thủ công
- Users: HR Manager, Payroll Accountant
- Related BR/UC: BR-PAY-001 đến BR-PAY-004 / UC-PAY-001, UC-PAY-002

### User Need
- As a: HR Manager
- I want: Hệ thống tự động tính lương theo dữ liệu chấm công và policy
- So that: Bảng lương chính xác, nhanh chóng, tuân thủ pháp luật

### Business Description
HR Manager trigger "Tính lương tháng X". Hệ thống lấy dữ liệu: chấm công đã lock, thông tin hợp đồng, phụ cấp, giảm trừ gia cảnh. Tính theo công thức: Gross → Bảo hiểm NV → Thu nhập chịu thuế → Thuế TNCN → Net. Kết quả hiển thị chi tiết từng dòng để HR review trước khi lock.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-HR-003 | OT max 200h/năm | Labor Law | UC-PAY-001 |
| RULE-HR-006 | Bảng lương chỉ HR Manager/Payroll Accountant lock | Internal policy | UC-PAY-005 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-PAY-001 | Bảng chấm công chưa lock | Không cho phép tính lương, yêu cầu lock chấm công trước | UC-PAY-001 |
| EXC-PAY-002 | Nhân viên thiếu thông tin hợp đồng | Cảnh báo, liệt kê nhân viên cần cập nhật | UC-PAY-001 |
| EXC-PAY-003 | Công thức tính lỗi (overflow, exception) | Log lỗi chi tiết, dừng tính nhân viên đó, cảnh báo HR | UC-PAY-001 |

### Acceptance Notes
- Bảng tính lương hiển thị breakdown đầy đủ từng dòng
- So sánh với tháng trước (delta) để dễ phát hiện bất thường
- Chỉ lock được sau khi HR Manager review và xác nhận

---

## URD-PAY-002: Phiếu Lương Điện Tử (Payslip)

### Function Overview
- Function ID: URD-PAY-002
- Function name: Phát hành và xem phiếu lương
- Business goal: Cung cấp phiếu lương minh bạch, kịp thời cho nhân viên
- Users: Nhân viên (xem), HR Manager (phát hành)
- Related BR/UC: BR-PAY-006 / UC-PAY-006, UC-PAY-007

### User Need
- As a: Nhân viên
- I want: Xem phiếu lương chi tiết tháng này và các tháng trước
- So that: Biết cách tính lương của mình, phát hiện sai sót nếu có

### Business Description
Sau khi lock bảng lương, hệ thống tự động phát hành payslip điện tử đến từng nhân viên qua email và portal cá nhân. Payslip hiển thị: thu nhập, phụ cấp, khấu trừ, bảo hiểm, thuế, net nhận. Nhân viên có thể download PDF.

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-PAY-004 | Email nhân viên không tồn tại | Vẫn tạo payslip trên portal, HR nhận thông báo email lỗi | UC-PAY-006 |

### Acceptance Notes
- Mỗi nhân viên chỉ xem payslip của chính mình
- PDF payslip có chữ ký điện tử hoặc logo công ty

---

## URD-COM-001: Đánh Giá Năng Lực

### Function Overview
- Function ID: URD-COM-001
- Function name: Thực hiện đánh giá năng lực định kỳ
- Business goal: Xác định mức năng lực thực tế của nhân viên, phát hiện gap so với yêu cầu vị trí
- Users: Manager (assessor), Nhân viên (self-assessment), HR Admin (cấu hình)
- Related BR/UC: BR-COM-001 đến BR-COM-004 / UC-COM-001 đến UC-COM-005

### User Need
- As a: HR Manager
- I want: Tổ chức kỳ đánh giá năng lực và nhận kết quả Gap Analysis tự động
- So that: Lập kế hoạch đào tạo và phát triển nhân sự chính xác

### Business Description
HR Admin tạo kỳ đánh giá (chọn nhóm nhân viên, thời hạn). System gửi nhắc nhở. Nhân viên tự đánh giá. Manager đánh giá. Hệ thống tổng hợp và tạo Gap Analysis (so sánh điểm thực tế với yêu cầu vị trí).

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-HR-010 | Đánh giá năng lực tối thiểu 1 lần/năm | HR policy | UC-COM-003 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-COM-001 | Manager không hoàn thành đánh giá trong thời hạn | Cảnh báo HR Manager, escalate lên HR Director | UC-COM-003 |
| EXC-COM-002 | Job Position chưa có yêu cầu năng lực | Gap Analysis không tính được, cảnh báo HR Admin | UC-COM-005 |

### Acceptance Notes
- Gap Analysis hiển thị dạng radar chart hoặc bảng so sánh rõ ràng
- Kết quả đánh giá phải được nhân viên xem sau khi Manager hoàn thành

---

## URD-KPI-001: Thiết Lập & Theo Dõi KPI

### Function Overview
- Function ID: URD-KPI-001
- Function name: Thiết lập mục tiêu KPI và tracking theo quý
- Business goal: Quản lý hiệu suất làm việc dựa trên KPI có trọng số, liên kết với thưởng
- Users: Manager (thiết lập), Nhân viên (tracking, acknowledge), HR Manager (tổng hợp)
- Related BR/UC: BR-KPI-001 đến BR-KPI-005 / UC-KPI-001 đến UC-KPI-010

### User Need
- As a: Manager
- I want: Thiết lập KPI rõ ràng cho từng nhân viên với target và trọng số
- So that: Đo lường hiệu suất khách quan và gắn kết với thưởng cuối quý

### Business Description
Đầu quý, Manager tạo KPI cho từng nhân viên. Nhân viên acknowledge. Hàng tháng, nhân viên cập nhật actual value. Cuối quý, Manager chấm điểm final. System tính tổng điểm. HR liên kết với bonus.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-HR-008 | Nhân viên phải acknowledge KPI | Performance policy | UC-KPI-002 |
| RULE-HR-009 | Tổng trọng số KPI = 100% | Performance policy | UC-KPI-001 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-KPI-001 | Tổng trọng số ≠ 100% | Báo lỗi validation, không cho phép submit | UC-KPI-001 |
| EXC-KPI-002 | Nhân viên không acknowledge trong 5 ngày | Nhắc nhở tự động, escalate Manager | UC-KPI-002 |
| EXC-KPI-003 | KPI target = 0 (chia cho 0) | Báo lỗi, yêu cầu Manager nhập target hợp lệ | UC-KPI-001 |

### Acceptance Notes
- Dashboard KPI dạng biểu đồ tiến độ (progress bar, % completion)
- Comment giữa Manager và Nhân viên được lưu lịch sử
- Điểm KPI cuối quý không thể sửa sau khi HR đã lock
