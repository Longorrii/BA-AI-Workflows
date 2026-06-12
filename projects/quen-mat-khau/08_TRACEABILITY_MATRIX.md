# TRACEABILITY MATRIX
## Feature: Quên Mật Khẩu (Forgot Password)

| BR ID | UC ID | URD ID | SRS ID | AC ID | Status | Gap/Notes |
|---|---|---|---|---|---|---|
| BR-001 | UC-001, UC-005 | URD-001 | SRS-001, SRS-004 | AC-001, AC-002, AC-003, AC-016 | Covered | |
| BR-002 | UC-001 | URD-001 | SRS-001 | AC-001, AC-002 | Covered | Thời gian gửi ≤ 60s — cần NFR/performance test |
| BR-003 | UC-002 | URD-002 | SRS-002 | AC-004, AC-007, AC-019 | Covered | |
| BR-004 | UC-001 | URD-001 | SRS-001 | AC-011, AC-020 | Covered | Cần backend enforcement test (AC-020) |
| BR-005 | UC-002 | URD-002 | SRS-002 | AC-005, AC-006 | Covered | |
| BR-006 | UC-004 | URD-004 | SRS-003 | AC-013, AC-N004 | Covered | Validate cả FE và BE |
| BR-007 | UC-004 | URD-004 | SRS-003 | AC-010 | Covered | |
| BR-008 | UC-004 | URD-004 | SRS-003 | AC-018 | Covered | |
| BR-009 | UC-001 | URD-001 | SRS-001 | AC-003, AC-020 | Covered | Anti-enumeration — critical security requirement |
| BR-010 | UC-003 | URD-003 | SRS-002 | AC-008, AC-019 | Covered | |
| BR-011 | UC-004 | URD-004 | SRS-003 | AC-017 | Covered | Audit log — cần verify ở system/infra level |
| BR-012 | UC-004, UC-005 | URD-004 | SRS-003, SRS-004 | AC-017, AC-016 | Covered | |
| RULE-001 | UC-002 | URD-002 | SRS-002 | AC-007 | Covered | |
| RULE-002 | UC-002 | URD-002 | SRS-002 | AC-N002 | Covered | |
| RULE-003 | UC-002 | URD-002 | SRS-002 | AC-006 | Covered | |
| RULE-004 | UC-001 | URD-001 | SRS-001 | AC-011, AC-020 | Covered | |
| RULE-005 | UC-004 | URD-004 | SRS-003 | AC-013, AC-N004 | Covered | |
| RULE-006 | UC-004 | URD-004 | SRS-003 | AC-010 | Covered | |
| RULE-007 | UC-004 | URD-004 | SRS-003 | AC-018 | Covered | |
| RULE-008 | UC-001 | URD-001 | SRS-001 | AC-003 | Covered | |
| RULE-009 | UC-003 | URD-003 | SRS-002 | AC-008 | Covered | |
| RULE-010 | UC-004 | URD-004 | SRS-003 | AC-015, AC-N003 | Covered | |

## Gap List
| Gap ID | Type | Description | Impact | Owner | Status |
|---|---|---|---|---|---|
| GAP-001 | NFR Missing | BR-002 yêu cầu gửi OTP trong 60s nhưng chưa có Performance AC/NFR | Medium | QA / Infra | Open — cần thêm NFR test case |
| GAP-002 | OQ Open | OQ-001: Hỗ trợ cả email lẫn SMS không? Nếu có, ưu tiên kênh nào? | High | PO | Open |
| GAP-003 | OQ Open | OQ-002: Account enumeration response — cần confirm UX wording với PO & Security | High | PO / Security | Open |
| GAP-004 | OQ Open | OQ-004: Sau khi reset thành công, có auto-login không? (Hiện tại: không, phải đăng nhập lại) | Medium | PO | Open — assumed No |
| GAP-005 | OQ Open | OQ-005: Có invalidate tất cả sessions hay chỉ session hiện tại? (Hiện tại: tất cả — RULE-007) | Medium | Security | Assumed: tất cả sessions |
| GAP-006 | Missing AC | Chưa có AC cho luồng email xác nhận thay đổi mật khẩu bị fail (AC-017 happy path, nhưng thiếu failure case) | Low | BA / QA | Open |
| GAP-007 | Assumption | ASM-003: OTP = 6 chữ số, 10 phút — chưa được confirm bởi Security Team | High | Security | Open |
