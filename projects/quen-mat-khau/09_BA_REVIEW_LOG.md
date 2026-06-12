# BA REVIEW LOG
## Feature: Quên Mật Khẩu (Forgot Password)
## Reviewer: BA-8 (BA Reviewer)
## Review Date: 2026-05-29

---

## Review Summary

| Category | Total Issues | P0 | P1 | P2 | P3 |
|---|---|---|---|---|---|
| Completeness | 2 | 0 | 1 | 1 | 0 |
| Consistency | 1 | 0 | 0 | 1 | 0 |
| Ambiguity | 4 | 0 | 2 | 1 | 1 |
| Exception Coverage | 2 | 0 | 1 | 1 | 0 |
| Testability | 1 | 0 | 0 | 0 | 1 |
| **Total** | **10** | **0** | **4** | **4** | **2** |

---

## Findings

### P1 — High Priority (Phải sửa trước handoff)

#### F-001 [P1] — Ambiguity: Kênh gửi OTP chưa được xác nhận
- **Artifact**: URD-001, SRS-001, BR-001
- **Issue**: Open question OQ-001 chưa được resolved: hệ thống hỗ trợ cả email và SMS không? Nếu có, khi user có cả 2, ưu tiên kênh nào? Có fallback không?
- **Impact**: Dev không biết implement kênh nào, logic ưu tiên, fallback
- **Required Fix**: Confirm với PO và Tech Lead. Cập nhật BR-001/URD-001/SRS-001 tương ứng.
- **Owner**: PO + Tech Lead
- **Status**: Open

#### F-002 [P1] — Ambiguity: Wording chống account enumeration chưa được PO confirm
- **Artifact**: SRS-001, AC-003
- **Issue**: Wording thông báo chung chưa được PO và Security Team sign-off chính thức. Nếu wording thay đổi, AC-003 cần cập nhật.
- **Impact**: Frontend implement sai message, hoặc Security team reject
- **Required Fix**: Confirm wording với PO & Security. Lock vào SRS-001 và AC-003.
- **Owner**: PO + Security
- **Status**: Open

#### F-003 [P1] — Exception Coverage: Thiếu AC cho failure case email xác nhận (AC-017)
- **Artifact**: SRS-003, AC-017
- **Issue**: AC-017 chỉ cover happy path (email xác nhận được gửi). Không có AC nào xử lý trường hợp email xác nhận bị fail gửi (bounce, SMTP error). Đây là trường hợp quan trọng vì liên quan đến audit và trải nghiệm người dùng.
- **Impact**: Dev không biết xử lý khi email fail; QA không test được
- **Required Fix**: Thêm AC-021: "Khi email xác nhận thay đổi thất bại, hệ thống log lỗi nội bộ nhưng vẫn coi reset là thành công (không rollback)" hoặc ngược lại — cần quyết định của PO.
- **Owner**: BA + PO
- **Status**: Open

#### F-004 [P1] — Completeness: NFR cho thời gian gửi OTP (BR-002) thiếu AC/test
- **Artifact**: BR-002, SRS-001
- **Issue**: BR-002 yêu cầu OTP gửi trong 60s, nhưng không có AC nào kiểm tra performance requirement này. GAP-001 đã ghi nhận nhưng chưa được resolve.
- **Impact**: QA không có cơ sở test; có thể bỏ sót lỗi performance
- **Required Fix**: Thêm NFR requirement hoặc AC performance: "Khi tải bình thường, OTP phải được gửi trong vòng 60 giây" + SLA cho email/SMS service.
- **Owner**: BA + QA + Infra
- **Status**: Open

---

### P2 — Medium Priority (Nên sửa trước handoff)

#### F-005 [P2] — Completeness: ASM-003 chưa được Security Team confirm
- **Artifact**: 01_BA_INTAKE.md (ASM-003), SRS-002
- **Issue**: Assumption về OTP = 6 chữ số, TTL = 10 phút chưa có sign-off từ Security Team. Đây là thông số bảo mật quan trọng.
- **Required Fix**: Đưa ASM-003 vào danh sách cần Security Team review và confirm trước handoff.
- **Owner**: Security Team
- **Status**: Open

