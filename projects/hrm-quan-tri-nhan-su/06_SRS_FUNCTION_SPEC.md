# SRS — SOFTWARE REQUIREMENT SPECIFICATION (FUNCTIONAL SPEC)
## Feature: Quản Trị Nhân Sự (HRM)

---

## SRS-ATT-001: Quản Lý Chấm Công

### Function Specification
- Function ID: SRS-ATT-001
- Function name: Attendance Management
- Module: Chấm Công
- Related URD: URD-ATT-001, URD-ATT-002

### Screens / Interfaces
| Screen ID | Screen Name | Actor | Description |
|---|---|---|---|
| SCR-ATT-001 | Bảng chấm công cá nhân | Nhân viên | Xem lịch sử check-in/out theo tháng |
| SCR-ATT-002 | Báo cáo chấm công bộ phận | HR Manager, Line Manager | Lọc theo bộ phận, tháng, nhân viên |
| SCR-ATT-003 | Chỉnh sửa chấm công | HR Admin | Form chỉnh sửa + upload bằng chứng |
| SCR-ATT-004 | Duyệt chỉnh sửa chấm công | Line Manager | Danh sách yêu cầu pending + Approve/Reject |
| SCR-ATT-005 | Cấu hình ca làm việc | HR Admin | CRUD ca (tên ca, giờ vào, giờ ra, ngày áp dụng) |
| SCR-ATT-006 | Cấu hình lịch làm việc | HR Admin | Assign ca cho nhân viên/bộ phận theo tuần |

### Functional Requirements
| FR ID | Description | Priority | Notes |
|---|---|---|---|
| FR-ATT-001 | System sync dữ liệu từ máy chấm công qua API hoặc CSV import theo lịch (23:59 hàng ngày) | Must | Support ≥2 format phổ biến |
| FR-ATT-002 | System parse và lưu: employee_id, date, check_in_time, check_out_time, device_id | Must | |
| FR-ATT-003 | System tính working_hours = check_out - check_in - break_time theo ca | Must | |
| FR-ATT-004 | System tính late_minutes, early_leave_minutes so với ca được assign | Must | |
| FR-ATT-005 | System tính overtime_hours khi working_hours > standard_hours của ca | Must | |
| FR-ATT-006 | System phân loại trạng thái mỗi ngày: Present/Absent/Half-day/Leave/Holiday | Must | |
| FR-ATT-007 | HR Admin tạo yêu cầu chỉnh sửa chấm công: chọn nhân viên, ngày, loại sửa (check-in/check-out/thêm ngày), giá trị mới, lý do, đính kèm file | Must | |
| FR-ATT-008 | Line Manager nhận notification khi có yêu cầu chỉnh sửa → Approve/Reject với comment | Must | |
| FR-ATT-009 | System ghi audit log mọi thao tác chỉnh sửa: actor, timestamp, old_value, new_value, lý do | Must | Không xóa được |
| FR-ATT-010 | System gửi cảnh báo email+notification khi nhân viên vắng ≥2 ngày liên tiếp không có đơn phép approved | Should | |
| FR-ATT-011 | HR Manager có thể lock bảng chấm công tháng sau khi review | Must | Sau khi lock không chỉnh sửa được |
| FR-ATT-012 | System xuất báo cáo chấm công: Excel, PDF theo bộ phận/tháng | Must | |

### Non-Functional Requirements
| NFR ID | Description | Value |
|---|---|---|
| NFR-ATT-001 | Thời gian sync dữ liệu chấm công ≤5 phút cho 500 nhân viên | ≤5 min |
| NFR-ATT-002 | Trang xem chấm công load ≤2s | ≤2s |

---

## SRS-LV-001: Quản Lý Nghỉ Phép

### Function Specification
- Function ID: SRS-LV-001
- Function name: Leave Management
- Module: Đơn Từ Nghỉ Phép
- Related URD: URD-LV-001, URD-LV-002

