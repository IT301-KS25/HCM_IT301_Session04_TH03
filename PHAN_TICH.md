# Phân tích J&T Waybill Check CLI

## 1. Input / Output từng chức năng

| Chức năng | Input | Output thường | Output khi gặp bẫy |
|---|---|---|---|
| 1.1 Kiểm tra một mã | chuỗi mã (có thể gõ bẩn) | Mã <mã> hợp lệ. hoặc Mã <mã> sai chữ số kiểm tra. | Sai dạng: Lỗi: Mã vận đơn phải gồm JT và 10 chữ số |
| 1.2 Tính chữ số kiểm tra | 9 chữ số đầu | Mã đầy đủ: JT<10 chữ số> | Không đủ 9 chữ số: Lỗi: Cần đúng 9 chữ số |
| Menu phụ sai | phím khác 1, 2 | | Lựa chọn không hợp lệ. |
| 2. Nhận đơn | mã, người nhận | Đã nhận <mã> cho <tên>. Có <n> đơn. | Sai dạng, sai chữ số cuối, trùng (Mã <mã> đã được nhận), tên rỗng (Người nhận không được để trống), đều in Lỗi: ... và danh sách giữ nguyên |
| 3. Kiểm tra lô | các mã cách nhau dấu phẩy | Hợp lệ <a>/<n> mã. và Mã sai: ... (giữ thứ tự) | Lô không có mã sai thì không in dòng Mã sai |
| 4. Xem đơn | không | <stt>. <mã> | <người nhận> | Danh sách rỗng: Chưa có đơn nào. |
| 5. Thoát | | Đã đóng ca nhận hàng. Tạm biệt! | |
| Menu chính sai | phím khác 1-5 | | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Luồng chương trình:

1. Tạo danh sách đơn từ make_parcels().
2. Lặp: in menu, đọc lựa chọn.
3. Chọn 1-5 thì gọi chức năng tương ứng; chọn khác thì báo lỗi menu.
4. Lỗi dữ liệu (ValueError) được bắt lại và in Lỗi: ..., chương trình không dừng.
5. Chọn 5 thì in lời chào và thoát vòng lặp.

## 2. Các hàm đệ quy

### clean(text)
- Trường hợp cơ sở: text == "" thì trả về "".
- Bước đệ quy: làm sạch text[1:], rồi bỏ hoặc giữ (viết hoa) ký tự đầu.
- Dừng vì mỗi lần gọi chuỗi ngắn đi 1 ký tự, cuối cùng về chuỗi rỗng.

### luhn_sum(digits, double)
- Trường hợp cơ sở: digits == "" thì trả về 0.
- Bước đệ quy: lấy chữ số cuối (gấp đôi nếu double, lớn hơn 9 thì trừ 9), cộng với luhn_sum(digits[:-1], not double).
- Dừng vì mỗi lần gọi chuỗi ngắn đi 1 chữ số.

### invalid_codes(codes)
- Trường hợp cơ sở: codes == [] thì trả về [].
- Bước đệ quy: xét mã đầu codes[0], đệ quy trên codes[1:]; mã đầu sai thì đặt lên đầu kết quả (giữ thứ tự).
- Dừng vì mỗi lần gọi list ngắn đi 1 phần tử.

### Chạy tay luhn_sum("8402193752", False)

| Tầng | digits | double | Chữ số cuối | Giá trị cộng |
|---|---|---|---|---|
| 1 | 8402193752 | False | 2 | 2 |
| 2 | 840219375 | True | 5 | 10 → 1 |
| 3 | 84021937 | False | 7 | 7 |
| 4 | 8402193 | True | 3 | 6 |
| 5 | 840219 | False | 9 | 9 |
| 6 | 84021 | True | 1 | 2 |
| 7 | 8402 | False | 2 | 2 |
| 8 | 840 | True | 0 | 0 |
| 9 | 84 | False | 4 | 4 |
| 10 | 8 | True | 8 | 16 → 7 |
| 11 | "" | | | 0 (dừng) |

Tổng = 2+1+7+6+9+2+2+0+4+7 = 40, chia hết cho 10 nên mã đúng.

## 3. Chi phí của text[1:]

Mỗi lời gọi clean trên chuỗi n ký tự tạo text[1:] dài n-1 ký tự, tức là chép n-1 ký tự.
Lời gọi kế tiếp chép n-2, ... cho đến 0.

Tổng số ký tự phải chép: (n-1) + (n-2) + ... + 1 + 0 = n(n-1)/2.

Vậy độ phức tạp là O(n²), dù chỉ có n lời gọi.