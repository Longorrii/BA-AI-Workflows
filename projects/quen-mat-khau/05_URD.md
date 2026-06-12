# URD — USER REQUIREMENT DOCUMENT
## Feature: Quên Mật Khẩu (Forgot Password)

---

## URD-001: Khởi tạo yêu cầu đặt lại mật khẩu

### Function Overview
- Function ID: URD-001
- Function name: Yêu cầu đặt lại mật khẩu
- Business goal: Cho phép người dùng bắt đầu quy trình khôi phục mật khẩu mà không cần hỗ trợ CS
- Users: Người dùng cuối (unauthenticated)
- Related BR/UC: BR-001, BR-002, BR-004, BR-009 / UC-001

### User Need
- As a: Người dùng đã quên mật khẩu
- I want: Có thể nhập email hoặc SĐT của tôi để nhận hướng dẫn đặt lại mật khẩu
- So that: Tôi có thể lấy lại quyền truy cập tài khoản mà không cần liên hệ hỗ trợ

### Business Description
Người dùng truy cập màn hình "Quên mật khẩu" (từ trang đăng nhập), nhập thông tin định danh (email/SĐT). Hệ thống tiến hành kiểm tra rate limit và gửi OTP nếu tài khoản tồn tại. Luôn hiển thị thông báo chung để tránh account enumeration.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-004 | Tối đa 5 request/email-SĐT/ngày | Security Policy | UC-001 |
| RULE-008 | Thông báo gửi không chứa thông tin nhạy cảm | Security Policy | UC-001 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-001 | Vượt rate limit 5 lần/ngày | Thông báo "Bạn đã vượt giới hạn yêu cầu hôm nay. Vui lòng thử lại vào ngày mai." | UC-001 |
| EXC-002 | Email/SMS service không gửi được | Log lỗi nội bộ; vẫn trả thông báo chung cho user | UC-001 |
| EXC-T1 | Định dạng email/SĐT không hợp lệ | Báo lỗi inline, không submit | UC-001 |

### Acceptance Notes
- Thông báo trả về KHÔNG được tiết lộ tài khoản có tồn tại hay không
- Rate limit được enforce ở backend (không chỉ frontend)

---

## URD-002: Xác thực OTP

### Function Overview
- Function ID: URD-002
- Function name: Xác thực OTP
- Business goal: Xác minh danh tính người dùng trước khi cho phép đặt mật khẩu mới
- Users: Người dùng cuối (unauthenticated)
- Related BR/UC: BR-003, BR-005 / UC-002

### User Need
- As a: Người dùng đã nhận OTP
- I want: Nhập OTP để hệ thống xác minh tôi là chủ tài khoản
- So that: Tôi có thể tiến hành đặt mật khẩu mới một cách an toàn

### Business Description
Người dùng nhập OTP 6 chữ số nhận qua email/SMS. Hệ thống validate tính hợp lệ (đúng, còn hạn, chưa dùng, số lần thử chưa vượt giới hạn). Nếu thành công, hệ thống tạo reset token tạm thời và chuyển sang bước tiếp theo.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-001 | OTP expire sau 10 phút | Security Policy | UC-002 |
| RULE-002 | OTP chỉ dùng 1 lần | Security Policy | UC-002 |
| RULE-003 | Sai 5 lần → khóa OTP | Security Policy | UC-002 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-003 | OTP sai < 5 lần | Thông báo "OTP không đúng. Bạn còn N lần thử." | UC-002 |
| EXC-004 | OTP sai 5 lần | Thông báo "OTP đã bị khóa. Vui lòng yêu cầu OTP mới." | UC-002 |
| EXC-005 | OTP hết hạn (>10 phút) | Thông báo "OTP đã hết hạn. Vui lòng yêu cầu OTP mới." | UC-002 |
| EXC-006 | OTP đã được dùng | Thông báo "OTP không hợp lệ." | UC-002 |

### Acceptance Notes
- Số lần thử còn lại phải được hiển thị rõ ràng để UX tốt
- Reset token tạm thời phải expire cùng với session nhập mật khẩu

