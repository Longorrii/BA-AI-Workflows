# SRS FUNCTION SPEC — OTP Login

---

## SRS-001: Man hinh yeu cau OTP

- SRS ID: SRS-001
- Name: OTP Request Screen
- Related BR: BR-001, BR-002, BR-006
- Related UC: UC-001

### Preconditions
- Nguoi dung chua dang nhap.
- He thong email/SMS service san sang.

### Functional Behavior
- Hien thi form nhap email hoac so dien thoai.
- Sau khi submit: validate format → kiem tra DB → sinh + gui OTP → chuyen sang man hinh nhap OTP.
- Neu email/SDT khong ton tai: hien thong bao generic, khong redirect.

### UI / Interaction

| Area | Behavior | Validation | Error Message |
|---|---|---|---|
| Input email/SDT | Text field, placeholder "Email hoac so dien thoai" | Bat buoc, format email hoac 10-11 chu so | "Vui long nhap email hoac so dien thoai hop le" |
| Nut "Gui ma OTP" | Bat sau khi nhap du 1 ky tu | Disable khi dang xu ly | N/A |
| Loading state | Spinner hien thi trong luc API goi | N/A | N/A |
| Thong bao generic | Text "Neu thong tin nay hop le, ban se nhan duoc ma OTP" | N/A | N/A — luon hien khi submit, du ket qua the nao |

### Data Fields

| Field | Type | Required | Rule | Source | Notes |
|---|---|---|---|---|---|
| identifier | String | Yes | Email format hoac 10-11 chu so SDT Viet Nam | User input | Trim whitespace truoc khi validate |

### Business Rules
- RULE-001: OTP la 6 chu so ngau nhien.
- RULE-005: OTP cu bi vo hieu hoa khi OTP moi duoc sinh.
- RULE-006: Thong bao loi luon la generic — khong phan biet email ton tai hay khong.

### Error Handling

| Error Case | System Behavior | User Message |
|---|---|---|
| Format sai | Hien loi inline, khong goi API | "Vui long nhap email hoac so dien thoai hop le" |
| Email/SDT khong ton tai trong DB | Ghi log backend (khong expose), hien generic msg | "Neu thong tin nay hop le, ban se nhan duoc ma OTP" |
| Email/SMS service timeout | Hien loi chung, cho phep thu lai | "Khong gui duoc ma OTP. Vui long thu lai sau." |

### Trace
- BR: BR-001, BR-002, BR-006
- UC: UC-001
- AC: AC-001, AC-002, AC-009 (negative)

---

## SRS-002: Man hinh nhap va xac thuc OTP

- SRS ID: SRS-002
- Name: OTP Verification Screen
- Related BR: BR-003, BR-004, BR-007, BR-008, BR-009
- Related UC: UC-002, UC-003

### Preconditions
- OTP da duoc gui thanh cong.
- Man hinh OTP Request da hoan tat (UC-001).

### Functional Behavior
- Hien thi 6 o input OTP (hoac 1 text field 6 ky tu).
- Hien thi countdown resend (60 giay).
- Submit OTP: validate → kiem tra trang thai → vo hieu hoa → tao session → redirect.
- Cho phep resend sau 60 giay.

### UI / Interaction

| Area | Behavior | Validation | Error Message |
|---|---|---|---|
| OTP input | 6 o so hoac 1 field 6 ky tu, chi nhan so | Chinh xac 6 chu so | "Ma OTP gom 6 chu so" |
| Nut "Xac nhan" | Active sau khi nhap du 6 so | Disable khi dang xu ly | N/A |
| Countdown resend | Dem nguoc tu 60 → 0, sau do hien nut "Gui lai" | N/A | N/A |
| So lan con lai | Hien "Con X lan nhap" sau moi lan sai | N/A | N/A |
| Thong bao het han | Banner/toast khi OTP expired | N/A | "Ma OTP da het han. Vui long yeu cau ma moi." |
| Thong bao bi khoa | Full-screen hoac banner khi het so lan | N/A | "Ban da nhap sai qua nhieu lan. Vui long thu lai sau 15 phut." |

### Data Fields

| Field | Type | Required | Rule | Source | Notes |
|---|---|---|---|---|---|
| otp_code | String(6) | Yes | Chinh xac 6 chu so | User input | Chi chap nhan ky tu so |
| session_identifier | String | Internal | Gan voi yeu cau OTP goc | System | De xac thuc dung OTP |

### Business Rules
- RULE-002: OTP het han sau 5 phut.
- RULE-003: Sau 5 lan sai → khoa 15 phut.
- RULE-004: Resend chi duoc sau 60 giay.
- RULE-005: OTP bi vo hieu ngay khi dung thanh cong hoac sinh moi.
- RULE-007: Session sau OTP co TTL 8 gio.

### Error Handling

| Error Case | System Behavior | User Message |
|---|---|---|
| OTP sai, con lan nhap | Hien loi, giam dem so lan | "Ma OTP khong dung. Con X lan thu." |
| OTP sai, het lan nhap | Khoa request, hien countdown 15 phut | "Ban da nhap sai qua nhieu lan. Vui long thu lai sau 15 phut." |
| OTP het han | Vo hieu OTP, hien nut yeu cau ma moi | "Ma OTP da het han. Vui long yeu cau ma moi." |
| OTP da dung truoc do | Tu choi, hien loi | "Ma OTP nay da duoc su dung. Vui long yeu cau ma moi." |
| Resend truoc 60 giay | Nut disabled, hien countdown | N/A (UI prevent) |

### Trace
- BR: BR-003, BR-004, BR-007, BR-008, BR-009
- UC: UC-002, UC-003
- AC: AC-003 → AC-008, AC-010 → AC-013 (negative)
