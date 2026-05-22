# Cau 1
price = float(input("Nhập đơn giá sản phẩm: "))
quantity = int(input("Nhập số lượng mua: "))
total_price = price * quantity
if total_price >= 1_000_000:
    total_price = total_price * 0.9
    print("Bạn được giảm giá 10%!")
print(f"Tổng số tiền cần thanh toán: {total_price}")

# Cau 2
password = 123456
count = 0

while count < 3:
    log_in = int(input("Vui lòng nhập mật khẩu: "))
    if log_in == password:
        print("Đăng nhập thành công")
        break
    else:
        count += 1
    
    if count < 3:
        print("Mật khẩu sai, vui lòng nhập lại!")
    else:
        print("Tài khoản đã bị khóa!")

# Cau 3
total_product = 0
box = 0
while True:
    quantity_product = int(input("Nhập số lượng sản phẩm: "))
    if quantity_product < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    elif quantity_product == 0:
        print("Đã kiểm đếm xong")
        break
    else:
        total_product = total_product + quantity_product
        box += 1
print(f"Tổng số thùng hàng hợp lệ đã đếm: {box}")
print(f"Tổng số lượng sản phẩm thu được: {total_product}")        
