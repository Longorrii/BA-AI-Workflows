# BA REVIEW LOG
## Feature: Quản Trị Nhân Sự (HRM)

- Review date: 2026-05-29
- Reviewer: BA-8 (Review Agent)
- Package reviewed: Full — 01 Intake → 08 Traceability Matrix
- Verdict: **CONDITIONALLY READY** — Cần giải quyết GAP-001, GAP-002, GAP-006 trước khi dev sprint bắt đầu

---

## Review Summary

| Category | Count | Critical (P0) | High (P1) | Medium (P2) | Low (P3) |
|---|---|---|---|---|---|
| Ambiguity | 3 | 0 | 2 | 1 | 0 |
| Missing Info | 4 | 0 | 2 | 2 | 0 |
| Contradiction | 0 | 0 | 0 | 0 | 0 |
| Exception gaps | 3 | 0 | 1 | 2 | 0 |
| Testability issues | 2 | 0 | 0 | 2 | 0 |
| **Total** | **12** | **0** | **5** | **6** | **0** |

---

## Detailed Findings

### AMB-001 — Ambiguity — P1 (High)
- **Location**: BR-ATT-007, SRS-ATT-001 / FR-ATT-005
- **Finding**: "Ca linh hoạt" (flexible shift) chưa được định nghĩa rõ. Hệ thống tính OT cho ca linh hoạt theo tiêu chí nào? 8 tiếng/ngày? Hay theo lịch đăng ký trước?
- **Impact**: Nếu không làm rõ, logic tính OT sai cho nhân viên ca linh hoạt, ảnh hưởng trực tiếp tính lương.
- **Action**: HR Manager cần define ca linh hoạt: standard hours/ngày là bao nhiêu? OT tính khi vượt ngưỡng nào?
- **Owner**: HR Manager
- **Deadline**: Trước Sprint 1

### AMB-002 — Ambiguity — P1 (High)
- **Location**: BR-PAY-003, SRS-PAY-001 / FR-PAY-003
- **Finding**: "Mức lương đóng BHXH" — chưa rõ cách xử lý khi nhân viên có phụ cấp không thường xuyên. Phụ cấp nào tính vào lương đóng BH, phụ cấp nào không?
- **Impact**: Tính sai BHXH ảnh hưởng cả tài chính DN và quyền lợi NV. Vi phạm pháp luật nếu sai.
- **Action**: HR Manager + Legal cần xác nhận danh sách phụ cấp tính/không tính vào lương đóng BH theo Nghị định 145/2020.
- **Owner**: HR Manager + Legal
- **Deadline**: Trước Sprint 2 (Module Payroll)

### AMB-003 — Ambiguity — P2 (Medium)
- **Location**: URD-LV-001 / EXC-LV-001
- **Finding**: Khi nhân viên không đủ Annual Leave nhưng muốn nghỉ, hệ thống "gợi ý chuyển sang Unpaid Leave". Tuy nhiên chưa rõ: nhân viên có thể tách đơn (một phần Annual + một phần Unpaid) trong cùng 1 đơn không?
- **Impact**: UX và logic tính ngày phép bị mơ hồ.
- **Action**: HR Director xác nhận: cho phép split leave type trong 1 đơn hay không.
- **Owner**: HR Director
- **Deadline**: Trước Sprint 2

---

### MISS-001 — Missing Information — P1 (High)
- **Location**: GAP-001 — Tích hợp máy chấm công
- **Finding**: Tài liệu kỹ thuật máy chấm công chưa có. SRS FR-ATT-001 chỉ đề cập "API hoặc CSV" nhưng chưa có spec cụ thể: endpoint, authentication, format CSV, encoding.
- **Impact**: Dev không thể implement FR-ATT-001 nếu không có technical spec. Block toàn bộ Module Chấm Công.
- **Action**: IT Admin cung cấp tài liệu kỹ thuật máy chấm công trong tuần này.
- **Owner**: IT Admin
- **Deadline**: URGENT — trước khi bắt đầu Sprint 1

### MISS-002 — Missing Information — P1 (High)
- **Location**: GAP-006 — OT tối đa theo ngành
- **Finding**: RULE-HR-003 ghi "tối đa 200 giờ/năm (hoặc 300 giờ theo đặc thù ngành)" — chưa xác định áp dụng ngưỡng nào cho doanh nghiệp này.
- **Impact**: Hệ thống không thể cảnh báo khi vượt ngưỡng OT, vi phạm Luật LĐ.
- **Action**: Legal xác nhận ngành nghề và ngưỡng OT áp dụng.
- **Owner**: Legal/HR Director
- **Deadline**: Trước Sprint 2

### MISS-003 — Missing Information — P2 (Medium)
- **Location**: GAP-003 — Sick Leave giấy bác sĩ
- **Finding**: Chưa define: bao nhiêu ngày Sick Leave cần nộp giấy bác sĩ? Nộp giấy qua hệ thống hay nộp bản gốc cho HR?
- **Impact**: Quy trình không rõ ràng, HR không biết cách xử lý đơn Sick Leave.
- **Action**: HR Manager xác nhận policy Sick Leave documentation.
- **Owner**: HR Manager
- **Deadline**: Trước Sprint 2

### MISS-004 — Missing Information — P2 (Medium)
- **Location**: GAP-004 — Bonus formula
- **Finding**: BR-KPI-005 và FR-KPI-010 đề cập "liên kết KPI với bonus" nhưng formula cụ thể chưa có. Acceptance criteria AC-KPI-001-05 cũng không thể viết test case hoàn chỉnh.
- **Impact**: FR-KPI-010 không thể implement và test.
- **Action**: HR Director cung cấp bonus formula chi tiết (tỷ lệ % theo điểm KPI).
- **Owner**: HR Director
- **Deadline**: Trước Sprint 4 (Module KPI)

