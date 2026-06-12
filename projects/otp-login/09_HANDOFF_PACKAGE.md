# BA HANDOFF PACKAGE — OTP Login

## Package Info
- Project: Passwordless Login with OTP
- Module: OTP Login
- Version: v0.1 — Conditional Handoff
- Date: 2026-05-27
- BA owner: BA-0 Orchestrator

---

## Deliverables

| Artifact | File | Status |
|---|---|---|
| Intake | [01_BA_INTAKE.md](01_BA_INTAKE.md) | Done |
| Business Requirements | [02_BUSINESS_REQUIREMENTS.md](02_BUSINESS_REQUIREMENTS.md) | Done — 9 BRs, 7 Rules |
| Use Cases | [03_USECASE_BASELINE.md](03_USECASE_BASELINE.md) | Done — 3 UCs, 8 exceptions |
| Business Flow | [04_BUSINESS_FLOW.md](04_BUSINESS_FLOW.md) | Done — Flowchart + State diagram |
| URD/SRS | [05_URD_SRS_DRAFT.md](05_URD_SRS_DRAFT.md) | Done — 2 SRS specs |
| Acceptance Criteria | [06_ACCEPTANCE_CRITERIA.md](06_ACCEPTANCE_CRITERIA.md) | Done — 5 happy + 9 negative |
| Traceability Matrix | [07_TRACEABILITY_MATRIX.md](07_TRACEABILITY_MATRIX.md) | Done — 100% BR/Rule covered, 7 gaps logged |
| BA Review Log | [08_BA_REVIEW_LOG.md](08_BA_REVIEW_LOG.md) | Done — CONDITIONAL PASS |

---

## Readiness Checklist

- [x] Scope la ro rang (in/out documented).
- [x] Requirements co ID, source, priority, trace.
- [x] Use cases co actor, trigger, flow, exception, post-condition.
- [x] Business rules da duoc document.
- [x] Acceptance criteria co the test duoc (Given/When/Then).
- [x] Open questions da duoc log ro rang (OQ-001 den OQ-006).
- [x] Risks va assumptions da duoc log (RSK-001, RSK-002, RSK-003 / ASM-001 den ASM-003).
- [x] BA review da hoan thanh.
- [ ] **OQ-001 → OQ-006 chua duoc PO/Security sign off** — BLOCK nhẹ.

---

## Open Questions cho PO/Security (Can confirm truoc khi Dev build)

| OQ ID | Cau hoi | Owner | Impact |
|---|---|---|---|
| OQ-001 | Kenh gui OTP: email, SMS, hay ca hai? Nguoi dung chon hay system quyet? | PO | SRS-001, AC-001, AC-002 |
| OQ-002 | Thoi gian hieu luc OTP? (Dang gia su 5 phut) | PO + Security | RULE-002, AC-013 |
| OQ-003 | So lan nhap sai toi da? (Dang gia su 5 lan) | Security | RULE-003, AC-011, AC-012 |
| OQ-004 | Cooldown resend bao lau? Toi da bao nhieu lan resend? (Dang gia su 60s, chua co gioi han tong) | PO | RULE-004, AC-015 |
| OQ-005 | User chua co tai khoan: thong bao gi? (Hien dang dung generic message) | PO | SRS-001 |
| OQ-006 | Session TTL sau OTP login? (Dang gia su 8 gio) | Security | RULE-007, AC-004 |

---

## Final Notes

- Package nay du de Dev/QA bat dau plan va estimate.
- Cac gia su da duoc dong la ro rang — Dev khong nen tu y chot neu chua co PO confirm.
- Khi PO/Security confirm cac OQ, BA-2, BA-5, BA-6 can cap nhat tuong ung.
- Sau khi update OQ → chay lai BA-7 va BA-8 de dong final package.