### Screens / Interfaces
| Screen ID | Screen Name | Actor | Description |
|---|---|---|---|
| SCR-LV-001 | Tạo đơn nghỉ phép | Nhân viên | Form nộp đơn |
| SCR-LV-002 | Danh sách đơn của tôi | Nhân viên | Xem trạng thái, filter theo loại/tháng |
| SCR-LV-003 | Số ngày phép còn lại | Nhân viên | Widget hiển thị từng loại phép |
| SCR-LV-004 | Inbox duyệt phép (Manager) | Line Manager, HR Manager | Danh sách pending, filter, approve/reject |
| SCR-LV-005 | Lịch nghỉ phép team | Line Manager | Calendar view nhân viên trong team nghỉ ngày nào |
| SCR-LV-006 | Báo cáo nghỉ phép | HR Manager | Tổng hợp theo bộ phận, loại, thời gian |
| SCR-LV-007 | Cấu hình chính sách phép | HR Admin | Số ngày theo loại hợp đồng, rule chuyển phép |

### Functional Requirements
| FR ID | Description | Priority | Notes |
|---|---|---|---|
| FR-LV-001 | Nhân viên tạo đơn: chọn loại phép (Annual/Sick/Unpaid/Maternity/Paternity/Emergency), từ ngày, đến ngày (bao gồm nửa ngày), lý do | Must | |
| FR-LV-002 | System validate: đủ phép, không trùng lặp, ngày hợp lệ trước khi cho submit | Must | |
| FR-LV-003 | System tính số ngày nghỉ = working days trong khoảng (bỏ cuối tuần, ngày lễ) | Must | |
| FR-LV-004 | System tạo đơn trạng thái Pending_L1 → gửi email + notification cho Line Manager | Must | |
| FR-LV-005 | Line Manager: xem chi tiết đơn, xem lịch team cùng thời gian → Approve/Reject | Must | Reject phải có lý do |
| FR-LV-006 | Khi Approve L1: đơn → Pending_L2, gửi email + notification cho HR Manager | Must | |
| FR-LV-007 | HR Manager: Approve/Reject (final). Khi Approve: trừ số ngày phép, cập nhật chấm công (mark ngày nghỉ), notify nhân viên | Must | |
| FR-LV-008 | Nhân viên hủy đơn đã Approved (trước ngày nghỉ): yêu cầu chuyển Line Manager approve | Should | |
| FR-LV-009 | System chạy job mỗi đêm: reset phép năm vào 1/1, tính phép tồn (tối đa 5 ngày) | Must | |
| FR-LV-010 | System gửi reminder cho approver sau 48h (L1) và 24h (L2) nếu chưa xử lý | Must | |
| FR-LV-011 | HR Admin cấu hình: số ngày phép theo loại hợp đồng, loại phép có lương/không lương | Must | |
| FR-LV-012 | Xuất báo cáo nghỉ phép: Excel, filter theo bộ phận/loại phép/thời gian | Must | |

---

## SRS-PAY-001: Tính Lương

### Function Specification
- Function ID: SRS-PAY-001
- Function name: Payroll Processing
- Module: Tính Lương
- Related URD: URD-PAY-001, URD-PAY-002

### Screens / Interfaces
| Screen ID | Screen Name | Actor | Description |
|---|---|---|---|
| SCR-PAY-001 | Trigger tính lương tháng | HR Manager | Chọn tháng, trigger, xem trạng thái |
| SCR-PAY-002 | Bảng lương tổng hợp | HR Manager, Payroll Accountant | Danh sách nhân viên + tổng số tiền |
| SCR-PAY-003 | Chi tiết lương từng nhân viên | HR Manager, Payroll Accountant | Breakdown từng khoản |
| SCR-PAY-004 | Điều chỉnh lương | HR Manager | Thêm/xóa khoản thưởng/khấu trừ bất thường |
| SCR-PAY-005 | Phiếu lương cá nhân | Nhân viên | Xem và download PDF payslip |
| SCR-PAY-006 | Xuất file ngân hàng | HR Manager | Chọn ngân hàng, export file |
| SCR-PAY-007 | Báo cáo lương | HR Manager | Tổng hợp theo bộ phận/tháng/năm |
| SCR-PAY-008 | Cấu hình phụ cấp | HR Admin | Gán phụ cấp theo nhân viên/loại |

