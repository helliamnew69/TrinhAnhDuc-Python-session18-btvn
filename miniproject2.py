def show_orders(orders_list):
    if len(orders_list) == 0:
        print("\n[Lỗi]: Danh sách đơn hàng đang trống!")
        return

    print(
        "\n{:<10} {:<25} {:>15} {:<10}".format(
            "MÃ ĐƠN",
            "TÊN ĐẠI LÝ",
            "GIÁ TRỊ",
            "TRẠNG THÁI"
        )
    )
    print("-" * 65)

    for order in orders_list:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<25}"
            f"{order['price']:>15,}"
            f" {order['status']:<10}"
        )


def create_order(orders_list):
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()

        if order_id:
            break

        print("[Lỗi]: Mã đơn hàng không được để trống!")

    for order in orders_list:
        if order["id"] == order_id:
            print("[Lỗi] ERR-01: Mã đơn hàng này đã tồn tại trong hệ thống!")
            return

    while True:
        agent_name = input("Nhập tên đại lý: ").strip()

        if agent_name:
            break

        print("[Lỗi]: Tên đại lý không được để trống!")

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng: "))

            if price <= 0:
                print("[Lỗi] ERR-02: Giá trị đơn hàng phải là số tiền lớn hơn 0!")
                continue

            break

        except ValueError:
            print("[Lỗi] ERR-02: Giá trị đơn hàng phải là số tiền lớn hơn 0!")

    new_order = {
        "id": order_id,
        "name": agent_name,
        "price": price,
        "status": "Unpaid"
    }

    orders_list.append(new_order)

    print(f"\n[Thành công]: Đã tạo đơn hàng {order_id} thành công!")


def update_payment_status(orders_list):
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in orders_list:
        if order["id"] == order_id:

            if order["status"] == "Paid":
                print("[Lỗi] ERR-04: Đơn hàng này đã được thanh toán trước đó!")
                return

            order["status"] = "Paid"

            print(
                f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN."
            )
            return

    print(f"[Lỗi] ERR-03: Không tìm thấy đơn hàng nào có mã {order_id}!")


def calculate_financials(orders_list):
    total_revenue = 0

    for order in orders_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    discount_percent = 5 if total_revenue >= 100000000 else 0
    discount_amount = total_revenue * discount_percent / 100

    return total_revenue, discount_percent, discount_amount


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        }
    ]

    while True:
        print("\n========== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ==========")
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính doanh thu & chiết khấu")
        print("5. Thoát chương trình")
        print("==============================================")

        try:
            choice = int(input("Chọn chức năng (1-5): "))

            match choice:
                case 1:
                    show_orders(orders)

                case 2:
                    create_order(orders)

                case 3:
                    update_payment_status(orders)

                case 4:
                    revenue, discount_percent, discount_amount = (
                        calculate_financials(orders)
                    )

                    print("\n========== BÁO CÁO DOANH THU ==========")
                    print(f"Tổng doanh thu thực tế : {revenue:,.0f} VND")
                    print(f"Chiết khấu áp dụng     : {discount_percent}%")
                    print(f"Tiền chiết khấu        : {discount_amount:,.0f} VND")

                case 5:
                    print("\nCảm ơn bạn đã sử dụng hệ thống!")
                    break

                case _:
                    print(
                        "[Lỗi] ERR-05: Lựa chọn không hợp lệ. "
                        "Vui lòng nhập số từ 1 đến 5!"
                    )

        except ValueError:
            print(
                "[Lỗi] ERR-05: Lựa chọn không hợp lệ. "
                "Vui lòng nhập số từ 1 đến 5!"
            )


main()