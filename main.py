from bao_cao_ca import DRINKS, make_orders, report_fast, add_order, find_order, benchmark

SIZES = (5000, 10000, 20000)


def show_menu():
    print()
    print("===== THE COFFEE HOUSE HỒ CON RÙA - SỔ ĐƠN =====")
    print("1. Ghi đơn mới")
    print("2. Báo cáo cuối ca")
    print("3. Tra cứu đơn")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def add_menu(orders):
    for i in range(len(DRINKS)):
        print(f"{i + 1}. {DRINKS[i]}")

    drink_text = input("Chọn món: ")
    cups_text = input("Số ly: ")

    try:
        order = add_order(orders, drink_text, cups_text)
        print(f"Đã ghi {order[0]}: {order[2]} ly {order[1]}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def report_menu(orders):
    total, drink_count, best, best_cups, recent = report_fast(orders, 3)

    if not orders:
        print("Ca này chưa có đơn nào.")
        return

    print(f"Tổng: {total} ly, {drink_count} món.")
    print(f"Bán chạy nhất: {best} ({best_cups} ly).")
    print("3 đơn gần nhất: " + ", ".join(recent))


def lookup_menu(orders):
    code = input("Nhập mã đơn: ")
    order = find_order(orders, code)

    if order is None:
        print("Không tìm thấy đơn.")
    else:
        print(f"{order[0]}: {order[2]} ly {order[1]}.")


def benchmark_menu():
    results = benchmark(SIZES)

    print("n | bản cũ (ms) | bản mới (ms)")
    previous_old = None
    previous_new = None

    for n, old_time, new_time in results:
        if previous_old is None:
            print(f"{n} | {old_time:.2f} | {new_time:.2f}")
        else:
            ratio_old = old_time / previous_old if previous_old else 0
            ratio_new = new_time / previous_new if previous_new else 0
            print(f"{n} | {old_time:.2f} (x{ratio_old:.1f}) | {new_time:.2f} (x{ratio_new:.1f})")

        previous_old = old_time
        previous_new = new_time


def main():
    orders = make_orders()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            add_menu(orders)
        elif choice == "2":
            report_menu(orders)
        elif choice == "3":
            lookup_menu(orders)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã chốt ca. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
