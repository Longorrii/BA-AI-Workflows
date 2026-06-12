# BA INTAKE

## Project
- Project name: Authentication Module
- Module/feature: Quên Mật Khẩu (Forgot Password)
- Request date: 2026-05-29
- Requester: Product Owner
- BA owner: BA-AI-Workflows

## Business Context
- Problem statement: Người dùng không thể tự khôi phục tài khoản khi quên mật khẩu, phải liên hệ bộ phận hỗ trợ → tăng chi phí vận hành và giảm trải nghiệm người dùng.
- Business goal: Cho phép người dùng tự đặt lại mật khẩu một cách an toàn và nhanh chóng thông qua email/số điện thoại đã đăng ký, không cần can thiệp thủ công từ hỗ trợ.
- Current process: Người dùng gửi ticket hỗ trợ → CS reset mật khẩu thủ công → gửi thông báo lại cho người dùng (thời gian trung bình 2–4 giờ).
- Target process: Người dùng tự reset mật khẩu qua OTP/link trong vòng dưới 5 phút, không cần hỗ trợ con người.

## Scope
- In scope:
  - Màn hình "Quên mật khẩu" (nhập email hoặc số điện thoại)
  - Gửi OTP/magic link qua email hoặc SMS
  - Màn hình xác thực OTP
  - Màn hình đặt lại mật khẩu mới
  - Validate mật khẩu mới (độ phức tạp, không trùng mật khẩu cũ)
  - Thông báo thành công / thất bại
  - Rate limiting & bảo mật chống brute-force
- Out of scope:
  - Tính năng đổi mật khẩu khi đang đăng nhập (Change Password)
  - Đăng nhập bằng Social (Google, Facebook)
  - Quản lý tài khoản của admin
- Dependencies:
  - Email service (SMTP / SendGrid)
  - SMS gateway (Twilio / local provider)
  - Auth service / User database
  - Token/OTP service
- Constraints:
  - OTP có hiệu lực tối đa 10 phút
  - Mỗi email/SĐT chỉ được gửi tối đa 5 lần/ngày
  - Link reset password chỉ dùng được 1 lần

## Stakeholders
| Name/Role | Responsibility | Decision Power | Notes |
|---|---|---|---|
| Product Owner | Xác nhận scope, priority | High | Người yêu cầu chính |
| BA | Phân tích, tài liệu hóa | Medium | |
| Dev Team (Backend) | Implement API, logic bảo mật | Medium | |
| Dev Team (Frontend) | Implement UI/UX | Medium | |
| QA Team | Viết test cases, kiểm thử | Medium | |
| Security Team | Review bảo mật (rate limiting, token) | High | Cần sign-off trước release |

## Source Documents
| Source | Type | Owner | Link/Location | Notes |
|---|---|---|---|---|
| Authentication Module Spec v1.2 | Functional spec | Tech Lead | /docs/auth-spec.md | Có flow đăng nhập, chưa có forgot password |
| UX Wireframes | Design mockup | UX Designer | /design/forgot-pw-wireframes | Draft |
| Security Policy | Policy doc | Security Team | /docs/security-policy.md | Rate limiting, token TTL |

## Initial Questions
- OQ-001: Hệ thống hỗ trợ reset qua cả email lẫn SMS hay chỉ email?
- OQ-002: Nếu email/SĐT không tồn tại trong hệ thống, có hiển thị thông báo cụ thể không (account enumeration risk)?
- OQ-003: Mật khẩu mới có cần khác mật khẩu cũ không? Bao nhiêu mật khẩu gần nhất?
- OQ-004: Sau khi reset thành công, có tự động đăng nhập vào không hay phải đăng nhập lại?
- OQ-005: Có cần invalidate tất cả các session hiện tại sau khi reset mật khẩu không?
- OQ-006: Flow xử lý như thế nào khi email/SMS không được gửi đến (bounce/fail)?

## Assumptions
- ASM-001: Hệ thống đã có email service và SMS gateway hoạt động.
- ASM-002: User identifier chính là email; số điện thoại là phương thức phụ (nếu user đã đăng ký SĐT).
- ASM-003: OTP gồm 6 chữ số, có hiệu lực 10 phút.
- ASM-004: Mật khẩu mới phải khác mật khẩu hiện tại và đáp ứng policy tối thiểu (8 ký tự, có chữ hoa, chữ thường, số, ký tự đặc biệt).
- ASM-005: Sau khi reset thành công, tất cả session cũ bị invalidate và người dùng phải đăng nhập lại.

## Risks
- RSK-001: Account enumeration — nếu hệ thống thông báo rõ "email không tồn tại", kẻ tấn công có thể liệt kê tài khoản hợp lệ. → Mitigate: Trả về thông báo chung "Nếu email tồn tại, bạn sẽ nhận được hướng dẫn".
- RSK-002: Brute-force OTP — cần rate limiting và lockout policy.
- RSK-003: Link/OTP bị chặn bởi spam filter → cần fallback hoặc tùy chọn gửi lại.
- RSK-004: Người dùng không nhận được OTP do lỗi SMS gateway → cần retry mechanism.

## Intake Readiness
- Ready for requirement analysis: Yes
- Reason: Business context rõ ràng, scope đã xác định, assumptions hợp lý. Một số open questions cần xác nhận nhưng không block việc bắt đầu phân tích requirement.
