cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung silicon", 2, 150000]
]


def view_cart():
    if len(cart_items) == 0:
        print("\nGio hang dang rong!")
        return

    print("\nCHI TIET GIO HANG")
    print("-" * 90)
    print(f"{'STT':<5}{'Ma SP':<10}{'Ten San Pham':<25}{'SL':<8}{'Don Gia':<15}{'Thanh Tien'}")
    print("-" * 90)

    total = 0

    for i in range(len(cart_items)):
        item = cart_items[i]
        thanh_tien = item[2] * item[3]
        total += thanh_tien

        print(
            f"{i+1:<5}{item[0]:<10}{item[1]:<25}"
            f"{item[2]:<8}{item[3]:<15,.0f}{thanh_tien:,.0f}"
        )

    print("-" * 90)
    print(f"TONG THANH TOAN: {total:,.0f} VND")


def add_product():
    product_id = input("Nhap ma san pham: ")
    product_name = input("Nhap ten san pham: ")
    quantity = int(input("Nhap so luong: "))
    price = int(input("Nhap don gia: "))

    for item in cart_items:
        if item[0] == product_id:
            item[2] += quantity
            print("San pham da ton tai. Da cong don so luong.")
            return

    cart_items.append([product_id, product_name, quantity, price])
    print("Them san pham thanh cong.")


def update_quantity():
    product_id = input("Nhap ma san pham can cap nhat: ")

    for item in cart_items:
        if item[0] == product_id:
            new_quantity = int(input("Nhap so luong moi: "))

            if new_quantity < 0:
                print("So luong khong hop le.")
                return

            item[2] = new_quantity
            print("Cap nhat thanh cong.")
            return

    print("Khong tim thay san pham.")


def remove_product():
    product_id = input("Nhap ma san pham can xoa: ")

    for item in cart_items:
        if item[0] == product_id:
            cart_items.remove(item)
            print("Xoa san pham thanh cong.")
            return

    print("Khong tim thay san pham.")


while True:
    print("\n" + "=" * 50)
    print("SHOPEE CART MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Xem chi tiet gio hang & Tinh tong tien")
    print("2. Them san pham moi / Cong don so luong")
    print("3. Cap nhat so luong cua mot san pham")
    print("4. Xoa san pham khoi gio hang")
    print("5. Thoat chuong trinh")

    choice = input("Moi ban chon chuc nang (1-5): ")

    if choice == "1":
        view_cart()

    elif choice == "2":
        add_product()

    elif choice == "3":
        update_quantity()

    elif choice == "4":
        remove_product()

    elif choice == "5":
        print("Cam on ban da su dung chuong trinh.")
        break

    else:
        print("Ma lua chon khong hop le. Vui long nhap tu 1 den 5.")