# TRACEABILITY MATRIX
## Feature: Quản Trị Nhân Sự (HRM)

---

## Traceability: Business Requirement → Use Case → SRS → Acceptance Criteria

### Module 1: Chấm Công

| BR ID | Business Requirement | UC ID | Use Case | FR ID | Functional Requirement | AC ID | Acceptance Criteria | Status |
|---|---|---|---|---|---|---|---|---|
| BR-ATT-001 | Ghi nhận giờ vào/ra hàng ngày | UC-ATT-001 | Đồng bộ từ máy chấm công | FR-ATT-001, FR-ATT-002 | Sync API/CSV, lưu employee_id + timestamp | AC-ATT-001-01 | Bản ghi import đúng | Traced |
| BR-ATT-002 | Tính giờ làm, OT, đi trễ/về sớm | UC-ATT-001, UC-ATT-008 | Sync + Báo cáo tháng | FR-ATT-003, FR-ATT-004, FR-ATT-005 | Tính working hours, late, OT | AC-ATT-001-02, AC-ATT-001-03 | Tính đúng giờ trễ, OT | Traced |
| BR-ATT-003 | Tích hợp máy chấm công | UC-ATT-001 | Đồng bộ dữ liệu | FR-ATT-001 | API/CSV import | AC-ATT-001-01 | Import thành công | Traced |
| BR-ATT-004 | Chỉnh sửa chấm công thủ công + approval | UC-ATT-004, UC-ATT-005 | Chỉnh sửa + Duyệt | FR-ATT-007, FR-ATT-008, FR-ATT-009 | Form sửa, approval flow, audit log | AC-ATT-002-01, AC-ATT-002-02 | Sửa đúng, audit log đủ | Traced |
| BR-ATT-005 | Báo cáo chấm công | UC-ATT-003, UC-ATT-008 | Báo cáo bộ phận, tháng | FR-ATT-012 | Xuất Excel/PDF | - | Manual verify | Traced |
| BR-ATT-006 | Nhân viên xem chấm công cá nhân | UC-ATT-002 | Xem bảng chấm công | FR-ATT-002 | SCR-ATT-001 | - | UX test | Traced |
| BR-ATT-007 | Hỗ trợ nhiều ca làm việc | UC-ATT-006 | Cấu hình ca | FR-ATT-006 | SCR-ATT-005 | - | Config test | Traced |
| BR-ATT-008 | Cảnh báo vắng không phép | UC-ATT-007 | Cảnh báo tự động | FR-ATT-010 | Cảnh báo HR khi vắng ≥2 ngày | AC-ATT-001-04 | Alert gửi đúng | Traced |

### Module 2: Nghỉ Phép

| BR ID | Business Requirement | UC ID | Use Case | FR ID | Functional Requirement | AC ID | Acceptance Criteria | Status |
|---|---|---|---|---|---|---|---|---|
| BR-LV-001 | Nộp đơn online các loại phép | UC-LV-001 | Nộp đơn | FR-LV-001 | Form tạo đơn | AC-LV-001-01, AC-LV-001-04 | Đơn tạo đúng | Traced |
| BR-LV-002 | Workflow duyệt đa cấp | UC-LV-003, UC-LV-004, UC-LV-005 | Duyệt L1, L2, Từ chối | FR-LV-005, FR-LV-006, FR-LV-007 | Approval flow | AC-LV-002-01, AC-LV-002-02, AC-LV-002-03 | Flow đúng | Traced |
| BR-LV-003 | Tự động cập nhật số ngày phép | UC-LV-007 | Xem số ngày phép | FR-LV-007, FR-LV-003 | Trừ phép tự động khi approved | AC-LV-002-03 | Số phép trừ đúng | Traced |
| BR-LV-004 | Gửi notification | UC-LV-011 | Hệ thống gửi notify | FR-LV-004, FR-LV-006 | Email + in-app | AC-LV-001-01 | Notify trong 5 phút | Traced |
| BR-LV-005 | Cấu hình số ngày phép | UC-LV-009 | Cấu hình chính sách | FR-LV-011 | SCR-LV-007 | - | Config test | Traced |
| BR-LV-006 | Chuyển phép tồn cuối năm | UC-LV-009 | Cấu hình chính sách | FR-LV-009 | Job reset cuối năm | - | Manual verify | Traced |
| BR-LV-007 | Hủy đơn đã duyệt | UC-LV-006 | Hủy đơn | FR-LV-008 | Approval flow hủy | - | UX test | Traced |
| BR-LV-008 | Xem lịch team | UC-LV-008 | Lịch team | FR-LV-005 (calendar view) | SCR-LV-005 | AC-CROSS-003 | Hiện cảnh báo conflict | Traced |
| BR-LV-009 | Xuất báo cáo nghỉ phép | UC-LV-010 | Báo cáo | FR-LV-012 | Export Excel | - | Manual verify | Traced |