---

### EXC-GAP-001 — Exception Gap — P1 (High)
- **Location**: Flow 3 (Tính Lương) — FR-PAY-001
- **Finding**: Chưa có exception handling cho trường hợp nhân viên mới vào giữa tháng (pro-rated salary). Logic tính ngày công cho nhân viên join ngày 15/5 phải khác nhân viên toàn tháng.
- **Impact**: Tính sai lương nhân viên mới → khiếu nại, vi phạm hợp đồng.
- **Action**: HR Manager xác nhận: tính pro-rated theo ngày join? Ngày tính: ngày thực tế hay ngày HDLĐ ký?
- **Owner**: HR Manager
- **Deadline**: Trước Sprint 2

### EXC-GAP-002 — Exception Gap — P2 (Medium)
- **Location**: URD-ATT-001 / EXC-ATT-002
- **Finding**: Khi nhân viên quên chấm vào (chỉ có check-out), hệ thống tạo "Incomplete". Chưa rõ: giờ vào được default tính thế nào? Giờ bắt đầu ca? Hay 0 giờ công (vắng mặt)?
- **Impact**: Tính sai công/OT nếu xử lý sai.
- **Action**: HR Manager xác nhận policy xử lý bản ghi Incomplete.
- **Owner**: HR Manager

### EXC-GAP-003 — Exception Gap — P2 (Medium)
- **Location**: SRS-PAY-001 / FR-PAY-003
- **Finding**: Chưa có exception cho trường hợp nhân viên nước ngoài không đóng BHXH theo Việt Nam và có mức thuế TNCN flat rate 20%.
- **Impact**: Tính sai lương nhân viên nước ngoài.
- **Action**: HR Manager + Legal xác nhận: có nhân viên nước ngoài không? Cần xử lý riêng?
- **Owner**: HR Manager + Legal

---

### TEST-001 — Testability Issue — P2 (Medium)
- **Location**: AC-PAY-001-01
- **Finding**: AC-PAY-001-01 giả sử tháng 5/2026 có 22 ngày công nhưng số ngày công chuẩn thực tế thay đổi theo lịch. Test case cần có fixture data rõ ràng (danh sách ngày làm việc, ngày lễ tháng 5/2026).
- **Action**: QA team cần tạo test data fixture tháng 5/2026 với lịch nghỉ lễ chính xác (30/4-1/5).
- **Owner**: QA Team

### TEST-002 — Testability Issue — P2 (Medium)
- **Location**: AC-KPI-001-03
- **Finding**: AC-KPI-001-03 giả sử actual/target có thể vượt 100% (satisfaction 4.8/4.5 = 106.7%). Chưa rõ: Weighted Score có bị cap ở 100% không? Hay cho phép over-achieve?
- **Impact**: Logic tính điểm KPI có thể khác nhau giữa test expectation và implementation.
- **Action**: HR Director xác nhận: KPI score có cap ở 100% per KPI item không?
- **Owner**: HR Director

---

## Positive Findings (Đánh giá tốt)

- Scope 5 module được phân tách rõ ràng, không chồng chéo
- Business Rules tuân thủ đúng Luật Lao động VN 2019 — đã dẫn chiếu cụ thể
- Acceptance Criteria viết đúng format Given/When/Then, có tính toán số cụ thể
- Traceability từ BR → UC → FR → AC đầy đủ, không có orphan requirement
- Exception handling cho các happy path + edge case đã cover tốt
- Cross-module AC (AC-CROSS-001, 002, 003) thể hiện tư duy tích hợp end-to-end

---

## Gate Checklist (BA_QUALITY_GATES)

| Gate | Criteria | Status |
|---|---|---|
| G1 | Business goal rõ ràng, đo lường được | ✅ PASS |
| G2 | Scope In/Out đầy đủ | ✅ PASS |
| G3 | Stakeholders đầy đủ và có RACI | ✅ PASS |
| G4 | BR → UC → FR → AC traceable | ✅ PASS |
| G5 | Business Rules có nguồn tham chiếu | ✅ PASS |
| G6 | Exceptions đủ cho critical paths | ⚠️ PARTIAL — EXC-GAP-001 cần bổ sung |
| G7 | AC viết theo Given/When/Then | ✅ PASS |
| G8 | Không có ambiguity critical (P0) | ✅ PASS |
| G9 | Dependencies đã xác định | ⚠️ PARTIAL — GAP-001 chưa có technical spec |
| G10 | Legal/Compliance đã review scope | ⚠️ PENDING — cần Legal sign-off |

---

## Final Verdict

> **CONDITIONALLY READY FOR DEV**
>
> Gói tài liệu đủ chất lượng để bắt đầu Sprint 1 (Chấm công + cơ sở hạ tầng). **KHÔNG** nên bắt đầu Sprint Payroll cho đến khi AMB-002, MISS-002, EXC-GAP-001 được giải quyết.
>
> **Các action items cần hoàn thành trước Sprint 1:**
> - MISS-001: IT Admin cung cấp tài liệu API máy chấm công
> - AMB-001: HR Manager define "ca linh hoạt"
>
> **Các action items cần hoàn thành trước Sprint Payroll:**
> - AMB-002: Xác nhận phụ cấp tính vào lương đóng BH
> - MISS-002: Legal xác nhận ngưỡng OT/năm
> - EXC-GAP-001: Policy tính lương pro-rated nhân viên mới
