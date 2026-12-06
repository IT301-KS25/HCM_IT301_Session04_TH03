"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    # trường hợp cơ sở: chuỗi rỗng thì trả về chuỗi rỗng
    if text == "":
        return ""
    # làm sạch phần còn lại trước
    rest = clean(text[1:])
    # ký tự đầu là dấu cách hoặc gạch ngang thì bỏ đi
    if text[0] == " " or text[0] == "-":
        return rest
    # ngược lại giữ lại và viết hoa
    return text[0].upper() + rest


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    # trường hợp cơ sở: hết chữ số thì tổng là 0
    if digits == "":
        return 0
    # lấy chữ số cuối
    d = int(digits[-1])
    if double:
        d = d * 2
        if d > 9:
            d = d - 9
    # cộng với tổng của phần còn lại, lượt sau đổi ngược double
    return d + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    # chữ số kiểm tra sẽ đứng cuối (không gấp đôi) nên chữ số cuối của body bị gấp đôi
    total = luhn_sum(body, True)
    # phần bù để tổng chia hết cho 10, % 10 lần nữa để total chia hết thì ra 0 chứ không ra 10
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    code = clean(text)
    # đúng dạng: dài 12 ký tự, bắt đầu JT, phần sau toàn chữ số
    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    # bỏ "JT", chữ số cuối không gấp đôi nên double = False
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    # trường hợp cơ sở: lô rỗng thì không có mã sai
    if codes == []:
        return []
    # mã đầu tiên, giữ nguyên cách gõ nhưng bỏ khoảng trắng hai đầu
    first = codes[0].strip()
    # tìm mã sai trong phần còn lại
    rest = invalid_codes(codes[1:])
    try:
        full_code = normalize(first)
        if is_valid(full_code):
            return rest
        return [first] + rest
    except ValueError:
        # sai dạng
        return [first] + rest


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    # kiểm tra mã đã nhận chưa
    for parcel in parcels:
        if parcel[0] == code:
            raise ValueError("Mã " + code + " đã được nhận")
    name = name.strip()
    if name == "":
        raise ValueError("Người nhận không được để trống")
    parcel = [code, name]
    parcels.append(parcel)
    return parcel