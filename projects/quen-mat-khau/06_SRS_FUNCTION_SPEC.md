# SRS FUNCTION SPEC
## Feature: Quên Mật Khẩu (Forgot Password)

---

## SRS-001: Màn hình Nhập Email/SĐT (Request Reset)

### Function
- SRS ID: SRS-001
- Name: Request Password Reset
- Related BR: BR-001, BR-002, BR-004, BR-009
- Related UC: UC-001

### Preconditions
- Người dùng chưa đăng nhập
- Trang đăng nhập đang hiển thị
- Hệ thống email/SMS đang hoạt động

### Functional Behavior
- Hiển thị form với một input field: Email hoặc Số điện thoại
- Khi submit:
  1. Frontend validate định dạng (email regex hoặc phone pattern)
  2. Gọi API: `POST /api/auth/forgot-password` với `{ identifier: string }`
  3. Backend kiểm tra rate limit (5 lần/email-SĐT/ngày)
  4. Backend lookup tài khoản (silent nếu không tìm thấy)
  5. Nếu tồn tại: tạo OTP, gửi qua email/SMS
  6. Luôn trả về HTTP 200 với thông báo chung (bất kể tài khoản có tồn tại hay không)
- Sau khi submit thành công: chuyển sang màn hình Nhập OTP (SRS-002)

### UI / Interaction
| Area | Behavior | Validation | Error Message |
|---|---|---|---|
| Input: Email/SĐT | Text input, placeholder "Nhập email hoặc số điện thoại" | Required; Email format hoặc phone format (10–11 chữ số VN) | "Vui lòng nhập email hoặc số điện thoại hợp lệ" |
| Button: Gửi yêu cầu | Submit form; Loading state khi đang xử lý; Disabled trong loading | — | — |
| Thông báo chung | Banner/toast sau submit thành công | — | "Nếu tài khoản tồn tại, bạn sẽ nhận được hướng dẫn trong vài phút." |
| Link: Quay lại đăng nhập | Navigate về trang login | — | — |
| Rate limit error | Banner lỗi inline | — | "Bạn đã gửi quá nhiều yêu cầu hôm nay. Vui lòng thử lại vào ngày mai." |

### Data Fields
| Field | Type | Required | Rule | Source | Notes |
|---|---|---|---|---|---|
| identifier | string | Yes | Email format hoặc E.164 phone (VN: 10–11 digits) | User input | Trim whitespace trước khi validate |

### Business Rules
- RULE-004: Max 5 request/email-SĐT/ngày (reset lúc 00:00 +07)
- RULE-008: Response body không chứa thông tin về sự tồn tại tài khoản
- RULE-009 (partial): Backend phải enforce rate limit, không chỉ dựa vào frontend

### Error Handling
| Error Case | System Behavior | User Message |
|---|---|---|
| Định dạng không hợp lệ | Validate inline, block submit | "Vui lòng nhập email hoặc số điện thoại hợp lệ" |
| Rate limit exceeded | HTTP 429; hiển thị thông báo lỗi | "Bạn đã gửi quá nhiều yêu cầu hôm nay. Vui lòng thử lại vào ngày mai." |
| Server error | HTTP 500; log lỗi; trả thông báo chung cho user | "Đã xảy ra lỗi. Vui lòng thử lại sau." |
| Email/SMS send failure | Log lỗi nội bộ; vẫn trả HTTP 200 với thông báo chung | (Không expose lỗi) |

### Trace
- BR: BR-001, BR-002, BR-004, BR-009
- UC: UC-001
- AC: AC-001, AC-002, AC-003, AC-011, AC-012

---

## SRS-002: Màn hình Nhập OTP

### Function
- SRS ID: SRS-002
- Name: OTP Verification
- Related BR: BR-003, BR-005, BR-010
- Related UC: UC-002, UC-003

### Preconditions
- SRS-001 đã hoàn thành thành công
- OTP đã được tạo và gửi
- OTP chưa expire và chưa bị khóa

