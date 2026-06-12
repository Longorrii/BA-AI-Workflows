# BUSINESS FLOW
## Feature: Quên Mật Khẩu (Forgot Password)

## Flow Summary
- Module: Authentication
- Related UC: UC-001, UC-002, UC-003, UC-004, UC-005
- Goal: Mô tả luồng nghiệp vụ end-to-end từ khi người dùng yêu cầu đặt lại mật khẩu đến khi hoàn thành.

## Steps

| Step | Actor/System | Action | Decision/Rule | Output | Related UC |
|---|---|---|---|---|---|
| 1 | Người dùng | Nhấn "Quên mật khẩu" trên màn hình đăng nhập | — | Chuyển đến màn hình Forgot Password | UC-001 |
| 2 | Người dùng | Nhập email hoặc số điện thoại | — | Dữ liệu đầu vào sẵn sàng submit | UC-001 |
| 3 | Hệ thống (Frontend) | Validate định dạng email/SĐT | Hợp lệ → tiếp tục; Không hợp lệ → báo lỗi inline | Lỗi inline hoặc submit request | UC-001 |
| 4 | Hệ thống (Backend) | Kiểm tra rate limit (≤5 lần/ngày) | Vượt giới hạn → từ chối; Còn hạn → tiếp tục | Thông báo lỗi hoặc tiến hành gửi | UC-001 |
| 5 | Hệ thống (Backend) | Tìm kiếm tài khoản theo email/SĐT | Tồn tại → tạo OTP; Không tồn tại → vẫn trả thông báo chung | OTP hoặc silent (không expose thông tin) | UC-001 |
| 6 | Hệ thống (Email/SMS Service) | Gửi OTP 6 chữ số đến email/SĐT | Thành công → tiếp tục; Thất bại → log, vẫn trả thông báo chung | OTP được gửi | UC-001 |
| 7 | Hệ thống | Hiển thị thông báo chung + màn hình nhập OTP | — | Người dùng thấy màn hình nhập OTP | UC-001 |
| 8 | Người dùng | Nhập OTP 6 chữ số | — | Dữ liệu OTP sẵn sàng | UC-002 |
| 9 | Hệ thống (Backend) | Validate OTP: đúng, còn hạn, chưa dùng, số lần thử | Hợp lệ → tiếp tục; Sai <5 lần → thông báo còn N lần; Sai 5 lần → hủy OTP; Hết hạn → thông báo | Reset token tạm thời hoặc thông báo lỗi | UC-002 |
| 10 | Người dùng | (Nếu cần) Nhấn "Gửi lại OTP" sau 60s cooldown | Cooldown xong, chưa quá 3 lần → gửi lại; Trong cooldown hoặc quá 3 lần → disable | OTP mới hoặc thông báo giới hạn | UC-003 |
| 11 | Hệ thống | Hiển thị màn hình đặt mật khẩu mới (sau OTP hợp lệ) | — | Form đặt mật khẩu mới | UC-004 |
| 12 | Người dùng | Nhập mật khẩu mới + xác nhận mật khẩu | — | Dữ liệu sẵn sàng submit | UC-004 |
| 13 | Hệ thống (Frontend) | Validate realtime: password policy, confirm match | Không đạt → báo lỗi inline; Đạt → enable submit | Lỗi inline hoặc submit | UC-004 |
| 14 | Hệ thống (Backend) | Validate: policy, không trùng mật khẩu cũ, token hợp lệ | Hợp lệ → tiếp tục; Không hợp lệ → thông báo lỗi tương ứng | Mật khẩu mới được xử lý hoặc lỗi | UC-004 |
| 15 | Hệ thống (Backend) | Hash & lưu mật khẩu mới; Invalidate session cũ | — | Mật khẩu cập nhật; Session bị xóa | UC-004 |
| 16 | Hệ thống (Email Service) | Gửi email xác nhận thay đổi mật khẩu thành công | — | Email xác nhận được gửi | UC-004 |
| 17 | Hệ thống | Hiển thị màn hình thành công + nút "Đăng nhập ngay" | — | Màn hình Success | UC-005 |
| 18 | Người dùng | Nhấn "Đăng nhập ngay" | — | Chuyển về màn hình đăng nhập | UC-005 |

## Mermaid Flow

```mermaid
flowchart TD
    A["Màn hình Đăng nhập"] -->|Nhấn 'Quên mật khẩu'| B["Màn hình nhập Email/SĐT"]
    B --> C{"Validate\nđịnh dạng?"}
    C -->|Không hợp lệ| B
    C -->|Hợp lệ| D{"Kiểm tra\nrate limit?"}
    D -->|Vượt giới hạn\n5 lần/ngày| ERR1["Thông báo lỗi:\n'Đã vượt giới hạn'"]
    D -->|Còn trong giới hạn| E["Backend tìm tài khoản\n(silent nếu không tồn tại)"]
    E --> F["Gửi OTP qua Email/SMS"]
    F --> G["Hiển thị thông báo chung\n+ Màn hình nhập OTP"]
    G --> H["Người dùng nhập OTP"]
    H --> I{"Validate OTP?"}
    I -->|OTP hợp lệ| L["Màn hình đặt mật khẩu mới"]
    I -->|Sai < 5 lần| J["Thông báo 'Còn N lần thử'"]
    J --> H
    I -->|Sai 5 lần| K["OTP bị hủy\n→ Yêu cầu OTP mới"]
    I -->|Hết hạn| K
    K -->|Gửi lại sau 60s cooldown\n≤ 3 lần| F
    K -->|Quá 3 lần gửi lại| ERR2["Thông báo:\n'Đã đạt giới hạn gửi lại'"]
    L --> M["Người dùng nhập\nMật khẩu mới + Xác nhận"]
    M --> N{"Validate password:\nPolicy + Confirm match\n+ Khác MK cũ?"}
    N -->|Không đạt| O["Báo lỗi inline"]
    O --> M
    N -->|Hợp lệ| P["Backend: Hash & lưu MK mới\nInvalidate tất cả session"]
    P --> Q["Gửi email xác nhận\nthay đổi thành công"]
    Q --> R["Màn hình Thành công"]
    R -->|Nhấn 'Đăng nhập ngay'| A
```

## State Diagram - OTP Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Created : Hệ thống tạo OTP
    Created --> Sent : Gửi qua Email/SMS
    Sent --> Active : OTP sẵn sàng dùng
    Active --> Used : Xác thực thành công
    Active --> Expired : Quá 10 phút
    Active --> Locked : Sai 5 lần
    Used --> [*]
    Expired --> [*]
    Locked --> [*]
```

## Open Logic Points
- OQ-001: Nếu user có cả email lẫn SĐT, hệ thống ưu tiên kênh nào? Có cho chọn không?
- OQ-002: Nếu SMS thất bại, có tự động fallback sang email không?
- OQ-003: Màn hình nhập OTP có cho phép paste không, hay chỉ nhập tay?
- OQ-004: Sau khi reset thành công, có redirect tự động về đăng nhập sau N giây không?