### Functional Requirements
| FR ID | Description | Priority | Notes |
|---|---|---|---|
| FR-PAY-001 | System tính lương theo công thức: Gross = (Lương cơ bản / Tổng ngày công) × Ngày thực tế + OT + Phụ cấp - Vắng không phép | Must | |
| FR-PAY-002 | System tính OT: giờ thường × 150%, cuối tuần × 200%, ngày lễ × 300% | Must | Theo Luật LĐ 2019 |
| FR-PAY-003 | System tính BH NV: BHXH 8%, BHYT 1.5%, BHTN 1% trên mức lương đóng BH (≤ 29.8tr VND, tối thiểu = lương vùng) | Must | |
| FR-PAY-004 | System tính TNCN theo biểu lũy tiến 7 bậc sau khi trừ giảm trừ gia cảnh | Must | |
| FR-PAY-005 | System tính Net = Gross - BH_NV - TNCN | Must | |
| FR-PAY-006 | Hiển thị breakdown chi tiết: từng khoản thu nhập, từng khoản khấu trừ | Must | |
| FR-PAY-007 | HR Manager thêm điều chỉnh (bonus/deduction) với lý do và approval từ Payroll Accountant | Must | |
| FR-PAY-008 | Payroll Accountant lock bảng lương → trạng thái Locked, không chỉnh sửa được | Must | |
| FR-PAY-009 | System phát hành payslip PDF đến email và portal cá nhân sau khi lock | Must | |
| FR-PAY-010 | Xuất file lương theo format VCB/VietinBank/BIDV: mã tài khoản, tên, số tiền | Must | |
| FR-PAY-011 | HR Admin quản lý thông tin hợp đồng nhân viên: mức lương cơ bản, mức lương đóng BH, số người phụ thuộc | Must | |
| FR-PAY-012 | Xuất báo cáo tổng hợp lương và PIT report theo mẫu thuế VN | Must | |

### Payroll Calculation Logic (Chi tiết)
```
Ngày công chuẩn = Tổng ngày làm việc trong tháng (bỏ Chủ nhật + ngày lễ)
Ngày công thực = Ngày Present + Ngày phép có lương (Annual, Sick có BH)
Lương cơ bản theo ngày = Lương_co_ban / Ngày_cong_chuẩn
Gross_salary = Lương_ngày × Ngày_công_thực + OT_amount + Phụ_cấp - Khấu_trừ
Lương đóng BH = min(Gross_salary, 29,800,000) và max(Lương_tối_thiểu_vùng)
BH_NV = Lương_đóng_BH × (8% + 1.5% + 1%)
Gross_chịu_thuế = Gross_salary - BH_NV - Giảm_trừ_bản_thân - Giảm_trừ_phụ_thuộc
TNCN = Biểu_lũy_tiến(Gross_chịu_thuế)
Net = Gross_salary - BH_NV - TNCN
```

### Biểu Thuế TNCN Lũy Tiến
| Bậc | Thu nhập chịu thuế (triệu/tháng) | Thuế suất |
|---|---|---|
| 1 | ≤ 5 | 5% |
| 2 | 5 - 10 | 10% |
| 3 | 10 - 18 | 15% |
| 4 | 18 - 32 | 20% |
| 5 | 32 - 52 | 25% |
| 6 | 52 - 80 | 30% |
| 7 | > 80 | 35% |

---

## SRS-COM-001: Khung Năng Lực

### Function Specification
- Function ID: SRS-COM-001
- Function name: Competency Framework Management
- Module: Khung Năng Lực
- Related URD: URD-COM-001

### Screens / Interfaces
| Screen ID | Screen Name | Actor | Description |
|---|---|---|---|
| SCR-COM-001 | Competency Dictionary | HR Admin | CRUD năng lực, mô tả, behavioral indicators |
| SCR-COM-002 | Job Position Requirements | HR Admin | Gán yêu cầu năng lực theo vị trí |
| SCR-COM-003 | Form đánh giá năng lực | Manager, Nhân viên | Chọn mức 1-5 cho từng năng lực |
| SCR-COM-004 | Kết quả & Gap Analysis | HR Manager, Manager, NV | Radar chart + bảng so sánh |
| SCR-COM-005 | Lịch sử đánh giá | HR Manager | Theo nhân viên, theo kỳ |