### Module 3: Tính Lương

| BR ID | Business Requirement | UC ID | Use Case | FR ID | Functional Requirement | AC ID | Acceptance Criteria | Status |
|---|---|---|---|---|---|---|---|---|
| BR-PAY-001 | Tính lương tự động | UC-PAY-001, UC-PAY-002 | Trigger + Xem chi tiết | FR-PAY-001 | Công thức Gross | AC-PAY-001-01 | Tính đúng công thức | Traced |
| BR-PAY-002 | Tính BHXH/BHYT/BHTN | UC-PAY-001 | Tính lương | FR-PAY-003 | BH NV = 10.5% | AC-PAY-001-02 (một phần) | BH tính đúng | Traced |
| BR-PAY-003 | Tính thuế TNCN lũy tiến | UC-PAY-001 | Tính lương | FR-PAY-004 | Biểu lũy tiến 7 bậc | AC-PAY-001-02 | TNCN tính đúng | Traced |
| BR-PAY-004 | OT 150%/200%/300% | UC-PAY-001 | Tính lương | FR-PAY-002 | OT calculation | AC-PAY-001-01 | OT tính đúng | Traced |
| BR-PAY-005 | Quản lý phụ cấp | UC-PAY-009 | Cấu hình phụ cấp | FR-PAY-001 (phần phụ cấp) | SCR-PAY-008 | - | Config test | Traced |
| BR-PAY-006 | Phiếu lương điện tử | UC-PAY-006, UC-PAY-007 | Phát hành, xem payslip | FR-PAY-009 | PDF payslip | AC-PAY-002-01, AC-PAY-002-02 | Payslip đúng, phân quyền | Traced |
| BR-PAY-007 | Xuất file ngân hàng | UC-PAY-008 | Export file | FR-PAY-010 | VCB/VietinBank/BIDV format | - | Manual verify | Traced |
| BR-PAY-008 | Lock bảng lương | UC-PAY-005 | Lock | FR-PAY-008 | Lock + không sửa được | AC-PAY-001-04 | Lock ngăn sửa | Traced |
| BR-PAY-009 | Điều chỉnh trước lock | UC-PAY-003, UC-PAY-004 | Điều chỉnh + Duyệt | FR-PAY-007 | Approval điều chỉnh | - | Manual verify | Traced |
| BR-PAY-010 | Báo cáo lương, PIT | UC-PAY-010, UC-PAY-011 | Báo cáo, PIT report | FR-PAY-012 | Export báo cáo | - | Manual verify | Traced |

### Module 4: Khung Năng Lực

