
"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    text = input(prompt)
    try:
        pos = int(text)
        return pos
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            if len(route) == 0:
                print("Lộ trình đang trống.")
            else:
                text = ""
                for i in range(len(route)):
                    text += str(i + 1) + ". " + route[i]
                    if i < len(route) - 1:
                        text += " -> "
                print(text)
        elif choice == "2":
            try:
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                count = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {count} điểm).")
            except ValueError as error:
                print("Lỗi:", error)
        elif choice == "3":
            try:
                pos = read_pos("Vị trí xóa: ")
                name, count = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {count} điểm).")
            except ValueError as error:
                print("Lỗi:", error)
        elif choice == "4":
            print("1. Đảo ngược lộ trình")
            print("2. Bắt đầu từ điểm thứ k")
            sub_choice = input("Chọn cách sắp lại (1-2): ").strip()
            if sub_choice == "1":
                count = reverse_route(route)
                print(f"Đã đảo ngược ({count} lần đổi chỗ).")
            elif sub_choice == "2":
                try:
                    k = read_pos("Bắt đầu từ điểm thứ: ")
                    count = rotate_route(route, k)
                    print(f"Đã xoay ({count} lần đổi chỗ).")
                except ValueError as error:
                    print("Lỗi:", error)
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
