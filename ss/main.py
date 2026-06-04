cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    try:
        choice = int(input("""
========================================
        SHOPEE CART MANAGEMENT SYSTEM
========================================
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
========================================
Mời bạn chọn chức năng (1-5): """))

        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-5!")
            continue

        match choice:
            case 1:
                total_money = 0
                total_quantity = 0
                print("\n--- CHI TIẾT GIỎ HÀNG ---")
                print(
                    f"{'STT':<3} | "
                    f"{'Mã SP':<6} | "
                    f"{'Tên Sản Phẩm':<25} | "
                    f"{'SL':<2} | "
                    f"{'Đơn Giá':<12} | "
                    f"{'Thành Tiền'}"
                )
                print("-" * 80)
                
                for position, item in enumerate(cart_items, start=1):
                    
                    item_id = item.get("id")
                    item_name = item.get("name")
                    item_number = item.get("number")
                    item_price = item.get("price")
                    
                    thanh_tien = item_number * item_price
                    total_money += thanh_tien
                    total_quantity += item_number
                    
                    print(
                        f"{position:<3} | "
                        f"{item_id:<6} | "
                        f"{item_name:<25} | "
                        f"{item_number:<2} | "
                        f"{item_price:>12,}đ | "
                        f"{thanh_tien:>12,}đ"
                    )

                    print("-" * 80)

                print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
                print(f"=> TỔNG TIỀN THANH TOÁN {total_money:,}đ")                    

            case 2:
                # *** Chức năng 2: Thêm sản phẩm mới hoặc Tăng số lượng
                
                new_item_id = input("Mời bạn nhập vào mã sản phẩm muốn thêm: ").strip().upper()
                new_item_name = input("Mời bạn nhập vào tên sản phẩm muốn thêm: ").strip().title()
                is_exists = False
                
                try:
                    new_product_quantity = int(input("Mời bạn nhập vào số lượng muốn thêm: "))
                    new_product_price = float(input("Mời bạn nhập vào giá tiền sản phẩm muốn thêm: "))
                    
                    if new_product_price <= 0 or new_product_quantity <= 0:
                        print("Không hợp lệ!")
                        continue
                    
                    # kiếm xem nó tồn tại chưa
                    for item in cart_items:
                        if item["id"] == new_item_id:
                            item["number"] +=    new_product_quantity
                            print("Sản phẩm đã tồn tại sẽ cộng dồn vào số lượng")
                            is_exists = True 

                    # nếu ch có thì tạo phần tử mới và push vào mảng
                    
                    if not is_exists:
                        new_item = {
                            "id": new_item_id, 
                            "name": new_item_name,
                            "number": new_product_quantity,
                            "price": new_product_price
                        }
                        
                        cart_items.append(new_item)
                        print(f"Đã thêm {new_item} thành công!")
                        
                        
                    
                except ValueError:
                    print("Không hợp lệ")
                    

            case 3:
                update_product_id = input(
                    "Mời bạn nhập vào mã sản phẩm cần cập nhật: "
                ).strip().upper()

                is_found = False

                for item in cart_items:

                    if item["id"] == update_product_id:
                        is_found = True
                        try:

                            new_quantity = int(
                                input("Mời bạn nhập vào số lượng mới: ")
                            )

                            if new_quantity <= 0:
                                print("Số lượng không hợp lệ!")
                                break

                            item["number"] = new_quantity

                            print("Cập nhật số lượng thành công!")
                            print(
                                f"{item['name']} hiện có {item['number']} sản phẩm"
                            )

                        except ValueError:
                            print("Số lượng không hợp lệ!")

                        break

                if not is_found:
                    print("Không tìm thấy sản phẩm")                

            case 4:
                    delete_product_id = input(
                        "Mời bạn nhập vào mã sản phẩm cần xóa: "
                    ).strip().upper()

                    is_found = False

                    for index, item in enumerate(cart_items):

                        if item["id"] == delete_product_id:

                            deleted_item = cart_items.pop(index)

                            print(
                                f"Đã xóa sản phẩm: {deleted_item['name']}"
                            )

                            is_found = True

                            break

                    if not is_found:
                        print("Không tìm thấy sản phẩm")

            case 5:
                print("Thoát chương trình thành công!")
                break

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")



