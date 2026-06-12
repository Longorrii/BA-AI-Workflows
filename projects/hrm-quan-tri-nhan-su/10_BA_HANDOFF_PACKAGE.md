# BA HANDOFF PACKAGE
## Feature: Quản Trị Nhân Sự (HRM) — Chấm công, Nghỉ phép, Tính lương, Khung năng lực, KPI

- Handoff date: 2026-05-29
- Prepared by: BA-AI-Workflows
- Handoff to: Dev Team, QA Team, Product Owner
- Package version: v1.0
- Status: **CONDITIONALLY APPROVED** — xem BA Review Log để biết điều kiện

---

## 1. Package Index

| # | Document | File | Status |
|---|---|---|---|
| 01 | BA Intake | 01_BA_INTAKE.md | ✅ Final |
| 02 | Business Requirements | 02_BUSINESS_REQUIREMENTS.md | ✅ Final |
| 03 | Use Case Baseline | 03_USECASE_BASELINE.md | ✅ Final |
| 04 | Business Flow | 04_BUSINESS_FLOW.md | ✅ Final |
| 05 | URD (User Requirement Document) | 05_URD.md | ✅ Final |
| 06 | SRS / Functional Spec | 06_SRS_FUNCTION_SPEC.md | ✅ Final |
| 07 | Acceptance Criteria | 07_ACCEPTANCE_CRITERIA.md | ✅ Final |
| 08 | Traceability Matrix | 08_TRACEABILITY_MATRIX.md | ✅ Final |
| 09 | BA Review Log | 09_BA_REVIEW_LOG.md | ✅ Final |

---

## 2. Feature Summary

### Mục tiêu kinh doanh
Xây dựng hệ thống Quản Trị Nhân Sự (HRM) tập trung, tự động hóa toàn bộ quy trình quản lý nhân sự trong doanh nghiệp, giúp tiết kiệm 60% thời gian xử lý thủ công của HR và đảm bảo tính chính xác, tuân thủ pháp luật.

### 5 Module chính

| Module | Mô tả ngắn | Actors chính |
|---|---|---|
| Chấm Công | Đồng bộ máy chấm công, tính giờ làm/OT/trễ, chỉnh sửa có approval | HR Admin, Line Manager, System |
| Nghỉ Phép | Nộp đơn online, workflow duyệt 2 cấp, quản lý số ngày phép | Nhân viên, Line Manager, HR Manager |
| Tính Lương | Tự động tính lương (Gross/BH/TNCN/Net), phiếu lương điện tử, file ngân hàng | HR Manager, Payroll Accountant |
| Khung Năng Lực | Competency Dictionary, đánh giá định kỳ, Gap Analysis tự động | HR Admin, Manager, Nhân viên |
| KPI | Thiết lập KPI có trọng số, tracking hàng tháng, tính điểm, liên kết thưởng | Manager, Nhân viên, HR Manager |

---

## 3. Key Business Rules (Đặc biệt quan trọng cho Dev)

| Rule | Module | Nội dung |
|---|---|---|
| RULE-HR-002 | Chấm công, Lương | OT chỉ tính khi vượt 8h/ngày hoặc theo ca |
| RULE-HR-003 | Lương | OT tối đa 200h/năm (chờ Legal confirm) |
| RULE-HR-005 | Nghỉ phép | Maternity: 6 tháng nữ / Paternity: 5-14 ngày nam |
| RULE-HR-006 | Lương | Chỉ HR Manager/Payroll Accountant được lock bảng lương |
| RULE-HR-007 | All | Dữ liệu lương/chấm công: chỉ người liên quan mới xem được |
| RULE-HR-008 | KPI | Nhân viên phải acknowledge KPI mới có hiệu lực |
| RULE-HR-009 | KPI | Tổng trọng số KPI = 100% |
| RULE-HR-010 | Năng lực | Đánh giá năng lực tối thiểu 1 lần/năm |

---

## 4. Payroll Calculation Summary (Cần Dev đặc biệt chú ý)

```
Gross = (Lương_CB / Ngày_chuẩn) × Ngày_thực + OT + Phụ cấp - Vắng_không_phép
BH_NV = Lương_đóng_BH × 10.5%  (BHXH 8% + BHYT 1.5% + BHTN 1%)
TNCN  = Biểu lũy tiến 7 bậc (sau giảm trừ gia cảnh: 11tr + 4.4tr×số người phụ thuộc)
Net   = Gross - BH_NV - TNCN
```

OT rate: × 1.5 (thường) / × 2.0 (cuối tuần) / × 3.0 (ngày lễ)

---

## 5. Open Questions (Cần Product Owner / HR Director trả lời)

