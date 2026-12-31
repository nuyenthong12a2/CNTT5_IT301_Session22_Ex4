"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()
    known = set(stock)
    positions = {code: i for i, code in enumerate(stock, 1)}

    while True:
        show_menu()
        choice = input("Chọn: ").strip()
        try:
            if choice == "1":
                print(f"Có {len(stock)} mã")
                for i, code in enumerate(stock, 1):
                    print(f"{i}. {code}")
            elif choice == "2":
                codes = parse_batch(input("Nhập lô mã: "))
                result = first_duplicate(codes)
                if result is None:
                    print("Lô không có mã lặp")
                else:
                    first, again = result
                    print(f"Mã {codes[again - 1]} lặp: vị trí {first} và {again}")
            elif choice == "3":
                codes = parse_batch(input("Nhập lô mã: "))
                added, skipped = import_batch(stock, known, codes)
                # cập nhật positions cho các mã vừa thêm ở cuối stock
                for i in range(len(stock) - added, len(stock)):
                    positions[stock[i]] = i + 1
                print(f"Đã thêm {added} mã")
                if skipped:
                    print("Bỏ qua mã trùng: " + ", ".join(skipped))
            elif choice == "4":
                position = position_of(positions, input("Nhập mã cần tra: "))
                if position is None:
                    print("Không tìm thấy mã")
                else:
                    print(f"Mã ở vị trí {position}")
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()