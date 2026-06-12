# BUSINESS REQUIREMENTS
## Feature: Quên Mật Khẩu (Forgot Password)

| BR ID | Requirement | Rationale | Source | Priority | Status | Notes |
|---|---|---|---|---|---|---|
| BR-001 | Hệ thống phải cho phép người dùng khởi tạo quy trình đặt lại mật khẩu bằng cách nhập email hoặc số điện thoại đã đăng ký | Giảm phụ thuộc vào CS support; cải thiện UX | PO / Business | Must | Approved | |
| BR-002 | Hệ thống phải gửi OTP 6 chữ số hoặc magic link đến email/SĐT của người dùng trong vòng 60 giây kể từ khi yêu cầu | Đảm bảo tốc độ và trải nghiệm | PO / Business | Must | Approved | Fallback SMS nếu email thất bại |
| BR-003 | OTP/token đặt lại mật khẩu phải có hiệu lực tối đa 10 phút và chỉ dùng được 1 lần | Giảm nguy cơ bảo mật (replay attack, token hijack) | Security Policy | Must | Approved | |
| BR-004 | Hệ thống phải giới hạn số lần yêu cầu đặt lại mật khẩu: tối đa 5 lần/email-SĐT/ngày | Chống brute-force và spam | Security Policy | Must | Approved | |
| BR-005 | Hệ thống phải giới hạn số lần nhập OTP sai: tối đa 5 lần, sau đó khóa OTP hiện tại | Chống brute-force OTP | Security Policy | Must | Approved | |
| BR-006 | Mật khẩu mới phải đáp ứng password policy: tối thiểu 8 ký tự, có ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số, 1 ký tự đặc biệt | Đảm bảo độ mạnh của mật khẩu | Security Policy | Must | Approved | |
| BR-007 | Mật khẩu mới không được trùng với mật khẩu hiện tại | Buộc thay đổi thực sự | Security Policy | Must | Approved | |
| BR-008 | Sau khi đặt lại mật khẩu thành công, tất cả session đang hoạt động phải bị invalidate | Bảo mật tài khoản | Security Policy | Must | Approved | |
| BR-009 | Hệ thống phải trả về thông báo chung ("Nếu tài khoản tồn tại, bạn sẽ nhận được hướng dẫn") thay vì xác nhận sự tồn tại của account | Phòng chống account enumeration attack | Security Policy | Must | Approved | |
| BR-010 | Người dùng phải có thể yêu cầu gửi lại OTP sau 60 giây (cooldown) | UX: xử lý trường hợp không nhận được OTP | PO / UX | Should | Approved | Tối đa 3 lần gửi lại/request |
| BR-011 | Hệ thống phải ghi log mọi sự kiện đặt lại mật khẩu (request, success, failure) kèm timestamp và IP | Audit trail, hỗ trợ điều tra bảo mật | Security / Ops | Must | Approved | Không log nội dung OTP |
| BR-012 | Người dùng phải nhận được thông báo xác nhận qua email sau khi đặt lại mật khẩu thành công | Thông báo bảo mật, phát hiện truy cập trái phép | Security / UX | Must | Approved | |

## Business Rules
| Rule ID | Rule | Applies To | Source | Notes |
|---|---|---|---|---|
| RULE-001 | OTP hết hiệu lực sau 10 phút kể từ khi tạo, bất kể trạng thái | BR-003 | Security Policy | Server-side enforcement |
| RULE-002 | Mỗi OTP chỉ có thể sử dụng 1 lần duy nhất; sau khi dùng phải bị vô hiệu hóa ngay lập tức | BR-003 | Security Policy | |
| RULE-003 | Nếu nhập OTP sai 5 lần, OTP bị hủy và người dùng phải yêu cầu OTP mới | BR-005 | Security Policy | Hiển thị thông báo rõ ràng |
| RULE-004 | Giới hạn 5 request đặt lại/email-SĐT/ngày (tính theo calendar day, múi giờ UTC+7) | BR-004 | Security Policy | Reset lúc 00:00 +07 |
| RULE-005 | Password policy: min 8 ký tự, 1 uppercase, 1 lowercase, 1 digit, 1 special char (@#$%^&*!) | BR-006 | Security Policy | Validate cả frontend và backend |
| RULE-006 | Không cho phép đặt lại thành mật khẩu giống mật khẩu hiện tại (so sánh hash) | BR-007 | Security Policy | |
| RULE-007 | Sau reset thành công: invalidate tất cả JWT/session token, revoke refresh token | BR-008 | Security Policy | |
| RULE-008 | Thông báo gửi email/SMS phải không chứa thông tin nhạy cảm ngoài OTP/link | BR-011 | Security Policy | |
| RULE-009 | Cooldown 60 giây trước khi cho phép yêu cầu gửi lại OTP | BR-010 | UX Policy | Enforce cả frontend và backend |
| RULE-010 | Link magic link (nếu dùng) phải là HTTPS, signed token (JWT/HMAC), expire 10 phút | BR-003 | Security Policy | |

## Scope Notes
- In:
  - Luồng người dùng tự đặt lại mật khẩu (unauthenticated)
  - Gửi OTP qua email (primary) và SMS (secondary, nếu có SĐT)
  - Validate OTP, validate mật khẩu mới
  - Thông báo kết quả (success/fail)
  - Security controls (rate limiting, audit log, session invalidation)
- Out:
  - Đổi mật khẩu khi đang đăng nhập (Change Password — scope riêng)
  - Social login / OAuth reset
  - Admin force-reset tài khoản người dùng
  - Unlock tài khoản bị khóa vì lý do khác (bị ban, fraud)
