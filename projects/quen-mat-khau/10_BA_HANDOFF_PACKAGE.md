# BA HANDOFF PACKAGE
## Feature: Quên Mật Khẩu (Forgot Password)

## Package Info
- Project: Authentication Module
- Module: Quên Mật Khẩu (Forgot Password)
- Version: 1.0 — Draft (Pending P1 issue resolution)
- Date: 2026-05-29
- BA owner: BA-AI-Workflows

---

## Deliverables

| # | Deliverable | File | Status |
|---|---|---|---|
| 1 | Intake | [01_BA_INTAKE.md](./01_BA_INTAKE.md) | ✅ Complete |
| 2 | Business Requirements | [02_BUSINESS_REQUIREMENTS.md](./02_BUSINESS_REQUIREMENTS.md) | ✅ Complete |
| 3 | Use Case Baseline | [03_USECASE_BASELINE.md](./03_USECASE_BASELINE.md) | ✅ Complete |
| 4 | Business Flow | [04_BUSINESS_FLOW.md](./04_BUSINESS_FLOW.md) | ✅ Complete |
| 5 | URD | [05_URD.md](./05_URD.md) | ✅ Complete |
| 6 | SRS Function Spec | [06_SRS_FUNCTION_SPEC.md](./06_SRS_FUNCTION_SPEC.md) | ✅ Complete |
| 7 | Acceptance Criteria | [07_ACCEPTANCE_CRITERIA.md](./07_ACCEPTANCE_CRITERIA.md) | ✅ Complete |
| 8 | Traceability Matrix | [08_TRACEABILITY_MATRIX.md](./08_TRACEABILITY_MATRIX.md) | ✅ Complete |
| 9 | BA Review Log | [09_BA_REVIEW_LOG.md](./09_BA_REVIEW_LOG.md) | ✅ Complete |

---

## Readiness Checklist

- [x] Scope là rõ ràng và đã định nghĩa In/Out scope
- [x] Requirements có thể trace từ BR → UC → URD → SRS → AC
- [x] Use cases bao gồm exception và alternative flows
- [x] Business rules được document đầy đủ (10 RULE)
- [x] Acceptance criteria có thể test (có Given/When/Then)
- [x] Open questions được liệt kê (6 OQ trong Intake + 7 GAP)
- [x] Risks và assumptions được liệt kê và documented
- [x] BA review đã được thực hiện (BA-8)
- [ ] **P1 issues chưa được resolve (F-001, F-002, F-003, F-004) — BLOCK HANDOFF**
- [ ] Security Team sign-off ASM-003 (OTP spec)
- [ ] PO confirm auto-redirect behavior (SRS-004)

---

## Key Decisions & Assumptions

| ID | Decision/Assumption | Confirmed By | Date |
|---|---|---|---|
| ASM-001 | Email service và SMS gateway đã hoạt động | — | Pending |
| ASM-002 | Email là identifier chính; SĐT là phụ | — | Pending |
| ASM-003 | OTP = 6 chữ số, TTL = 10 phút | Security Team | ⏳ Pending |
| ASM-004 | Password policy: min 8, uppercase, lowercase, digit, special | — | Assumed |
| ASM-005 | Sau reset: invalidate TẤT CẢ session, phải đăng nhập lại | — | Assumed |
| DEC-001 | Không tiết lộ account tồn tại hay không (anti-enumeration) | PO + Security | ⏳ Pending confirm wording |
| DEC-002 | Rate limit: 5 request/email-SĐT/ngày | Security Policy | Assumed |

---

## Open Questions (Pending)

| OQ ID | Question | Impact | Owner | Status |
|---|---|---|---|---|
| OQ-001 | Email và SMS đều được hỗ trợ? Nếu có, ưu tiên kênh nào? Fallback? | High — ảnh hưởng SRS-001, URD-001 | PO + Tech Lead | Open |
| OQ-002 | Wording chính xác cho thông báo anti-enumeration? | High — SRS-001, AC-003 | PO + Security | Open |
| OQ-003 | Mật khẩu mới có cần khác bao nhiêu mật khẩu gần nhất? (Hiện tại: chỉ khác mật khẩu hiện tại) | Medium | PO + Security | Open |
| OQ-004 | Sau reset thành công, có auto-login không? | Medium — SRS-004, AC-016 | PO | Open (Assumed: No) |
| OQ-005 | Invalidate TẤT CẢ session hay chỉ session hiện tại? | High — RULE-007, AC-018 | Security | Open (Assumed: Tất cả) |
| OQ-006 | Nếu email xác nhận thay đổi fail, có rollback reset không? | Medium — AC-017, F-003 | PO | Open |

---

## Risks

| Risk ID | Description | Probability | Impact | Mitigation |
|---|---|---|---|---|
| RSK-001 | Account enumeration nếu response tiết lộ account existence | Medium | High | Anti-enumeration response đã được spec trong SRS-001, AC-003 |
| RSK-002 | Brute-force OTP | Medium | High | Rate limiting + OTP lockout sau 5 lần sai (RULE-003, RULE-004) |
| RSK-003 | OTP/SMS bị chặn bởi spam filter | Low | Medium | Resend OTP flow (UC-003) + log & monitor |
| RSK-004 | Reset token bị leak trong log | Low | High | RULE-008: Không log token/OTP |
| RSK-005 | Session không bị invalidate đúng cách | Low | High | RULE-007, AC-018 — cần test bắt buộc |

---

## Final Notes

> ⚠️ **PACKAGE STATUS: DRAFT — NOT READY FOR HANDOFF**
>
> Tất cả 4 P1 issues trong BA Review Log phải được resolve trước khi handoff chính thức cho Dev/QA/PO.
>
> Sau khi P1 issues được giải quyết:
> 1. Cập nhật BR, SRS, AC tương ứng
> 2. Re-run traceability check
> 3. BA-8 confirm READY
> 4. Cập nhật version → 1.0 Final và đổi status thành READY FOR HANDOFF
