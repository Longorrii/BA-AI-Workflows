# BUSINESS FLOW
## Feature: Quản Trị Nhân Sự (HRM)

---

## Flow 1: Chấm Công & Tổng Hợp Cuối Tháng

### 1.1 Flow Chấm Công Hàng Ngày

```
[Nhân viên] → Chấm vào (Check-in) qua máy chấm công / app
    ↓
[Máy chấm công] → Ghi nhận timestamp + employee ID
    ↓
[System] → Đồng bộ dữ liệu (API/CSV import) lên HRM
    ↓
[System] → Tính giờ làm việc thực tế so với ca được assign
    ↓
[System] → Phân loại: Đúng giờ / Đi trễ (phút) / Về sớm (phút) / OT
    ↓
[System] → Lưu bản ghi chấm công ngày
    ↓
    ├─ [Bình thường] → Kết thúc
    └─ [Vắng không phép >1 ngày] → Cảnh báo gửi HR Manager
```

### 1.2 Flow Chỉnh Sửa Chấm Công Thủ Công

```
[Nhân viên / HR] → Phát hiện thiếu/sai chấm công
    ↓
[HR Admin] → Tạo yêu cầu chỉnh sửa chấm công (kèm lý do, bằng chứng)
    ↓
[Line Manager] → Nhận thông báo → Xem xét yêu cầu
    ↓
    ├─ [Từ chối] → Thông báo HR Admin / nhân viên → Kết thúc
    └─ [Duyệt] → Hệ thống cập nhật bản ghi chấm công
                  → Ghi audit log (người duyệt, thời gian, lý do)
                  → Thông báo nhân viên
```

### 1.3 Flow Tổng Hợp Chấm Công Tháng (Input cho Lương)

```
[Ngày cuối tháng] → System trigger tổng hợp chấm công
    ↓
[System] → Tổng hợp: tổng ngày công, tổng giờ OT, số ngày vắng, số ngày phép
    ↓
[HR Manager] → Review bảng tổng hợp chấm công
    ↓
    ├─ [Cần chỉnh sửa] → Quay lại Flow 1.2
    └─ [Xác nhận] → Lock bảng chấm công tháng
                     → Chuyển dữ liệu sang Module Tính Lương
```

---

## Flow 2: Nghỉ Phép (Leave Request & Approval)

### 2.1 Flow Nộp & Duyệt Đơn Nghỉ Phép

```
[Nhân viên] → Đăng nhập HRM → Chọn "Nộp đơn nghỉ phép"
    ↓
[Nhân viên] → Chọn loại phép, ngày bắt đầu/kết thúc, lý do
    ↓
[System] → Kiểm tra số ngày phép còn lại
    ├─ [Không đủ phép] → Thông báo lỗi → Nhân viên chọn Unpaid hoặc hủy
    └─ [Đủ phép] → Tạo đơn trạng thái "Pending - Cấp 1"
                    → Gửi notification đến Line Manager
    ↓
[Line Manager] → Xem đơn → Xem lịch team (conflict check)
    ├─ [Từ chối] → Nhập lý do → Đơn → Trạng thái "Rejected" → Notify nhân viên
    └─ [Duyệt cấp 1] → Đơn → Trạng thái "Pending - Cấp 2"
                         → Gửi notification đến HR Manager
    ↓
[HR Manager] → Xem đơn → Review
    ├─ [Từ chối] → Nhập lý do → Đơn → Trạng thái "Rejected" → Notify nhân viên
    └─ [Duyệt cấp 2] → Đơn → Trạng thái "Approved"
                         → Trừ số ngày phép tương ứng
                         → Cập nhật lịch chấm công (mark ngày nghỉ)
                         → Notify nhân viên
```

### 2.2 Flow Hủy Đơn Đã Duyệt

```
[Nhân viên] → Chọn đơn đã duyệt (trước ngày nghỉ) → Yêu cầu hủy
    ↓
[Line Manager] → Nhận notification → Duyệt hủy
    ↓
[System] → Hoàn lại số ngày phép → Cập nhật lịch chấm công
    ↓
Notify nhân viên → Kết thúc
```

---

## Flow 3: Tính Lương Hàng Tháng

### 3.1 Flow Tính Lương

```
[HR Manager] → Trigger "Tính lương tháng X"
    ↓
[System] → Lấy dữ liệu đầu vào:
    - Bảng chấm công tháng (đã lock)
    - Thông tin hợp đồng lao động (lương cơ bản, phụ cấp)
    - Đơn nghỉ phép đã duyệt (loại phép, có lương/không lương)
    - Dữ liệu giảm trừ gia cảnh (người phụ thuộc đã đăng ký)
    ↓
[System] → Tính lương cơ bản theo ngày công thực tế
    ↓
[System] → Cộng OT = số giờ OT × hệ số tương ứng × đơn giá giờ
    ↓
[System] → Cộng phụ cấp (ăn, xăng xe, điện thoại, nhà ở...)
    ↓
[System] → Trừ vắng không phép = số ngày vắng × đơn giá ngày
    ↓
[System] → Tính Thu nhập gộp (Gross)
    ↓
[System] → Tính BHXH (8%), BHYT (1.5%), BHTN (1%) từ phía NV
    ↓
[System] → Tính Thu nhập chịu thuế = Gross - Bảo hiểm - Giảm trừ gia cảnh
    ↓
[System] → Tính thuế TNCN theo biểu lũy tiến 7 bậc
    ↓
[System] → Thu nhập thực nhận (Net) = Gross - Bảo hiểm NV - Thuế TNCN
    ↓
[HR Manager / Payroll Accountant] → Review bảng lương
    ↓
    ├─ [Cần điều chỉnh] → Thêm/sửa khoản thưởng, khấu trừ bất thường
    │                       → Payroll Accountant phê duyệt điều chỉnh
    │                       → Tính lại
    └─ [Xác nhận] → Lock bảng lương
                     → Phát hành phiếu lương đến từng nhân viên (email + portal)
                     → Xuất file ngân hàng để chuyển khoản
```

