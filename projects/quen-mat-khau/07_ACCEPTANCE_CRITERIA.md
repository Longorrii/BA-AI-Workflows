# ACCEPTANCE CRITERIA
## Feature: Quên Mật Khẩu (Forgot Password)

| AC ID | Related SRS | Type | Given | When | Then | Priority | Notes |
|---|---|---|---|---|---|---|---|
| AC-001 | SRS-001 | Happy path | Người dùng truy cập màn hình "Quên mật khẩu" | Người dùng nhập email hợp lệ đã đăng ký và nhấn "Gửi yêu cầu" | Hệ thống hiển thị thông báo chung "Nếu tài khoản tồn tại, bạn sẽ nhận được hướng dẫn trong vài phút" và chuyển sang màn hình nhập OTP | Must | |
| AC-002 | SRS-001 | Happy path | Người dùng truy cập màn hình "Quên mật khẩu" | Người dùng nhập số điện thoại hợp lệ đã đăng ký và nhấn "Gửi yêu cầu" | OTP được gửi qua SMS; hệ thống hiển thị thông báo chung | Must | |
| AC-003 | SRS-001 | Happy path | Người dùng nhập email/SĐT KHÔNG tồn tại trong hệ thống | Người dùng submit form | Hệ thống vẫn hiển thị CÙNG thông báo chung (không tiết lộ account không tồn tại) | Must | Anti-enumeration |
| AC-004 | SRS-002 | Happy path | OTP đã được gửi, còn hiệu lực | Người dùng nhập đúng OTP 6 chữ số và submit | Hệ thống xác thực thành công; chuyển sang màn hình đặt mật khẩu mới | Must | |
| AC-005 | SRS-002 | Negative | OTP đã được gửi | Người dùng nhập sai OTP (lần 1–4) | Hệ thống hiển thị thông báo "OTP không đúng. Bạn còn N lần thử." | Must | |
| AC-006 | SRS-002 | Negative | OTP đã được gửi | Người dùng nhập sai OTP 5 lần liên tiếp | Hệ thống hủy OTP; hiển thị "OTP đã bị khóa. Vui lòng yêu cầu mã mới." | Must | |
| AC-007 | SRS-002 | Negative | OTP đã được gửi hơn 10 phút trước | Người dùng nhập OTP | Hệ thống từ chối; hiển thị "OTP đã hết hạn. Vui lòng yêu cầu mã mới." | Must | |
| AC-008 | SRS-002 | Happy path | OTP chưa hết hạn cooldown 60s | Người dùng nhấn "Gửi lại OTP" | Nút "Gửi lại OTP" bị disabled; hiển thị đồng hồ đếm ngược "Gửi lại sau Xs" | Must | |
| AC-009 | SRS-003 | Happy path | Người dùng đã xác thực OTP thành công | Người dùng nhập mật khẩu mới đạt policy và confirm khớp, rồi submit | Hệ thống cập nhật mật khẩu; invalidate tất cả session cũ; chuyển sang màn hình thành công | Must | |
| AC-010 | SRS-003 | Negative | Màn hình đặt mật khẩu mới đang hiển thị | Người dùng nhập mật khẩu mới giống mật khẩu hiện tại | Hệ thống từ chối; hiển thị "Mật khẩu mới phải khác mật khẩu hiện tại" | Must | |
| AC-011 | SRS-001 | Negative | Người dùng đã gửi 5 request đặt lại trong ngày | Người dùng thử gửi request thứ 6 | Hệ thống từ chối; hiển thị "Bạn đã gửi quá nhiều yêu cầu hôm nay. Vui lòng thử lại vào ngày mai." | Must | |
| AC-012 | SRS-001 | Negative | Màn hình nhập email/SĐT đang hiển thị | Người dùng nhập sai định dạng (ví dụ: "abc@", "0123") | Frontend báo lỗi inline; không submit form | Must | |
| AC-013 | SRS-003 | Negative | Màn hình đặt mật khẩu mới | Người dùng nhập mật khẩu mới không đạt policy (ví dụ: không có ký tự đặc biệt) | Frontend hiển thị checklist realtime, chỉ rõ rule nào chưa đạt; nút submit bị disabled | Must | |
| AC-014 | SRS-003 | Negative | Màn hình đặt mật khẩu mới | Người dùng nhập confirm password không khớp với mật khẩu mới | Frontend báo lỗi inline "Mật khẩu xác nhận không khớp" | Must | |
| AC-015 | SRS-003 | Negative | Reset token đã hết hạn (quá 10 phút sau bước OTP) | Người dùng submit đặt mật khẩu mới | Hệ thống từ chối; hiển thị "Phiên làm việc đã hết hạn. Vui lòng bắt đầu lại." | Must | |
| AC-016 | SRS-004 | Happy path | Đặt mật khẩu thành công | Hệ thống hiển thị màn hình thành công | Có thông báo thành công và nút "Đăng nhập ngay"; nhấn nút chuyển về trang đăng nhập | Must | |
| AC-017 | SRS-003 | Happy path | Đặt mật khẩu thành công | Hệ thống cập nhật mật khẩu | Email xác nhận thay đổi mật khẩu được gửi đến email đã đăng ký | Must | |
| AC-018 | SRS-003 | Security | Đặt mật khẩu thành công | Hệ thống invalidate session | Người dùng đăng nhập bằng session cũ (token cũ) nhận phản hồi 401 Unauthorized | Must | Session invalidation |
| AC-019 | SRS-002 | Happy path | OTP đã được gửi lần đầu, cooldown qua, < 3 lần gửi lại | Người dùng nhấn "Gửi lại OTP" | OTP mới được tạo và gửi; OTP cũ bị hủy; số lần thử OTP reset về 0 | Must | |
| AC-020 | SRS-001 | Security | Kẻ tấn công thử brute-force qua API (bypass frontend) | Gửi hơn 5 request/ngày cho cùng email qua API trực tiếp | Backend trả về HTTP 429; không tạo OTP | Must | Backend enforcement |

## Negative Cases
| AC ID | Related SRS | Scenario | Expected Result |
|---|---|---|---|
| AC-N001 | SRS-001 | Gửi request với email chứa ký tự đặc biệt nguy hiểm (SQL injection, XSS) | Backend sanitize và từ chối; không có lỗi server |
| AC-N002 | SRS-002 | Sử dụng lại OTP đã dùng thành công | Hệ thống từ chối; thông báo "OTP không hợp lệ" |
| AC-N003 | SRS-003 | Submit request đặt mật khẩu với reset_token giả mạo | Backend từ chối HTTP 401; không thay đổi mật khẩu |
| AC-N004 | SRS-003 | Submit reset với mật khẩu mới chỉ có chữ thường (không đủ độ phức tạp) | Backend reject HTTP 422 dù bypass frontend validation |
| AC-N005 | SRS-002 | OTP bị intercept và sử dụng sau khi người dùng đã dùng thành công | Hệ thống từ chối; OTP đã được đánh dấu là đã dùng |
