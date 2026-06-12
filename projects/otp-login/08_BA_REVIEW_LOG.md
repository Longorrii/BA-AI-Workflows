# BA REVIEW LOG — OTP Login

## Review Summary
- Package reviewed: OTP Login BA Package v0.1
- Review date: 2026-05-27
- Reviewer: BA-8 BA Reviewer
- Readiness verdict: CONDITIONAL PASS — San sang handoff voi dieu kien cac OQ duoi day duoc PO confirm truoc khi Dev build.

---

## Findings

### P0 — Blockers (Phai fix truoc khi handoff)
> Khong co P0. Package du dieu kien handoff conditional.

### P1 — Critical (Anh huong dang ke den implementation)

| Finding ID | Location | Issue | Required Action |
|---|---|---|---|
| P1-001 | OQ-001, BR-001 | Kenh gui OTP (email vs SMS vs ca hai) chua duoc confirm. Neu ca hai thi UX chon kenh can mo ta them. | PO confirm truoc khi Dev build SRS-001 |
| P1-002 | OQ-002, RULE-002 | Thoi gian hieu luc OTP (5 phut gia su) chua duoc sign off. Thay doi anh huong RULE-002, AC-013. | PO + Security confirm |
| P1-003 | OQ-003, RULE-003 | So lan nhap sai toi da (5 lan gia su) chua chinh xac. Anh huong AC-011, AC-012. | Security confirm |

### P2 — Major (Nen fix truoc handoff)

| Finding ID | Location | Issue | Required Action |
|---|---|---|---|
| P2-001 | GAP-006 | Chua co AC cho fallback khi email/SMS service bi down (RSK-001). | BA-6 bo sung AC-017 da co, nhung chua co AC kiem tra he thong khoi phuc. |
| P2-002 | GAP-007 | Chua co gioi han tong so lan resend (chi co 60s cooldown). Can xac dinh max resend count. | OQ-004 can hoi them: "Toi da bao nhieu lan resend?" |
| P2-003 | SRS-002, UC-002 | Chua mo ta ro ket qua neu user dong browser giua chung / session OTP request het han truoc khi submit. | BA-5 bo sung vao SRS-002 error handling |

### P3 — Minor (Co the fix sau)

| Finding ID | Location | Issue | Required Action |
|---|---|---|---|
| P3-001 | SRS-001, SRS-002 | Chua co accessibility requirement (e.g., OTP field phai support autofill tu email/SMS tren mobile). | Bo sung vao SRS sau neu co non-functional req |
| P3-002 | Templates | Chua co template cho "Notification Content" — noi dung email/SMS OTP chua duoc dinh nghia. | Tao them template cho noi dung OTP message |

---

## Logic Check

| Check | Result | Notes |
|---|---|---|
| Ambiguity | PARTIAL — 6 OQ con open | Cac gia su duoc log ro rang |
| Contradiction | PASS — Khong phat hien mau thuan | RULE-005 nhat quan qua UC-001, UC-002, UC-003 |
| Exception coverage | PASS — 8 exception cases trong UC | GAP-006, GAP-007 can them AC |
| Testability | PASS — AC viet theo Given/When/Then | |
| Completeness | CONDITIONAL — 9/9 BR covered, 2 gaps AC | P2-001, P2-002 |

---

## Required Actions truoc Handoff

1. PO confirm OQ-001 (kenh gui OTP)
2. PO + Security confirm OQ-002 (thoi gian OTP)
3. Security confirm OQ-003 (so lan sai toi da)
4. PO confirm OQ-004 (so lan resend toi da)
5. Security confirm OQ-006 (session TTL)
6. BA-5 bo sung SRS-002: edge case dong browser giua chung
7. BA-6 bo sung AC cho max resend limit