---

## URD-003: Gửi lại OTP

### Function Overview
- Function ID: URD-003
- Function name: Gửi lại OTP
- Business goal: Xử lý trường hợp người dùng không nhận được OTP
- Users: Người dùng cuối (unauthenticated)
- Related BR/UC: BR-010 / UC-003

### User Need
- As a: Người dùng không nhận được OTP
- I want: Yêu cầu gửi lại OTP mới
- So that: Tôi có thể tiếp tục quy trình mà không cần bắt đầu lại từ đầu

### Business Description
Nút "Gửi lại OTP" hiển thị trên màn hình nhập OTP. Nút bị disabled trong 60 giây sau mỗi lần gửi (cooldown). Tối đa 3 lần gửi lại trên mỗi phiên reset.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-009 | Cooldown 60 giây giữa các lần gửi lại | UX Policy | UC-003 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-007 | Trong thời gian cooldown 60s | Nút disable + hiển thị đếm ngược "Gửi lại sau Xs" | UC-003 |
| EXC-008 | Đã gửi lại 3 lần | Thông báo "Đã đạt giới hạn gửi lại. Vui lòng thử lại sau." | UC-003 |

### Acceptance Notes
- Gửi lại phải tạo OTP mới và hủy OTP cũ
- Số lần thử OTP phải reset về 0 sau khi gửi lại

---

## URD-004: Đặt mật khẩu mới

### Function Overview
- Function ID: URD-004
- Function name: Đặt mật khẩu mới
- Business goal: Cho phép người dùng đặt mật khẩu mới sau khi xác thực OTP thành công
- Users: Người dùng cuối (unauthenticated, có reset token hợp lệ)
- Related BR/UC: BR-006, BR-007, BR-008, BR-011, BR-012 / UC-004, UC-005

### User Need
- As a: Người dùng đã xác thực OTP thành công
- I want: Đặt mật khẩu mới đáp ứng yêu cầu bảo mật
- So that: Tôi có thể đăng nhập lại vào tài khoản của mình

### Business Description
Form nhập mật khẩu mới gồm 2 field: "Mật khẩu mới" và "Xác nhận mật khẩu". Frontend validate realtime theo password policy và confirm match. Backend validate lại toàn bộ, đồng thời kiểm tra không trùng mật khẩu cũ. Sau khi thành công: lưu mật khẩu mới, invalidate session cũ, gửi email xác nhận.

### Business Rules
| Rule ID | Description | Source | Related UC |
|---|---|---|---|
| RULE-005 | Password policy: min 8 ký tự, 1 uppercase, 1 lowercase, 1 digit, 1 special char | Security Policy | UC-004 |
| RULE-006 | Không trùng mật khẩu hiện tại | Security Policy | UC-004 |
| RULE-007 | Invalidate tất cả session/token cũ | Security Policy | UC-004 |
| RULE-010 | Reset token phải hợp lệ, HTTPS, signed | Security Policy | UC-004 |

### Exceptions
| Exception ID | Scenario | Expected Handling | Related UC |
|---|---|---|---|
| EXC-009 | Mật khẩu không đạt policy | Báo lỗi inline cho từng rule không đạt (realtime) | UC-004 |
| EXC-010 | Confirm password không khớp | Báo lỗi "Mật khẩu xác nhận không khớp" | UC-004 |
| EXC-011 | Mật khẩu mới trùng mật khẩu cũ | Báo lỗi "Mật khẩu mới phải khác mật khẩu hiện tại" | UC-004 |
| EXC-012 | Reset token hết hạn hoặc không hợp lệ | Thông báo "Phiên làm việc đã hết hạn. Vui lòng bắt đầu lại." + redirect về bước 1 | UC-004 |

### Acceptance Notes
- Indicator độ mạnh mật khẩu (strength meter) nên có ở UI (UX enhancement)
- Nút "Xem mật khẩu" (toggle visibility) phải có cho cả 2 field
- Email xác nhận phải được gửi trước khi hiển thị màn hình thành công