### Functional Behavior
- Hiển thị form 6 ô nhập OTP (hoặc 1 input 6 chữ số)
- Hiển thị thông tin "OTP đã được gửi đến [email/SĐT ẩn một phần]"
- Đồng hồ đếm ngược 10 phút (thời gian còn lại của OTP)
- Nút "Gửi lại OTP": disabled trong 60s đầu, sau đó enable; tối đa 3 lần
- Khi submit OTP:
  1. Gọi API: `POST /api/auth/verify-otp` với `{ otp: string, session_token: string }`
  2. Backend validate OTP
  3. Nếu hợp lệ: trả về `reset_token` tạm thời và chuyển sang SRS-003
  4. Nếu không hợp lệ: trả về số lần thử còn lại

### UI / Interaction
| Area | Behavior | Validation | Error Message |
|---|---|---|---|
| OTP Input | 6 ô input riêng biệt hoặc 1 input số; auto-focus next; hỗ trợ paste | 6 chữ số | "Vui lòng nhập đủ 6 chữ số OTP" |
| Countdown 10 phút | Timer đếm ngược; khi hết → hiển thị "OTP đã hết hạn" | — | "OTP đã hết hạn. Vui lòng yêu cầu mã mới." |
| Gửi lại OTP button | Disabled + countdown 60s; enable sau 60s | Max 3 lần | "Gửi lại OTP (Xs)" / "Gửi lại OTP" |
| Số lần thử còn lại | Hiển thị sau khi nhập sai | — | "OTP không đúng. Bạn còn N lần thử." |

### Data Fields
| Field | Type | Required | Rule | Source | Notes |
|---|---|---|---|---|---|
| otp | string (6 digits) | Yes | Chỉ chấp nhận numeric 6 ký tự | User input | |
| session_token | string | Yes | Server-issued từ bước SRS-001 | System | Gửi qua header hoặc cookie |

### Business Rules
- RULE-001: OTP expire sau 10 phút
- RULE-002: OTP chỉ dùng 1 lần
- RULE-003: Sai 5 lần → OTP bị hủy
- RULE-009: Cooldown 60s giữa các lần gửi lại

### Error Handling
| Error Case | System Behavior | User Message |
|---|---|---|
| OTP sai (< 5 lần) | Trả remaining_attempts | "OTP không đúng. Bạn còn N lần thử." |
| OTP sai 5 lần | OTP bị vô hiệu hóa; HTTP 429 | "OTP đã bị khóa. Vui lòng yêu cầu mã mới." |
| OTP hết hạn | HTTP 410 Gone | "OTP đã hết hạn. Vui lòng yêu cầu mã mới." |
| OTP đã dùng | HTTP 410 Gone | "OTP không hợp lệ." |
| Gửi lại quá giới hạn | HTTP 429 | "Đã đạt giới hạn gửi lại. Vui lòng thử lại sau." |

### Trace
- BR: BR-003, BR-005, BR-010
- UC: UC-002, UC-003
- AC: AC-004, AC-005, AC-006, AC-007, AC-008

---

## SRS-003: Màn hình Đặt Mật Khẩu Mới

### Function
- SRS ID: SRS-003
- Name: Set New Password
- Related BR: BR-006, BR-007, BR-008, BR-011, BR-012
- Related UC: UC-004, UC-005

### Preconditions
- SRS-002 hoàn thành thành công
- Reset token tạm thời còn hiệu lực
- Người dùng chưa đăng nhập

