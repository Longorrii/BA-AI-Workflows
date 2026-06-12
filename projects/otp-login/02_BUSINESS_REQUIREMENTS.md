# BUSINESS REQUIREMENTS — OTP Login

## Business Requirements

| BR ID | Requirement | Rationale | Source | Priority | Status | Notes |
|---|---|---|---|---|---|---|
| BR-001 | He thong phai cho phep nguoi dung yeu cau OTP bang email hoac so dien thoai da dang ky | Giam ma sat dang nhap, tang UX | PO Request | Must | Draft | Kenh uu tien chua xac dinh (OQ-001) |
| BR-002 | He thong phai sinh OTP ngau nhien 6 chu so va gui den kenh da chon | Bao mat, ngan brute-force | Security | Must | Draft | |
| BR-003 | OTP phai co thoi gian hieu luc gioi han (mac dinh gia su 5 phut) | Bao mat — tranh replay attack | Security | Must | Draft | Thoi gian chinh xac cho OQ-002 |
| BR-004 | He thong phai gioi han so lan nhap OTP sai (mac dinh gia su 5 lan) | Ngan brute-force | Security | Must | Draft | So lan chinh xac cho OQ-003 |
| BR-005 | Nguoi dung phai co the yeu cau gui lai OTP sau khi het thoi gian cho (mac dinh gia su 60 giay) | UX — tranh bi ket | UX | Should | Draft | Thoi gian va so lan resend cho OQ-004 |
| BR-006 | Neu email/SDT khong ton tai trong he thong, hien thi thong bao loi ro rang ma khong tiet lo thong tin | Bao mat — tranh user enumeration | Security | Must | Draft | Noi dung thong bao cho OQ-005 |
| BR-007 | Sau khi OTP hop le, he thong phai tao session va chuyen nguoi dung vao trang chu | Business core flow | PO | Must | Draft | Thoi gian session cho OQ-006 |
| BR-008 | Moi OTP chi duoc dung mot lan (single-use) | Bao mat | Security | Must | Draft | |
| BR-009 | OTP cu phai bi vo hieu hoa khi nguoi dung yeu cau OTP moi | Ngan nhieu OTP song song | Security | Must | Draft | |

## Business Rules

| Rule ID | Rule | Applies To | Source | Notes |
|---|---|---|---|---|
| RULE-001 | OTP gom dung 6 chu so (0–9), sinh ngau nhien, khong co tien to co dinh | OTP generation | Security | |
| RULE-002 | OTP het han sau 5 phut (pending OQ-002) ke tu thoi diem sinh | OTP expiry | Security | Gia su mac dinh |
| RULE-003 | Sau 5 lan nhap sai (pending OQ-003), tai khoan bi lock request OTP trong 15 phut | Rate limiting | Security | |
| RULE-004 | Chi duoc resend OTP sau 60 giay (pending OQ-004) ke tu lan gui truoc | Resend throttle | UX + Security | |
| RULE-005 | OTP bi vo hieu hoa ngay khi: (a) dung thanh cong, (b) het han, (c) co OTP moi duoc sinh | OTP invalidation | Security | |
| RULE-006 | Thong bao loi khi email/SDT khong ton tai: "Neu thong tin nay hop le, ban se nhan duoc ma OTP" (generic message) | Error messaging | Security | Ngan user enumeration |
| RULE-007 | Session sau OTP login co TTL 8 gio (pending OQ-006) | Session management | Security | |

## Scope Notes
- In: OTP request, OTP delivery (email/SMS), OTP validation, session creation, rate limiting, resend flow.
- Out: Dang ky, doi mat khau, OAuth, quan ly thiet bi trusted, quan tri OTP config tren UI.
