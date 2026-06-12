# TRACEABILITY MATRIX — OTP Login

## Matrix BR → UC → SRS → AC

| BR ID | UC ID | SRS ID | AC ID | Status | Gap/Notes |
|---|---|---|---|---|---|
| BR-001 | UC-001 | SRS-001 | AC-001, AC-002 | Covered | |
| BR-002 | UC-001 | SRS-001 | AC-001, AC-002 | Covered | |
| BR-003 | UC-002 | SRS-002 | AC-013 | Covered | |
| BR-004 | UC-002 | SRS-002 | AC-011, AC-012 | Covered | |
| BR-005 | UC-003 | SRS-002 | AC-005, AC-015 | Covered | |
| BR-006 | UC-001 | SRS-001 | AC-009 | Covered | |
| BR-007 | UC-002 | SRS-002 | AC-003, AC-004 | Covered | |
| BR-008 | UC-002 | SRS-002 | AC-014 | Covered | |
| BR-009 | UC-003 | SRS-002 | AC-016 | Covered | |
| RULE-001 | UC-001 | SRS-001 | AC-001, AC-002 | Covered | |
| RULE-002 | UC-002 | SRS-002 | AC-013 | Covered | |
| RULE-003 | UC-002 | SRS-002 | AC-011, AC-012 | Covered | |
| RULE-004 | UC-003 | SRS-002 | AC-015 | Covered | |
| RULE-005 | UC-001, UC-002, UC-003 | SRS-001, SRS-002 | AC-014, AC-016 | Covered | |
| RULE-006 | UC-001 | SRS-001 | AC-009 | Covered | |
| RULE-007 | UC-002 | SRS-002 | AC-004 | Covered | |

## Gap List

| Gap ID | Type | Description | Impact | Owner | Status |
|---|---|---|---|---|---|
| GAP-001 | Open Question | Kenh gui OTP (email vs SMS) chua duoc confirm (OQ-001) | AC-002 (SMS) co the khong applicable | PO | Open |
| GAP-002 | Open Question | Thoi gian hieu luc OTP chua chinh xac (OQ-002) — hien dang la 5 phut gia su | RULE-002, AC-013 can update khi co quyet dinh | PO + Security | Open |
| GAP-003 | Open Question | So lan nhap sai toi da chua chinh xac (OQ-003) — hien la 5 lan gia su | RULE-003, AC-011, AC-012 can update | PO + Security | Open |
| GAP-004 | Open Question | Thoi gian va so lan resend chua chinh xac (OQ-004) — hien la 60 giay gia su | RULE-004, AC-005, AC-015 can update | PO | Open |
| GAP-005 | Open Question | Thoi gian session chua chinh xac (OQ-006) — hien la 8 gio gia su | RULE-007, AC-004 can update | Security | Open |
| GAP-006 | Missing AC | Chua co AC cho truong hop Email/SMS service bi down co fallback | RSK-001 chua duoc cover bang AC | BA-6 | Open |
| GAP-007 | Missing AC | Chua co AC cho resend qua nhieu lan (OQ-004 — part 2: gioi han resend) | RSK-002 co the bi bo so | BA-6 | Open |

## Trace Coverage Summary
- BRs covered: 9/9 (100%)
- Rules covered: 7/7 (100%)
- UCs linked to BR: 3/3 (100%)
- ACs for happy path: 5
- ACs for negative: 9
- Open Gaps requiring PO decision: 5 (GAP-001 → GAP-005)
- Open Gaps requiring more ACs: 2 (GAP-006, GAP-007)
