# BUSINESS FLOW — OTP Login

## Main Flow (Mermaid Flowchart)

```mermaid
flowchart TD
    A([Start: User chon Dang nhap bang OTP]) --> B[Nhap email / so dien thoai]
    B --> C{Email/SDT ton tai trong he thong?}
    C -- Khong --> D[Hien thong bao generic\n'Neu thong tin hop le, ban se nhan OTP'\nRULE-006]
    D --> B
    C -- Co --> E[Sinh OTP 6 so - RULE-001\nVo hieu OTP cu - RULE-005]
    E --> F[Gui OTP qua Email / SMS - BR-002]
    F --> G[Hien man hinh nhap OTP\n+ Countdown 60 giay resend]
    G --> H{Nguoi dung nhap OTP?}
    H -- Bam Resend truoc 60s --> I[Nut Resend bi disabled\nHien countdown]
    I --> H
    H -- Bam Resend sau 60s --> J[Vo hieu OTP cu\nSinh OTP moi\nGui lai - UC-003]
    J --> G
    H -- Nhap OTP --> K{OTP hop le?}
    K -- Sai --> L{Con so lan nhap?}
    L -- Con lan --> M[Hien loi, giam so lan\ncon lai - RULE-003]
    M --> H
    L -- Het lan --> N[Khoa OTP request 15 phut\nHien thong bao - RULE-003]
    N --> O([End: Yeu cau thu lai sau])
    K -- Het han --> P[Thong bao OTP het han\nHien nut 'Yeu cau OTP moi' - RULE-002]
    P --> B
    K -- Da dung --> Q[Thong bao OTP khong hop le]
    Q --> H
    K -- Dung, con han, chua dung --> R[Vo hieu hoa OTP - RULE-005\nTao session - RULE-007]
    R --> S([End: Chuyen den trang chu - BR-007])
```

## State Flow — Trang thai OTP

```mermaid
stateDiagram-v2
    [*] --> Generated : He thong sinh OTP
    Generated --> Delivered : Gui thanh cong
    Generated --> Expired : Qua 5 phut (RULE-002)
    Delivered --> Used : Nguoi dung nhap dung (UC-002)
    Delivered --> Expired : Qua 5 phut (RULE-002)
    Delivered --> Invalidated : OTP moi duoc sinh (RULE-005 / UC-003)
    Used --> [*]
    Expired --> [*]
    Invalidated --> [*]
```

## Decision Points va Trace

| Decision Point | Dieu kien | Ket qua | Rule | UC |
|---|---|---|---|---|
| DP-001 | Email/SDT co trong DB? | Co → sinh OTP / Khong → generic message | RULE-006 | UC-001 |
| DP-002 | OTP con han? | Qua 5 phut → expired | RULE-002 | UC-002 |
| DP-003 | OTP dung va chua dung? | Sai → giam so lan / Dung → tao session | RULE-003, RULE-005 | UC-002 |
| DP-004 | So lan nhap sai | >= 5 → khoa 15 phut | RULE-003 | UC-002 |
| DP-005 | Countdown resend | < 60s → disabled / >= 60s → cho phep | RULE-004 | UC-003 |
