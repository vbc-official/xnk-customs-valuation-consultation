---
name: xnk-customs-valuation-consultation
description: >-
  Kích hoạt khi: Khi cơ quan hải quan thông báo nghi vấn trị giá khai báo và mời doanh nghiệp đi Tham vấn giá (hoặc phát hành Thông báo GTT02). Hướng dẫn chuẩn bị hồ sơ chứng minh trị giá giao dịch thực tế theo 6 phương pháp xác định trị giá hải quan, giải trình khi bị nghi ngờ giá khai báo thấp hơn cơ sở dữ liệu giá (GTT02) và bảo vệ quyền lợi tại buổi tham vấn giá. Đầu ra: Bộ hồ sơ chứng minh trị giá giao dịch theo chuẩn Thông tư 39/2015/TT-BTC và 60/2019/TT-BTC.
---

# Chuẩn bị hồ sơ tham vấn giá tính thuế hải quan và chứng minh giá thực

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Repository:** `vbc-official/xnk-customs-valuation-consultation`

## 1. Khi nào kích hoạt
- Khi cơ quan hải quan thông báo nghi vấn trị giá khai báo và mời doanh nghiệp đi Tham vấn giá (hoặc phát hành Thông báo GTT02).
- Khi doanh nghiệp nhập khẩu được hưởng mức giá ưu đãi đặc biệt, giảm giá số lượng lớn, hoặc mua hàng từ công ty mẹ/liên kết dễ bị bác bỏ trị giá giao dịch.
- Khi cần chuẩn bị trước bộ chứng từ tài chính chặt chẽ cho lô hàng có giá thấp hơn mặt bằng chung thị trường.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Hiệp định trị giá GATT/WTO và 6 phương pháp xác định trị giá hải quan.
- Thông tư 39/2015/TT-BTC và Thông tư 60/2019/TT-BTC của Bộ Tài chính quy định về trị giá hải quan đối với hàng hóa xuất khẩu, nhập khẩu.
- Quy trình kiểm tra, tham vấn và xác định trị giá tính thuế của Tổng cục Hải quan.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông báo nghi vấn trị giá của Hải quan** | Mức giá tham chiếu trên cơ sở dữ liệu giá hải quan và lý do nghi vấn. |
| **Bộ hồ sơ thương mại đầy đủ** | Sales Contract, PO, Commercial Invoice, B/L, thư chào giá/đàm phán giá qua email. |
| **Chứng từ thanh toán ngân hàng** | Điện chuyển tiền T/T (SWIFT MT103), L/C, sao kê ngân hàng khớp số tiền thanh toán. |
| **Hồ sơ kế toán & bán hàng nội địa (nếu có)** | Sổ sách hạch toán công nợ, hóa đơn bán ra trong nước để chứng minh không có thỏa thuận ngầm. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Phân tích căn cứ bác bỏ hoặc nghi vấn trị giá của Hải quan
  - Xem xét lý do nghi vấn: do giá khai báo thấp hơn cơ sở dữ liệu giá của hàng giống hệt/tương tự, do có quan hệ đặc biệt (công ty mẹ - con), hay do thiếu điều kiện áp dụng Phương pháp 1 (Trị giá giao dịch).
  - Xác định thời hạn tham vấn (thường trong vòng 5 ngày làm việc kể từ ngày thông báo) để kịp thời chuẩn bị hồ sơ.

### Bước 2: Tập hợp chuỗi chứng từ chứng minh 'Tính khách quan và Trung thực của giá'
  - Chuẩn bị toàn bộ chuỗi chứng từ liên kết chặt chẽ: Bảng chào giá (Quotation) -> Email đàm phán chiết khấu -> Sales Contract -> Invoice -> B/L -> Chứng từ thanh toán qua ngân hàng (MT103).
  - Nếu có giảm giá (Discount), chứng minh khoản giảm giá được lập thành văn bản trước khi xếp hàng và áp dụng công khai theo sản lượng/cấp đại lý.

### Bước 3: Soạn Công văn giải trình trị giá tính thuế
  - Giải thích rõ sự khác biệt kỹ thuật, thương hiệu, xuất xứ, cấp độ thương mại (bán buôn vs bán lẻ) hoặc thời điểm mua hàng khiến giá của doanh nghiệp khác với giá tham chiếu trên hệ thống hải quan.
  - Khẳng định đủ 4 điều kiện áp dụng Phương pháp 1 (Trị giá giao dịch).

### Bước 4: Tham dự buổi Tham vấn giá (hoặc Tham vấn một lần)
  - Cử người nắm rõ cả nghiệp vụ XNK lẫn tài chính kế toán tham dự, trình bày nhất quán và nộp bản sao y bộ chứng từ thanh toán.
  - Nếu bị bác bỏ Phương pháp 1, yêu cầu hải quan tuân thủ tuần tự Phương pháp 2 đến 6 và ghi rõ căn cứ pháp lý vào Biên bản tham vấn.

### Bước 5: Xử lý kết quả sau tham vấn
  - Nếu được chấp nhận giá khai báo: lưu biên bản cho các lần nhập sau (nếu cùng hợp đồng/điều kiện có thể xin Tham vấn một lần).
  - Nếu bị ấn định thuế: kiểm tra tính hợp lý; nếu có đủ bằng chứng xác thực nhưng vẫn bị ấn định sai, thực hiện quyền khiếu nại theo Luật Khiếu nại.

## 5. Công thức & Quy tắc kiểm soát
- Thứ tự 6 phương pháp xác định trị giá hải quan bắt buộc áp dụng tuần tự: (1) Trị giá giao dịch -> (2) Hàng giống hệt -> (3) Hàng tương tự -> (4) Khấu trừ -> (5) Tính toán -> (6) Suy luận.
- Giá tham chiếu trên Cơ sở dữ liệu giá của Hải quan chỉ là căn cứ để NGHI VẤN và kiểm tra, KHÔNG phải là căn cứ pháp lý trực tiếp để bác bỏ trị giá giao dịch thực tế.
- Nếu doanh nghiệp chứng minh được 4 điều kiện áp dụng Phương pháp 1 (không hạn chế quyền định đoạt, giá không phụ thuộc điều kiện khác, không phải nộp thêm khoản tiền sau khi bán, không có quan hệ đặc biệt làm ảnh hưởng giá), hải quan phải chấp nhận giá khai báo.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chỉ mang Hợp đồng và Invoice đi tham vấn mà thiếu Chứng từ thanh toán qua ngân hàng (MT103/sao kê) và email đàm phán.
- [!] Mua hàng qua công ty liên kết (cùng tập đoàn) nhưng không chuẩn bị hồ sơ chứng minh quan hệ đặc biệt không làm ảnh hưởng đến giá giao dịch.
- [!] Cử nhân viên giao nhận hiện trường không nắm rõ giá cả và điều khoản tài chính đi tham vấn, dẫn đến trả lời mâu thuẫn và bị bác giá ngay lập tức.

### Checklist đầu ra bắt buộc
- [ ] Bộ hồ sơ chứng minh trị giá giao dịch theo chuẩn Thông tư 39/2015/TT-BTC và 60/2019/TT-BTC.
- [ ] Mẫu Công văn giải trình sự khác biệt giá so với mức giá tham chiếu.
- [ ] Bộ câu hỏi giả định và phương án trả lời trong buổi Tham vấn giá.
- [ ] Checklist điều kiện áp dụng cơ chế Tham vấn một lần cho các lô hàng lặp lại.
