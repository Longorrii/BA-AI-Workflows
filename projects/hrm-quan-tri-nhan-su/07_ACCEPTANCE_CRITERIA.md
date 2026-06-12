# ACCEPTANCE CRITERIA
## Feature: Quản Trị Nhân Sự (HRM)

---

## Module 1: Chấm Công — Acceptance Criteria

### AC-ATT-001: Đồng bộ chấm công từ máy

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-ATT-001-01 | Máy chấm công có dữ liệu ngày hôm nay | Hệ thống chạy job sync lúc 23:59 | Tất cả bản ghi check-in/out trong ngày được import vào HRM với đúng employee_id, timestamp | Automated | Must |
| AC-ATT-001-02 | Nhân viên A có check-in 08:05 (ca 8:00-17:00) | Hệ thống xử lý bản ghi | Trạng thái ngày = Present, late_minutes = 5 | Automated | Must |
| AC-ATT-001-03 | Nhân viên A có check-out 18:30 (ca kết thúc 17:00) | Hệ thống xử lý bản ghi | overtime_hours = 1.5h | Automated | Must |
| AC-ATT-001-04 | Nhân viên A không có bản ghi cả ngày, không có đơn phép | Hệ thống xử lý | Trạng thái = Absent, gửi cảnh báo HR Manager nếu vắng ≥2 ngày liên tiếp | Automated | Must |
| AC-ATT-001-05 | Máy chấm công offline | Job sync chạy | Log lỗi, gửi alert IT Admin, không crash hệ thống | Manual | Must |

### AC-ATT-002: Chỉnh sửa chấm công

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-ATT-002-01 | HR Admin tạo yêu cầu sửa check-in của NV-001 từ 09:00 thành 08:30, kèm lý do "Máy lỗi" | Line Manager approve | Bản ghi chấm công cập nhật, audit log ghi đủ: ai sửa, lúc nào, giá trị cũ/mới | Manual | Must |
| AC-ATT-002-02 | Bảng chấm công tháng 4 đã được lock | HR Admin cố sửa chấm công tháng 4 | Hệ thống từ chối, hiển thị thông báo "Bảng chấm công đã lock" | Automated | Must |

---

## Module 2: Nghỉ Phép — Acceptance Criteria

### AC-LV-001: Nộp đơn nghỉ phép

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-LV-001-01 | Nhân viên còn 5 ngày phép năm | Nhân viên nộp đơn Annual Leave 3 ngày | Đơn được tạo trạng thái Pending_L1, Line Manager nhận email + notification trong ≤5 phút | Automated | Must |
| AC-LV-001-02 | Nhân viên còn 1 ngày phép năm | Nhân viên nộp đơn Annual Leave 3 ngày | Hệ thống từ chối, hiển thị "Bạn chỉ còn 1 ngày phép. Vui lòng chọn số ngày phù hợp hoặc chuyển sang Unpaid Leave" | Automated | Must |
| AC-LV-001-03 | Ngày bắt đầu = ngày kết thúc = ngày hôm qua | Nhân viên nộp đơn Annual Leave | Hệ thống từ chối với thông báo "Không thể nộp đơn cho ngày trong quá khứ" | Automated | Must |
| AC-LV-001-04 | Nhân viên nộp Sick Leave ngày hôm qua | Submit | Cho phép (Sick Leave hồi tố 1 ngày) | Automated | Must |

### AC-LV-002: Quy trình duyệt phép

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-LV-002-01 | Đơn phép của NV-001 đang Pending_L1 | Line Manager nhấn Approve | Đơn chuyển Pending_L2, HR Manager nhận notification, Line Manager thấy đơn trạng thái Approved_L1 | Manual | Must |
| AC-LV-002-02 | Đơn phép đang Pending_L1 | Line Manager nhấn Reject, bỏ trống lý do | Hệ thống báo lỗi "Vui lòng nhập lý do từ chối" | Automated | Must |
| AC-LV-002-03 | HR Manager Approve đơn Pending_L2 (5 ngày Annual Leave) | HR Manager approve | Số ngày phép năm của NV giảm 5 ngày, ngày nghỉ được cập nhật vào lịch chấm công, NV nhận notification approved | Manual | Must |
| AC-LV-002-04 | Đơn pending 50h, Line Manager chưa xử lý | Hệ thống check định kỳ | Hệ thống gửi reminder email cho Line Manager, escalate HR Manager | Automated | Must |

---

## Module 3: Tính Lương — Acceptance Criteria

