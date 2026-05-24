# khởi tạo 3 biến theo yêu cầu
qty_laptop = 0
qty_phone = 0
qty_tablet = 0

# xây dựng menu
while True:

    print("\n=== MENU ===")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn của bạn: "))

        # ==========================
        # XEM TỒN KHO
        # ==========================
        if choice == 1:

            print("\n===== THỐNG KÊ =====")

            print(f"Số lượng máy laptop : {qty_laptop} ", end="")
            for i in range(qty_laptop):
                print("*", end="")
            print()

            print(f"Số lượng điện thoại: {qty_phone}",end="")
            for i in range(qty_phone):
                print("*", end="")
            print()

            print(f"Số lượng tablet: {qty_tablet}",end="")
            for i in range(qty_tablet):
                print("*", end="")
            print()
    
        # ==========================
        # NHẬP KHO
        # ==========================
        elif choice == 2:

            while True:

                enter_device = int(input("1-Laptop, 2-Phone, 3-Tablet: "))

                if enter_device == 1:
                    qty_laptop += 1
                    print("Thêm laptop thành công!")
                    break

                elif enter_device == 2:
                    qty_phone += 1
                    print("Thêm điện thoại thành công!")
                    break

                elif enter_device == 3:
                    qty_tablet += 1
                    print("Thêm tablet thành công!")
                    break

                else:
                    print("Lựa chọn không hợp lệ!")

        # ==========================
        # XUẤT KHO
        # ==========================
        elif choice == 3:

            enter_device_out = int(input("1-Laptop, 2-Phone, 3-Tablet: "))

            if enter_device_out == 1:

                laptop_out = int(input("Nhập số lượng laptop cần xuất: "))

                if laptop_out > qty_laptop:
                    print("Không đủ hàng!")
                else:
                    qty_laptop -= laptop_out
                    print("Xuất laptop thành công!")

            elif enter_device_out == 2:

                phone_out = int(input("Nhập số lượng điện thoại cần xuất: "))

                if phone_out > qty_phone:
                    print("Không đủ hàng!")
                else:
                    qty_phone -= phone_out
                    print("Xuất điện thoại thành công!")

            elif enter_device_out == 3:

                tablet_out = int(input("Nhập số lượng tablet cần xuất: "))

                if tablet_out > qty_tablet:
                    print("Không đủ hàng!")
                else:
                    qty_tablet -= tablet_out
                    print("Xuất tablet thành công!")

            else:
                print("Lựa chọn không hợp lệ!")

        # ==========================
        # CẢNH BÁO
        # ==========================
        elif choice == 4:

            if qty_laptop < 10:
                print(f"[CẢNH BÁO] Laptop sắp hết ({qty_laptop} sản phẩm)")

            if qty_phone < 10:
                print(f"[CẢNH BÁO] Điện thoại sắp hết ({qty_phone} sản phẩm)")

            if qty_tablet < 10:
                print(f"[CẢNH BÁO] Tablet sắp hết ({qty_tablet} sản phẩm)")

        # ==========================
        # THOÁT
        # ==========================
        elif choice == 0:
            print("Bạn đã thoát chương trình!")
            break

        else:
            print("Vui lòng nhập lựa chọn hợp lệ!")

    except ValueError:
        print("Lỗi: Vui lòng nhập số!")