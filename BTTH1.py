inventory_stock = 100
total_revenue = 0.0

def add_stock():
    global inventory_stock

    amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))

    if amount > 0:
        inventory_stock += amount
        print(f"Đã nhập thành công {amount} sản phẩm.")
        print(f"Tồn kho hiện tại: {inventory_stock}")
    else:
        print("Số lượng thêm phải lớn hơn 0!")

def print_report():
    global inventory_stock, total_revenue

    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tổng số lượng sản phẩm: {inventory_stock}")
    print(f"Tổng doanh thu: ${total_revenue}")

def calculate_final_price():
    global inventory_stock
    print("--- BÁN HÀNG ---")
    quantity = int(input("Nhập số lượng mua: "))
    
    if quantity > inventory_stock:
        print("Không đủ mặt hàng để bán !")
        return
        
    price = float(input("Nhập đơn giá ($): "))

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    provisional_money = quantity * price
    print(f"Tạm tính: ${provisional_money:.1f}")

    if provisional_money >= 1000:
        discount = provisional_money * 0.1
        after_discount = provisional_money - discount 
        print(f"Giảm giá (10%): ${discount:.1f}")
    else:
        discount = 0
        after_discount = provisional_money
        print(f"Giảm giá (0%): ${discount:.1f}")

    vat_amount = after_discount * 0.08
    total_payment = after_discount + vat_amount
    
    print(f"Thuế VAT (8%): ${vat_amount:.1f}")
    print(f"Tổng thanh toán: ${total_payment:.1f}")
    
    inventory_stock -= quantity
    print("Đã bán thành công!")

while True:
    print(f"""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
""")
    choice = int(input("Chọn chức năng (1-4): "))

    match choice:
        case 1:
            add_stock()
        case 2:
            calculate_final_price()
        case 3:
            print_report()
        case 4:
            print("Thoát chương trình !!")
            break
        case _:
            print("Nhập lại lựa chọn !!")

