# BA INTAKE

## Project
- Project name: Passwordless Login with OTP
- Module/feature: OTP Login
- Request date: 2026-05-27
- Requester: Product Owner
- BA owner: BA-0 Orchestrator

## Business Context
- Problem statement: Nguoi dung quen mat khau thuong xuyen, ty le drop-off tai man hinh login cao. Can giam ma sat khi dang nhap.
- Business goal: Cho phep nguoi dung dang nhap bang OTP gui qua email hoac SMS, khong can mat khau.
- Current process: Nguoi dung nhap email + password. Neu quen password phai reset qua email.
- Target process: Nguoi dung nhap email/so dien thoai → he thong gui OTP → nguoi dung nhap OTP → vao he thong.

## Scope
- In scope:
  - Man hinh yeu cau OTP (nhap email hoac SDT)
  - Sinh va gui OTP (email hoac SMS)
  - Man hinh nhap OTP + xac thuc
  - Tao session sau khi OTP hop le
  - Rate limiting va bao mat co ban
- Out of scope:
  - Dang ky tai khoan moi
  - Doi mat khau
  - OAuth / SSO / Social login
  - Quan ly thiet bi trusted
- Dependencies:
  - Email service (SMTP/SendGrid) hoac SMS gateway (Twilio/VNPT)
  - User database (phai ton tai user truoc)
- Constraints:
  - OTP phai co thoi han (chua xac dinh: 5 phut hay 10 phut?)
  - So lan thu OTP toi da chua duoc xac nhan

## Stakeholders
| Name/Role | Responsibility | Decision Power | Notes |
|---|---|---|---|
| Product Owner | Xac dinh business goal | High | Can quyet scope |
| Dev Team | Implementation | Medium | Can xac nhan feasibility |
| QA Team | Test OTP flow | Low | Nhan handoff de test |
| Security Team | Review bao mat | Medium | Can approve rate limit policy |

## Source Documents
| Source | Type | Owner | Notes |
|---|---|---|---|
| Stakeholder request | Verbal | PO | Chua co tai lieu viet |
| Existing login screen | UI | Dev | Tham khao flow hien tai |

## Initial Questions
- OQ-001: Kenh gui OTP la email, SMS, hay ca hai? Nguoi dung tu chon hay system quyet dinh?
- OQ-002: OTP co hieu luc bao lau? (5 phut / 10 phut)
- OQ-003: So lan nhap sai OTP toi da truoc khi bi khoa? (3 lan / 5 lan)
- OQ-004: OTP co the resend khong? Bao lau sau moi duoc resend?
- OQ-005: Neu user chua co tai khoan thi hien thi gi?
- OQ-006: Session sau khi OTP login ton tai bao lau?

## Assumptions
- ASM-001: User da co tai khoan trong he thong truoc khi dang nhap bang OTP.
- ASM-002: OTP la 6 chu so.
- ASM-003: He thong da co email service hoac SMS gateway san sang.

## Risks
- RSK-001: Neu SMS gateway bi down, user khong the dang nhap — can co fallback (email).
- RSK-002: Rate limiting qua kenh OTP chua ro rang → co the bi abuse (OTP bombing).
- RSK-003: OTP qua ngan (6 so) co the bi brute-force neu khong co rate limit.

## Intake Readiness
- Ready for requirement analysis: Yes (voi cac assumption ASM-001 den ASM-003)
- Reason: Business goal ro, scope in/out da xac dinh, cac open question da log — du de chuyen sang BA-2 viet requirement.
