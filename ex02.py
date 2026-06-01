shop_name = ""
product_name = ""
description = ""
category = ""
keywords = ""
coupons = ""

while True:
    print("""
HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE

1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê
2. Chuẩn hóa tên shop
3. Kiểm tra mã giảm giá hợp lệ
4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm
5. Thoát chương trình
""")

    choice = input("> Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    match choice:

        case 1:
            shop_name = input("Nhập tên shop: ").strip()
            product_name = input("Nhập tên sản phẩm: ").strip().title()
            description = input("Nhập mô tả sản phẩm: ").strip()
            category = input("Nhập danh mục sản phẩm: ").strip().lower()
            keywords = input("Nhập danh sách từ khóa (phân tách bằng dấu phẩy): ").strip()

            if shop_name == "":
                print("Tên shop không được bỏ trống")
                continue

            if description == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            keyword_count = len([k.strip() for k in keywords.split(",") if k.strip() != ""])

            print("====== THÔNG TIN ======")
            print("Tên shop:", shop_name)
            print("Tên sản phẩm:", product_name)
            print("Mô tả:", description)
            print("Độ dài mô tả:", len(description))
            print("Danh mục:", category)
            print("Danh sách từ khóa:", keywords)
            print("Số lượng từ khóa:", keyword_count)
            print("Mô tả chữ thường:", description.lower())
            print("Mô tả chữ hoa:", description.upper())

        case 2:
            if shop_name == "":
                print("Vui lòng nhập dữ liệu sản phẩm trước!")
                continue

            print("Tên shop ban đầu:", shop_name)

            formatted = shop_name.strip().lower()
            formatted = "-".join(formatted.split())

            if not formatted.startswith("shop-"):
                formatted = "shop-" + formatted

            print("Tên shop sau chuẩn hóa:", formatted)

        case 3:
            coupon = input("Nhập mã giảm giá: ").strip()

            if coupon == "":
                print("Mã giảm giá không được rỗng")

            elif " " in coupon:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif not (6 <= len(coupon) <= 12):
                print("Mã giảm giá phải từ 6 đến 12 ký tự")

            elif coupon != coupon.upper():
                print("Mã giảm giá phải viết hoa toàn bộ")

            elif not coupon.isalnum():
                print("Mã giảm giá chỉ chứa chữ và số")

            elif not coupon.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:
                print("Mã giảm giá hợp lệ!")

                if coupons == "":
                    coupons = coupon
                else:
                    coupons += ", " + coupon

                print("Danh sách mã giảm giá:", coupons)

        case 4:
            if description == "":
                print("Vui lòng nhập dữ liệu sản phẩm trước!")
                continue

            find = input("Từ khóa cần tìm: ").strip()
            replace = input("Từ khóa thay thế: ").strip()

            count = description.count(find)

            if count == 0:
                print("Không tìm thấy từ khóa")
            else:
                description = description.replace(find, replace)
                print("Số lần xuất hiện:", count)
                print("Mô tả sau thay thế:", description)

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Chức năng không hợp lệ (1-5)")