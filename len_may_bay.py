"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]
VALID_SEAT_LETTERS = "ABCDEF"


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat_text = str(text).strip().upper()
    # Ghế hợp lệ phải có ít nhất 2 ký tự (số hàng và 1 chữ cái cuối)
    if len(seat_text) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    row_part = seat_text[:-1]
    seat_letter = seat_text[-1]

    # Phần hàng phải là chữ số ASCII nguyên dương, chữ ghế thuộc A-F
    if not (row_part.isascii() and row_part.isdigit()) or seat_letter not in VALID_SEAT_LETTERS:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    row_number = int(row_part)
    if row_number < 1 or row_number > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return (row_number, seat_letter)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    cleaned_name = str(name).strip().lower()
    for index, group_name in enumerate(GROUPS):
        if cleaned_name == group_name.lower():
            return index
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def boarding_key(passenger):
    """Tạo khóa so sánh 3 tiêu chí: (hạng nhóm tăng, -hàng ghế giảm, chữ ghế A-F tăng)."""
    rank = group_rank(passenger[1])
    row_number, seat_letter = parse_seat(passenger[2])
    # Dùng -row_number để hàng ghế lớn hơn có khóa nhỏ hơn (được xếp lên trước)
    return (rank, -row_number, seat_letter)


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    # 1. Kiểm tra và chuẩn hóa mã vé: đúng dạng VJ + 4 chữ số
    clean_ticket = str(ticket).strip().upper()
    if (
        len(clean_ticket) != 6
        or clean_ticket[:2] != "VJ"
        or not (clean_ticket[2:].isascii() and clean_ticket[2:].isdigit())
    ):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    # Không cho phép trùng mã vé với hành khách đã check-in
    for passenger in passengers:
        if passenger[0].strip().upper() == clean_ticket:
            raise ValueError(f"Hành khách đã check-in: {clean_ticket}")

    # 2. Kiểm tra và chuẩn hóa tên nhóm ưu tiên theo đúng dạng chuẩn trong GROUPS
    rank = group_rank(group)
    clean_group = GROUPS[rank]

    # 3. Kiểm tra và chuẩn hóa ghế ngồi
    row_number, seat_letter = parse_seat(seat)
    clean_seat = f"{row_number}{seat_letter}"

    # Không cho phép trùng ghế với hành khách đang chờ
    for passenger in passengers:
        existing_row, existing_letter = parse_seat(passenger[2])
        if existing_row == row_number and existing_letter == seat_letter:
            raise ValueError(f"Ghế {clean_seat} đã có người")

    # Lưu hành khách đã chuẩn hóa vào danh sách
    passengers.append([clean_ticket, clean_group, clean_seat])
    return clean_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Sao chép từng hành khách sang list mới để không làm thay đổi danh sách gốc
    ordered_list = [passenger[:] for passenger in passengers]

    # Thuật toán Insertion Sort: chèn từng phần tử vào đúng vị trí trong đoạn đã sắp xếp bên trái
    for i in range(1, len(ordered_list)):
        current_passenger = ordered_list[i]
        current_key = boarding_key(current_passenger)
        j = i - 1

        # Dịch các phần tử có độ ưu tiên thấp hơn (khóa lớn hơn) sang phải 1 ô
        while j >= 0 and boarding_key(ordered_list[j]) > current_key:
            ordered_list[j + 1] = ordered_list[j]
            j -= 1

        ordered_list[j + 1] = current_passenger

    return ordered_list


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    waiting_count = len(passengers)
    if waiting_count == 0:
        raise ValueError("Danh sách chờ đang trống")

    # Kiểm tra k phải là số nguyên trong đoạn [1, waiting_count]
    try:
        board_count = int(str(k_text).strip())
    except ValueError:
        raise ValueError(f"Số khách phải từ 1 đến {waiting_count}")

    if board_count < 1 or board_count > waiting_count:
        raise ValueError(f"Số khách phải từ 1 đến {waiting_count}")

    # Xác định k hành khách đầu tiên theo thứ tự lên máy bay
    ordered_list = boarding_order(passengers)
    boarded_tickets = [passenger[0] for passenger in ordered_list[:board_count]]
    boarded_set = set(boarded_tickets)

    # Xóa các hành khách đã lên máy bay khỏi danh sách chờ gốc (giữ nguyên tham chiếu list)
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in boarded_set]
    return boarded_tickets