#### F-006 [P2] — Consistency: Reset token scope chưa đồng nhất giữa SRS-002 và SRS-003
- **Artifact**: SRS-002, SRS-003
- **Issue**: SRS-002 đề cập "reset token tạm thời" nhưng không spec rõ TTL của token này. SRS-003 nói token expire 10 phút nhưng không rõ 10 phút kể từ khi nào (từ khi OTP verify hay từ khi OTP tạo?).
- **Required Fix**: Làm rõ: reset token có TTL riêng (ví dụ: 15 phút từ khi OTP verify thành công) hay dùng chung TTL 10 phút của OTP session? Cập nhật SRS-002 và SRS-003.
- **Owner**: BA + Tech Lead
- **Status**: Open

#### F-007 [P2] — Ambiguity: Auto-redirect sau thành công chưa confirmed
- **Artifact**: SRS-004, AC-016
- **Issue**: SRS-004 ghi "(Optional) Auto-redirect sau 5 giây" nhưng không rõ đây là requirement hay enhancement. Nếu là requirement, cần thêm AC tương ứng.
- **Required Fix**: Confirm với PO: có bắt buộc auto-redirect không? Nếu có, thêm AC.
- **Owner**: PO + UX
- **Status**: Open

#### F-008 [P2] — Exception Coverage: Không có AC cho trường hợp mạng/server timeout ở bước submit OTP
- **Artifact**: SRS-002, AC
- **Issue**: Nếu request submit OTP bị timeout hoặc server trả về lỗi mạng, hành vi hệ thống chưa được spec: OTP có bị tính là đã dùng một lần không? Trải nghiệm người dùng ra sao?
- **Required Fix**: Thêm AC-022 hoặc exception trong SRS-002 cho timeout/network error case.
- **Owner**: BA + Tech Lead
- **Status**: Open

---

### P3 — Low Priority (Nice to fix)

#### F-009 [P3] — Testability: AC-020 (backend rate limit enforcement) cần tool/cách test rõ hơn
- **Artifact**: AC-020
- **Issue**: AC-020 yêu cầu bypass frontend và gọi API trực tiếp. Cần note rõ đây là security test case, không phải functional test case thông thường, và QA cần tool/script đặc biệt.
- **Required Fix**: Add note vào AC-020 về cách test (Postman/script); có thể chuyển sang Security Test suite.
- **Owner**: QA + Security
- **Status**: Open

#### F-010 [P3] — Ambiguity: Strength indicator UI chưa định nghĩa ngưỡng
- **Artifact**: SRS-003
- **Issue**: SRS-003 đề cập "Strength indicator" nhưng không định nghĩa ngưỡng: bao nhiêu rule đạt = Yếu/Trung bình/Mạnh?
- **Required Fix**: Định nghĩa logic strength indicator hoặc để UX design quyết định và document lại.
- **Owner**: UX + BA
- **Status**: Open

---

## Readiness Verdict

| Criterion | Status | Notes |
|---|---|---|
| Scope rõ ràng | ✅ Pass | |
| Requirements có thể trace | ✅ Pass | Traceability matrix đầy đủ |
| Use cases có exception | ✅ Pass | |
| Business rules được document | ✅ Pass | |
| Acceptance criteria có thể test | ⚠️ Partial | F-003, F-004, F-009 cần bổ sung |
| Open questions được liệt kê | ✅ Pass | GAP list đầy đủ |
| Risks và assumptions được liệt kê | ✅ Pass | |
| Các P1 issues được giải quyết | ❌ Fail | 4 P1 issues còn open |

**Verdict: NOT READY FOR HANDOFF** — Cần resolve 4 P1 issues trước khi handoff cho Dev/QA.

**Điều kiện để đạt READY**: Tất cả P1 issues (F-001 đến F-004) phải được resolve và artifact cập nhật.