| BR ID | Business Requirement | UC ID | Use Case | FR ID | Functional Requirement | AC ID | Acceptance Criteria | Status |
|---|---|---|---|---|---|---|---|---|
| BR-COM-001 | CRUD Competency Dictionary | UC-COM-001 | Tạo/sửa năng lực | FR-COM-001 | CRUD competency | - | Config test | Traced |
| BR-COM-002 | Gán yêu cầu theo Job Position | UC-COM-002 | Gán năng lực | FR-COM-002 | Required level per position | AC-COM-001-03 | Cảnh báo thiếu Job Position | Traced |
| BR-COM-003 | Đánh giá năng lực định kỳ | UC-COM-003, UC-COM-004 | Manager + Self assessment | FR-COM-004, FR-COM-005 | Form đánh giá | AC-COM-001-01 | Tính Gap đúng | Traced |
| BR-COM-004 | Gap Analysis tự động | UC-COM-005 | Xem kết quả | FR-COM-007, FR-COM-008 | Gap = required - actual, radar chart | AC-COM-001-01 | Gap tính đúng | Traced |
| BR-COM-005 | Lịch sử đánh giá | UC-COM-006 | Xem lịch sử | FR-COM-010 | Lưu lịch sử | - | Manual verify | Traced |
| BR-COM-006 | Nhắc nhở kỳ đánh giá | UC-COM-007 | System reminder | FR-COM-009 | Email 7 ngày + 1 ngày trước | AC-COM-001-02 | Reminder đúng hạn | Traced |

### Module 5: KPI

| BR ID | Business Requirement | UC ID | Use Case | FR ID | Functional Requirement | AC ID | Acceptance Criteria | Status |
|---|---|---|---|---|---|---|---|---|
| BR-KPI-001 | Thiết lập KPI với trọng số | UC-KPI-001 | Thiết lập KPI | FR-KPI-001, FR-KPI-002 | Form tạo KPI, validate 100% | AC-KPI-001-01 | Validate tổng trọng số | Traced |
| BR-KPI-002 | Cập nhật actual value | UC-KPI-003 | Cập nhật tiến độ | FR-KPI-004 | Input actual hàng tháng | - | UX test | Traced |
| BR-KPI-003 | Tính điểm KPI tự động | UC-KPI-007 | Tính điểm | FR-KPI-005, FR-KPI-006 | Weighted score formula | AC-KPI-001-03 | Tính điểm đúng | Traced |
| BR-KPI-004 | Dashboard KPI | UC-KPI-004, UC-KPI-005 | Dashboard cá nhân + bộ phận | FR-KPI-007 | Dashboard realtime | - | UX test | Traced |
| BR-KPI-005 | Liên kết KPI với bonus | UC-KPI-008 | Tính bonus | FR-KPI-010 | Bonus formula | AC-KPI-001-05 | Bonus tính đúng | Traced |
| BR-KPI-006 | Comment và thảo luận | UC-KPI-009 | Comment | FR-KPI-012 | Thread comment | - | UX test | Traced |

---

## Gap List (Items cần làm rõ)

| Gap ID | Area | Gap Description | Owner | Priority |
|---|---|---|---|---|
| GAP-001 | Tích hợp máy chấm công | Chưa xác định vendor/model máy chấm công → chưa confirm format API | IT Admin | High |
| GAP-002 | Tính lương | Chưa có bảng lương tối thiểu vùng cập nhật nhất (2026) để cấu hình ngưỡng BH | HR Manager | High |
| GAP-003 | Nghỉ phép | Chưa confirm: phép Sick Leave có cần nộp giấy bác sĩ không? Bao nhiêu ngày được phép không cần giấy? | HR Director | Medium |
| GAP-004 | KPI | Chưa có bonus formula cụ thể từ HR Director | HR Director | Medium |
| GAP-005 | Khung năng lực | Competency Dictionary draft chưa được HR Manager finalize | HR Manager | Medium |
| GAP-006 | Tính lương | Chưa có quy định OT tối đa theo ngành cụ thể (200h hay 300h/năm) | Legal | High |
| GAP-007 | Tích hợp | Chưa xác định hệ thống kế toán cần tích hợp (MISA/Fast/SAP) | IT Admin | Low |
