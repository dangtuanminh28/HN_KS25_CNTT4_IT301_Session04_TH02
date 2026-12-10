"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import (money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table, MAX_MONTHS)


def show_menu():
    """In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdigit():
        print(f"Lỗi: {message}")
        return None
    number = int(text)
    if number < low or number > high:
        print(f"Lỗi: {message}")
        return None
    return number


def input_money(saved):
    """Chức năng 1"""
    money_text = input("Tiền gửi (đồng): ").strip()
    rate_text = input("Lãi suất (%/năm): ").strip()
    try:
        principal = parse_money(money_text)
        rate_bp = parse_rate(rate_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return 0
    saved["principal"] = principal
    saved["rate_bp"] = rate_bp
    print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp // 100}.{rate_bp % 100:02d}%/năm.")


def balance_money(saved):
    """Chức năng 2"""
    if not saved:
        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
        return 0
    months = read_count("Số tháng: ", 1, MAX_MONTHS, "Số tháng phải là số nguyên từ 1 đến 600")
    if months is None:
        return 0
    result = balance_after(saved["principal"], saved["rate_bp"], months)
    print(f"Sau {months} tháng: {money(result)}")


def month_target(saved):
    """Chức năng 3"""
    if not saved:
        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
        return 0
    target_text = input("Số tiền mục tiêu (đồng): ")
    try:
        target = parse_money(target_text)
        months = months_to_reach(saved["principal"], saved["rate_bp"], target)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return 0
    print(f"Cần {months} tháng để đạt {money(target)}.")


def show_amount_year(saved):
    """Chức năng 4"""
    if not saved:
        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
        return 0
    years = read_count("Số năm: ", 1, 50, "Số năm phải là số nguyên từ 1 đến 50")
    if years is None:
        return 0
    table = yearly_table(saved["principal"], saved["rate_bp"], years)
    for year, balance in enumerate(table, start=1):
        print(f"Năm {year}: {money(balance)}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    saved = {}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            input_money(saved)
        elif choice == "2":
            balance_money(saved)
        elif choice == "3":
            month_target(saved)
        elif choice == "4":
            show_amount_year(saved)
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()