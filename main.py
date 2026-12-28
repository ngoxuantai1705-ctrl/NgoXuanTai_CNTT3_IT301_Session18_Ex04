"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def show_boarding_order(passengers):
    """Hiển thị thứ tự lên máy bay hiện tại mà không làm thay đổi danh sách gốc."""
    if not passengers:
        print("Danh sách chờ đang trống.")
        return

    ordered_passengers = boarding_order(passengers)
    for index, passenger in enumerate(ordered_passengers, start=1):
        print(f"{index}. {passenger[0]} | {passenger[1]} | ghế {passenger[2]}")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_boarding_order(passengers)

        elif choice == "2":
            ticket = input("Nhập mã vé (VD: VJ1007): ")
            group = input("Nhập nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Nhập ghế (VD: 31F): ")
            try:
                normalized_ticket = check_in(passengers, ticket, group, seat)
                # Sắp xếp lại danh sách chờ sau mỗi lần check-in thành công
                passengers = boarding_order(passengers)
                print(f"Đã check-in {normalized_ticket}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            if not passengers:
                print("Danh sách chờ đang trống.")
                continue

            k_text = input(f"Nhập số khách mời lên máy bay (1-{len(passengers)}): ")
            try:
                boarded_tickets = board(passengers, k_text)
                print(f"Mời lên máy bay: {', '.join(boarded_tickets)}")
                if not passengers:
                    print("Tất cả hành khách đã lên máy bay.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