### AC-PAY-001: Tính lương tháng

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-PAY-001-01 | NV A: lương cơ bản 15tr, đi làm đủ 22 ngày (tháng 5/2026), OT 10h thường | Trigger tính lương tháng 5 | Gross = 15,000,000 + (15,000,000/22/8 × 1.5 × 10) = 15,000,000 + 1,278,409 ≈ 16,278,409 | Automated | Must |
| AC-PAY-001-02 | NV A: thu nhập chịu thuế = 10,000,000 VND (đã trừ BH, giảm trừ) | Tính TNCN | TNCN = 5,000,000 × 5% + 5,000,000 × 10% = 250,000 + 500,000 = 750,000 | Automated | Must |
| AC-PAY-001-03 | Bảng chấm công tháng 5 chưa lock | HR trigger tính lương tháng 5 | Hệ thống từ chối: "Vui lòng lock bảng chấm công trước khi tính lương" | Automated | Must |
| AC-PAY-001-04 | Bảng lương đã lock | Payroll Accountant cố chỉnh sửa | Hệ thống từ chối, hiển thị "Bảng lương đã được lock" | Automated | Must |

### AC-PAY-002: Phiếu lương

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-PAY-002-01 | Bảng lương tháng 5 đã lock | HR click "Phát hành payslip" | Tất cả nhân viên nhận email có đính kèm PDF payslip trong ≤30 phút | Manual | Must |
| AC-PAY-002-02 | Nhân viên A đăng nhập portal | Xem "Phiếu lương" | Chỉ thấy payslip của chính mình, không thấy thông tin lương của nhân viên khác | Manual | Must |

---

## Module 4: Khung Năng Lực — Acceptance Criteria

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-COM-001-01 | Vị trí "Senior Developer" yêu cầu "Technical Skill" mức 4 | NV A được đánh giá: Manager 3, Self 3 | Actual = 0.7×3 + 0.3×3 = 3. Gap = 4 - 3 = 1. Kết quả hiển thị Gap 1 bậc | Automated | Must |
| AC-COM-001-02 | Kỳ đánh giá kết thúc sau 7 ngày | Hệ thống check | Gửi reminder email đến tất cả assessor chưa hoàn thành | Automated | Should |
| AC-COM-001-03 | Nhân viên chưa được assign Job Position | HR chạy Gap Analysis | Hệ thống cảnh báo "Nhân viên chưa có Job Position, không thể tính Gap" | Automated | Must |
| AC-COM-001-04 | Kỳ đánh giá đã đóng | HR cố sửa kết quả | Hệ thống từ chối | Automated | Must |

---

## Module 5: KPI — Acceptance Criteria

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-KPI-001-01 | Manager nhập 3 KPI với trọng số: 40%, 40%, 30% | Manager submit | Hệ thống báo lỗi "Tổng trọng số = 110%, phải bằng 100%" | Automated | Must |
| AC-KPI-001-02 | KPI được thiết lập, NV A chưa acknowledge sau 5 ngày | Hệ thống check | Gửi reminder cho NV A, notify Manager | Automated | Must |
| AC-KPI-001-03 | KPI: Doanh thu target=100tr, actual=85tr, weight=60%; KPI2: Satisfaction target=4.5, actual=4.8, weight=40% | Cuối quý tính điểm | Score = (85/100 × 60) + (4.8/4.5 × 40) = 51 + 42.67 = 93.67% | Automated | Must |
| AC-KPI-001-04 | HR Manager đã lock điểm KPI quý 1 | Manager cố sửa điểm KPI | Hệ thống từ chối | Automated | Must |
| AC-KPI-001-05 | Điểm KPI = 93.67% | Áp dụng bonus policy: KPI≥90% = thưởng 100% | System tính bonus = 100% × target_bonus của NV | Automated | Should |

---

## Cross-Module Acceptance Criteria

| AC ID | Given | When | Then | Test Type | Priority |
|---|---|---|---|---|---|
| AC-CROSS-001 | NV A được duyệt Annual Leave 5 ngày trong tháng 5 | HR tính lương tháng 5 | 5 ngày phép có lương được tính vào ngày công thực, không bị khấu trừ vắng mặt | Automated | Must |
| AC-CROSS-002 | NV A vắng không phép 2 ngày trong tháng 5 | HR tính lương tháng 5 | 2 ngày vắng bị khấu trừ = 2 × (Lương_cơ_bản / Tổng_ngày_công) | Automated | Must |
| AC-CROSS-003 | 5 nhân viên bộ phận đều xin nghỉ cùng ngày 15/6 | Line Manager xem lịch team khi duyệt đơn người thứ 5 | Hệ thống hiển thị cảnh báo "4 nhân viên khác đã nghỉ ngày này" | Manual | Should |