| OQ ID | Question | Owner | Impact | Deadline |
|---|---|---|---|---|
| OQ-001 | Ca linh hoạt (flexible shift) tính OT theo tiêu chí nào? | HR Manager | Module Chấm Công, Lương | Trước Sprint 1 |
| OQ-002 | Danh sách phụ cấp nào tính vào lương đóng BH theo ND145/2020? | HR + Legal | Module Lương | Trước Sprint 2 |
| OQ-003 | OT tối đa/năm: 200h hay 300h (theo đặc thù ngành)? | Legal | Module Lương | Trước Sprint 2 |
| OQ-004 | Sick Leave cần giấy bác sĩ sau bao nhiêu ngày? Nộp online hay bản gốc? | HR Manager | Module Nghỉ phép | Trước Sprint 2 |
| OQ-005 | Bonus formula chi tiết khi liên kết với điểm KPI? | HR Director | Module KPI | Trước Sprint 4 |
| OQ-006 | KPI score per item có bị cap ở 100% không? Hay cho phép over-achieve? | HR Director | Module KPI | Trước Sprint 4 |
| OQ-007 | Cho phép split leave type trong 1 đơn (part Annual + part Unpaid) không? | HR Director | Module Nghỉ phép | Trước Sprint 2 |
| OQ-008 | Có nhân viên nước ngoài cần xử lý BH/thuế TNCN riêng không? | HR + Legal | Module Lương | Trước Sprint 2 |
| OQ-009 | Nhân viên mới join giữa tháng: pro-rated tính từ ngày join hay ngày HDLĐ ký? | HR Manager | Module Lương | Trước Sprint 2 |
| OQ-010 | Thiết bị máy chấm công: brand, model, có API hay chỉ export CSV? | IT Admin | Module Chấm Công | URGENT |

---

## 6. Assumptions (Dev/QA cần biết)

| ASM ID | Assumption |
|---|---|
| ASM-001 | Máy chấm công có thể export CSV hoặc có API |
| ASM-002 | Mỗi nhân viên định danh bằng Employee ID duy nhất |
| ASM-003 | Workflow duyệt phép 2 cấp: Line Manager → HR Manager |
| ASM-004 | Lương trả ngày 15 tháng sau |
| ASM-005 | OT: 1.5x/2x/3x theo Luật LĐ VN 2019 |
| ASM-006 | Full-time: 12 ngày phép/năm; chuyển tối đa 5 ngày sang năm sau |
| ASM-007 | KPI đánh giá theo quý |
| ASM-008 | SSO qua Active Directory công ty |
| ASM-009 | Ngôn ngữ hệ thống: Tiếng Việt |
| ASM-010 | Dữ liệu hiện tại sẽ được migration từ Excel |

---

## 7. Risks (Dev/QA cần lưu ý)

| RSK ID | Risk | Mitigation |
|---|---|---|
| RSK-001 | Tích hợp máy chấm công phức tạp | Làm rõ API spec trước khi code |
| RSK-002 | Công thức tính lương dễ sai | UAT chặt chẽ với Payroll Accountant, test với dữ liệu thực |
| RSK-003 | Nhân viên không quen dùng | Cần training, UX phải đơn giản |
| RSK-004 | Thay đổi pháp luật giữa dự án | Thiết kế rule-based, có config động |
| RSK-005 | Data migration từ Excel có sai sót | Data validation, parallel run 1 tháng |
| RSK-006 | Performance tính lương 500+ NV cuối tháng | Batch job async, không block UI |

---

## 8. Suggested Sprint Breakdown (Gợi ý)

| Sprint | Module | Deliverable |
|---|---|---|
| Sprint 1 | Chấm Công | Sync máy chấm công, xem chấm công cá nhân, chỉnh sửa chấm công |
| Sprint 2 | Nghỉ Phép | Nộp đơn, workflow duyệt 2 cấp, quản lý số ngày phép |
| Sprint 3 | Tính Lương (Core) | Tính lương cơ bản + BH + TNCN, bảng lương, lock, payslip |
| Sprint 4 | Tính Lương (Advanced) | Xuất file ngân hàng, báo cáo, PIT report, điều chỉnh bảng lương |
| Sprint 5 | Khung Năng Lực | Competency dictionary, đánh giá, Gap Analysis |
| Sprint 6 | KPI | Thiết lập KPI, tracking, tính điểm, dashboard, bonus link |
| Sprint 7 | UAT & Polish | Sửa lỗi, migration data, training, go-live |

---

## 9. Handoff Checklist

- [x] Business Requirements đầy đủ (5 module, 43 BR)
- [x] Use Cases đầy đủ (42 UC, 8 actors)
- [x] Business Flow với decision points
- [x] URD với User Stories và exceptions
- [x] SRS Functional Spec với screen list và FR
- [x] Acceptance Criteria theo Given/When/Then
- [x] Traceability Matrix đầy đủ BR→UC→FR→AC
- [x] BA Review với findings P0-P3
- [x] Open Questions list
- [x] Risk Register
- [ ] Legal sign-off (PENDING — cần trước go-live)
- [ ] IT Admin xác nhận API máy chấm công (PENDING)
- [ ] HR Director xác nhận bonus formula (PENDING)

---

**Ghi chú cuối:** Package này sẵn sàng cho Dev Sprint 1. Các module tiếp theo (Lương, KPI) cần giải quyết open questions trước khi bắt đầu. BA sẵn sàng hỗ trợ giải đáp trong suốt quá trình development.