### Functional Behavior
- Hiển thị form 2 field: "Mật khẩu mới" và "Xác nhận mật khẩu mới"
- Validate realtime phía frontend theo password policy
- Strength indicator (Yếu / Trung bình / Mạnh)
- Toggle hiển thị/ẩn mật khẩu cho cả 2 field
- Khi submit:
  1. Gọi API: `POST /api/auth/reset-password` với `{ reset_token, new_password, confirm_password }`
  2. Backend validate: policy, không trùng mật khẩu cũ, token hợp lệ và còn hạn
  3. Hash mật khẩu mới (bcrypt, cost ≥ 12)
  4. Cập nhật DB
  5. Invalidate tất cả active sessions/JWT/refresh token
  6. Gửi email xác nhận thay đổi mật khẩu
  7. Trả về success → chuyển sang màn hình SRS-004

### UI / Interaction
| Area | Behavior | Validation | Error Message |
|---|---|---|---|
| Input: Mật khẩu mới | Password type; toggle show/hide; realtime validation | Min 8 ký tự, 1 uppercase, 1 lowercase, 1 digit, 1 special | Checklist realtime cho từng rule |
| Input: Xác nhận mật khẩu | Password type; toggle show/hide; validate match | Phải khớp với mật khẩu mới | "Mật khẩu xác nhận không khớp" |
| Strength indicator | Bar đổi màu: đỏ/vàng/xanh | — | — |
| Button: Đặt mật khẩu | Submit; loading state; disabled khi form chưa hợp lệ | — | — |

### Data Fields
| Field | Type | Required | Rule | Source | Notes |
|---|---|---|---|---|---|
| reset_token | string | Yes | JWT/HMAC, expire 10 phút | System (từ SRS-002) | Gửi qua Authorization header |
| new_password | string | Yes | RULE-005, RULE-006 | User input | Không log giá trị |
| confirm_password | string | Yes | Phải khớp new_password | User input | Không log giá trị |

### Business Rules
- RULE-005: Password policy (min 8, uppercase, lowercase, digit, special)
- RULE-006: Không trùng mật khẩu hiện tại (hash compare)
- RULE-007: Invalidate tất cả session sau khi thành công
- RULE-010: Reset token phải là HTTPS, signed, expire 10 phút

### Error Handling
| Error Case | System Behavior | User Message |
|---|---|---|
| Password policy không đạt | Inline checklist (realtime FE + BE confirm) | Checklist item màu đỏ cho rule vi phạm |
| Confirm không khớp | Inline error | "Mật khẩu xác nhận không khớp" |
| Trùng mật khẩu cũ | HTTP 422 | "Mật khẩu mới phải khác mật khẩu hiện tại" |
| Reset token hết hạn | HTTP 401 | "Phiên làm việc đã hết hạn. Vui lòng bắt đầu lại." |
| Reset token không hợp lệ | HTTP 401 | "Phiên làm việc không hợp lệ. Vui lòng bắt đầu lại." |
| Server error | HTTP 500; log | "Đã xảy ra lỗi. Vui lòng thử lại sau." |

### Trace
- BR: BR-006, BR-007, BR-008, BR-011, BR-012
- UC: UC-004, UC-005
- AC: AC-009, AC-010, AC-013, AC-014, AC-015

---

## SRS-004: Màn hình Xác nhận Thành công

### Function
- SRS ID: SRS-004
- Name: Password Reset Success
- Related BR: BR-001, BR-012
- Related UC: UC-005

### Preconditions
- SRS-003 hoàn thành thành công

### Functional Behavior
- Hiển thị thông báo thành công
- Nút "Đăng nhập ngay" → navigate về trang đăng nhập
- (Optional) Auto-redirect sau 5 giây

### UI / Interaction
| Area | Behavior | Validation | Error Message |
|---|---|---|---|
| Success message | "Mật khẩu của bạn đã được đặt lại thành công!" | — | — |
| Button: Đăng nhập ngay | Navigate về /login | — | — |
| Auto-redirect | Đếm ngược 5s rồi auto-redirect về /login | — | — |

### Data Fields
_Không có data input_

### Business Rules
_Không có rule nghiệp vụ cụ thể ở bước này_

### Error Handling
_Không áp dụng_

### Trace
- BR: BR-001, BR-012
- UC: UC-005
- AC: AC-016
