# ACCEPTANCE CRITERIA — OTP Login

## Happy Path Cases

| AC ID | Related SRS | Type | Given | When | Then | Priority | Notes |
|---|---|---|---|---|---|---|---|
| AC-001 | SRS-001 | Happy path | Nguoi dung chua dang nhap, o man hinh OTP Request | Nhap email hop le da ton tai trong he thong va bam "Gui ma OTP" | He thong gui OTP 6 so den email, hien man hinh nhap OTP voi countdown 60 giay | Must | |
| AC-002 | SRS-001 | Happy path | Nguoi dung chua dang nhap, o man hinh OTP Request | Nhap so dien thoai hop le da ton tai trong he thong va bam "Gui ma OTP" | He thong gui OTP 6 so qua SMS, hien man hinh nhap OTP voi countdown 60 giay | Must | Neu ho tro SMS |
| AC-003 | SRS-002 | Happy path | Nguoi dung o man hinh nhap OTP, OTP chua het han | Nhap dung OTP 6 so va bam "Xac nhan" | He thong vo hieu OTP, tao session, chuyen nguoi dung den trang chu | Must | |
| AC-004 | SRS-002 | Happy path | Session vua duoc tao sau OTP login | Nguoi dung dang o trang chu | Session ton tai trong 8 gio ke tu thoi diem login | Must | |
| AC-005 | SRS-002 | Happy path | OTP countdown het (60 giay), nut "Gui lai" hien | Nguoi dung bam "Gui lai OTP" | He thong gui OTP moi, vo hieu OTP cu, reset countdown 60 giay | Must | |

## Negative Cases

| AC ID | Related SRS | Scenario | Expected Result |
|---|---|---|---|
| AC-009 | SRS-001 | Nhap email/SDT khong ton tai trong he thong | Hien thong bao generic: "Neu thong tin nay hop le, ban se nhan duoc ma OTP" — khong tiet lo user ton tai hay khong |
| AC-010 | SRS-001 | Nhap sai format (email thieu @, SDT duoi 10 chu so) | Hien loi inline, khong goi API: "Vui long nhap email hoac so dien thoai hop le" |
| AC-011 | SRS-002 | Nhap OTP sai lan 1 (con 4 lan) | Hien loi: "Ma OTP khong dung. Con 4 lan thu." OTP van con hieu luc |
| AC-012 | SRS-002 | Nhap OTP sai du 5 lan lien tiep | He thong khoa OTP request trong 15 phut. Hien thong bao: "Ban da nhap sai qua nhieu lan. Vui long thu lai sau 15 phut." |
| AC-013 | SRS-002 | Nhap OTP sau khi het 5 phut | He thong tra loi OTP het han. Hien thong bao va nut "Yeu cau ma moi". OTP bi vo hieu. |
| AC-014 | SRS-002 | Su dung lai OTP da dung thanh cong truoc do | He thong tu choi. Hien loi: "Ma OTP nay da duoc su dung. Vui long yeu cau ma moi." |
| AC-015 | SRS-002 | Bam "Gui lai OTP" truoc khi countdown 60 giay ket thuc | Nut "Gui lai" bi disabled, hien countdown. Khong gui OTP moi. |
| AC-016 | SRS-002 | OTP moi duoc gui → thu nhap OTP cu | He thong tu choi OTP cu (da bi vo hieu hoa). Hien loi OTP khong hop le. |
| AC-017 | SRS-001 | Email/SMS service bi timeout khi gui OTP | Hien loi: "Khong gui duoc ma OTP. Vui long thu lai sau." Khong de loi crash. |