### 3.2 Công Thức Tính Lương (Tóm Tắt)

```
Gross = Lương cơ bản × (Ngày công thực / Tổng ngày công tháng)
      + OT (150%/200%/300% × Đơn giá giờ × Số giờ OT)
      + Phụ cấp (ăn, xăng, ĐT, nhà ở...)
      - Khấu trừ vắng không phép

Bảo hiểm NV = BHXH 8% + BHYT 1.5% + BHTN 1% (tính trên lương đóng BH)

Thu nhập chịu thuế = Gross - Bảo hiểm NV - Giảm trừ bản thân (11tr) - Giảm trừ phụ thuộc (4.4tr × số người)

Thuế TNCN = Lũy tiến 7 bậc (5% → 10% → 15% → 20% → 25% → 30% → 35%)

Net = Gross - Bảo hiểm NV - Thuế TNCN
```

---

## Flow 4: Đánh Giá Năng Lực (Competency Assessment)

```
[HR Admin] → Thiết lập kỳ đánh giá (start date, end date, scope bộ phận)
    ↓
[System] → Gửi nhắc nhở đến Manager và Nhân viên
    ↓
[Nhân viên] → Thực hiện self-assessment: chọn mức năng lực (1-5) cho từng competency
    ↓
[Manager] → Thực hiện assessment: đánh giá từng nhân viên trực tiếp
    ↓
[System] → Tổng hợp điểm (trọng số self vs manager theo cấu hình)
    ↓
[System] → Tạo Gap Analysis: So sánh điểm thực tế vs. Yêu cầu vị trí
    ↓
[HR Manager] → Xem kết quả tổng hợp
    ├─ [Competency gap cao] → Ghi nhận nhu cầu đào tạo
    └─ [Đạt yêu cầu] → Lưu kết quả, làm input cho KPI/thăng tiến
    ↓
[System] → Đóng kỳ đánh giá → Lưu lịch sử
```

---

## Flow 5: Chu Kỳ KPI (Quý)

```
[Đầu quý] → Manager thiết lập KPI cho từng nhân viên
    - Tên KPI, mô tả, đơn vị, target, trọng số (tổng = 100%)
    ↓
[Nhân viên] → Nhận notification → Xem KPI → Xác nhận (Acknowledge)
    ↓
[Hàng tháng — tháng 1, 2, 3 trong quý]
    [Nhân viên] → Cập nhật actual value cho từng KPI
    [Manager] → Xem tiến độ dashboard → Comment / hỗ trợ nếu cần
    ↓
[Cuối quý] → Manager chấm điểm final
    ↓
[System] → Tính điểm KPI tổng hợp:
    Điểm KPI = Σ (Actual/Target × 100 × Trọng số_i)
    ↓
[Manager + Nhân viên] → Review & discussion
    ↓
[HR Manager] → Tổng hợp điểm KPI toàn công ty
    ↓
[System] → Liên kết điểm KPI với bonus formula (nếu có)
    ├─ [KPI ≥ 90%] → Đủ điều kiện thưởng theo policy
    ├─ [70% ≤ KPI < 90%] → Thưởng một phần
    └─ [KPI < 70%] → Không thưởng / PIP (Performance Improvement Plan)
```

---

## Decision Points Tổng Hợp

| Decision ID | Module | Condition | Branch True | Branch False |
|---|---|---|---|---|
| DP-ATT-001 | Chấm công | Vắng >1 ngày liên tiếp không có đơn phép | Cảnh báo HR | Bình thường |
| DP-LV-001 | Nghỉ phép | Còn đủ số ngày phép | Cho phép nộp đơn | Thông báo không đủ phép |
| DP-LV-002 | Nghỉ phép | Line Manager duyệt | Chuyển HR duyệt | Từ chối, notify nhân viên |
| DP-LV-003 | Nghỉ phép | HR Manager duyệt | Approved, trừ phép | Từ chối, notify nhân viên |
| DP-PAY-001 | Tính lương | Có điều chỉnh bảng lương | Cần phê duyệt điều chỉnh | Lock trực tiếp |
| DP-PAY-002 | Tính lương | Thu nhập chịu thuế > 0 | Tính TNCN | Không phát sinh thuế |
| DP-KPI-001 | KPI | Điểm KPI ≥ 90% | Thưởng full | Phân nhánh thêm |
| DP-COM-001 | Năng lực | Gap > 2 bậc | Ghi nhận nhu cầu đào tạo | Đạt yêu cầu |
