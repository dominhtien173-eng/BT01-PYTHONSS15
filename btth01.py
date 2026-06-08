inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Add products into inventory.

    Parameters:
        amount (int): Quantity of products to add.

    Returns:
        None
    """
    global inventory_stock
    inventory_stock += amount


def process_sale(quantity):
    """
    Check whether inventory is sufficient.

    Parameters:
        quantity (int): Quantity customer wants to buy.

    Returns:
        bool:
            True  -> Inventory is sufficient.
            False -> Inventory is insufficient.
    """
    global inventory_stock

    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. "
            f"Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False

    return True


def calculate_final_price(quantity, price):
    """
    Calculate final invoice amount.

    Parameters:
        quantity (int): Number of products.
        price (float): Unit price.

    Returns:
        tuple:
            subtotal (float)
            discount (float)
            vat (float)
            final_total (float)
    """
    subtotal = quantity * price

    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.10

    after_discount = subtotal - discount
    vat = after_discount * 0.08

    final_total = after_discount + vat

    return subtotal, discount, vat, final_total


def print_report():
    """
    Display business report.

    This function prints the current inventory stock
    and total revenue stored in the global variables.
    """
    global inventory_stock
    global total_revenue

    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.2f}")


def main():
    global inventory_stock
    global total_revenue

    while True:
        print("========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- NHẬP HÀNG ---")

            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))

                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                add_stock(amount)

                print(f"Đã nhập thành công {amount} sản phẩm.")
                print(f"Tồn kho hiện tại: {inventory_stock}")

            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")

        elif choice == "2":
            print("--- BÁN HÀNG ---")

            try:
                quantity = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))

                if quantity <= 0 or price <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                if not process_sale(quantity):
                    continue

                subtotal, discount, vat, final_total = (
                    calculate_final_price(quantity, price)
                )

                inventory_stock -= quantity
                total_revenue += final_total

                print("-> Hóa đơn chi tiết:")
                print(
                    f"Số lượng: {quantity} | "
                    f"Đơn giá: ${price}"
                )
                print(f"Tạm tính: ${subtotal:.2f}")
                print(f"Giảm giá (10%): ${discount:.2f}")
                print(f"Thuế VAT (8%): ${vat:.2f}")
                print(f"Tổng thanh toán: ${final_total:.2f}")
                print("Đã bán thành công!")

            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")

        elif choice == "3":
            print_report()
        elif choice == "4":
            print("Lưu dữ liệu và thoát chương trình...")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()