### Functional Requirements
| FR ID | Description | Priority | Notes |
|---|---|---|---|
| FR-COM-001 | HR Admin CRUD Competency: tên, mô tả, domain (Core/Leadership/Technical), behavioral indicators theo mức 1-5 | Must | |
| FR-COM-002 | HR Admin gán required_level (1-5) cho từng competency theo Job Position | Must | |
| FR-COM-003 | HR Admin tạo kỳ đánh giá: tên, start_date, end_date, scope (all/bộ phận/nhân viên cụ thể) | Must | |
| FR-COM-004 | Nhân viên self-assessment: chọn mức 1-5 + comment cho từng competency | Should | |
| FR-COM-005 | Manager assessment: chọn mức 1-5 + comment cho từng nhân viên trực tiếp | Must | |
| FR-COM-006 | System tính actual_score = trọng số × Manager_score + (1-trọng_số) × Self_score | Must | Mặc định Manager 70%, Self 30% |
| FR-COM-007 | System tạo Gap Analysis: gap = required_level - actual_score cho từng competency | Must | |
| FR-COM-008 | Hiển thị Radar Chart: actual vs required theo từng năng lực | Must | |
| FR-COM-009 | System gửi reminder 7 ngày và 1 ngày trước deadline kỳ đánh giá | Should | |
| FR-COM-010 | System lưu lịch sử đánh giá theo kỳ, không xóa được | Must | |

---

## SRS-KPI-001: Quản Lý KPI

### Function Specification
- Function ID: SRS-KPI-001
- Function name: KPI Management
- Module: KPI
- Related URD: URD-KPI-001

### Screens / Interfaces
| Screen ID | Screen Name | Actor | Description |
|---|---|---|---|
| SCR-KPI-001 | Thiết lập KPI | Manager | Tạo KPI cho nhân viên, nhập target, trọng số |
| SCR-KPI-002 | Dashboard KPI cá nhân | Nhân viên | Progress bar, % completion, timeline |
| SCR-KPI-003 | Dashboard KPI bộ phận | Manager, HR Manager | Tổng hợp tất cả nhân viên |
| SCR-KPI-004 | Cập nhật actual value | Nhân viên | Nhập giá trị thực tế từng tháng |
| SCR-KPI-005 | Chấm điểm cuối kỳ | Manager | Nhập điểm final, nhận xét |
| SCR-KPI-006 | Báo cáo KPI tổng hợp | HR Manager | Xuất báo cáo, liên kết bonus |

### Functional Requirements
| FR ID | Description | Priority | Notes |
|---|---|---|---|
| FR-KPI-001 | Manager tạo KPI cho nhân viên: tên, mô tả, đơn vị đo (số, %, tiền), baseline, target, trọng số (%) | Must | |
| FR-KPI-002 | System validate tổng trọng số = 100% trước khi submit | Must | |
| FR-KPI-003 | Nhân viên nhận notification, xem KPI → Acknowledge (bắt buộc) | Must | |
| FR-KPI-004 | Nhân viên cập nhật actual_value hàng tháng cho từng KPI | Must | |
| FR-KPI-005 | System tính % completion = (actual / target) × 100 cho từng KPI | Must | |
| FR-KPI-006 | System tính Weighted_Score = Σ (completion_i × weight_i / 100) | Must | |
| FR-KPI-007 | Manager xem tiến độ real-time dashboard, add comment | Must | |
| FR-KPI-008 | Manager chấm điểm final cuối kỳ: nhập điểm đánh giá tổng (có thể override computed score) với lý do | Must | |
| FR-KPI-009 | HR Manager lock điểm KPI kỳ → không chỉnh sửa được | Must | |
| FR-KPI-010 | System tính bonus = f(KPI_score, bonus_policy) theo formula HR cấu hình | Should | |
| FR-KPI-011 | Xuất báo cáo KPI: Excel/PDF theo bộ phận/kỳ | Must | |
| FR-KPI-012 | Manager và Nhân viên có thể comment theo luồng (thread) cho từng KPI | Should | |
