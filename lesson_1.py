# Phân tích lỗi - Lỗi Tính Toán Hóa Đơn Mua Hàng
# 1. Theo định nghĩa hàm def calculate_final_price(price, discount, shipping_fee), khi gọi:
# calculate_final_price(100000, 15000, 0.1) thì:

# Giá trị 15000 được gán cho tham số discount.
# Giá trị 0.1 được gán cho tham số shipping_fee.

# 2. Việc gán sai tham số dẫn đến công thức bị sai hoàn toàn:
# total = price - (price * discount) + shipping_fee
# → total = 100000 - (100000 * 15000) + 0.1
# Phép nhân 100000 * 15000 = 1.500.000.000 (rất lớn) khiến kết quả trở thành số âm khổng lồ:
# 100000 - 1.500.000.000 + 0.1 ≈ -1.499.999.899,9 (gần với kết quả -1499999999.9 hiển thị).
# 3. Dòng final_payment = order_total + 5000 gây lỗi TypeError vì order_total có kiểu dữ liệu là NoneType, không thể cộng với số nguyên (int).
# 4. Biến order_total đang mang giá trị None.
# Lý do: Hàm calculate_final_price chỉ có lệnh print(), không có lệnh return. Trong Python, hàm không có return sẽ tự động trả về None.
# 5. Sự khác biệt:

# print(total): Chỉ in giá trị ra màn hình (console), không trả về kết quả cho phần code gọi hàm.
# return total: Trả về giá trị thực sự của phép tính để các lệnh khác (như gán vào order_total hoặc tiếp tục tính toán) có thể sử dụng được.

# 6. Cần sửa hàm calculate_final_price bằng cách:

# Thêm lệnh return total ở cuối hàm (sau khi tính xong).
# (Tùy chọn nhưng nên làm) Sử dụng tham số mặc định hoặc kiểm tra thứ tự tham số rõ ràng hơn khi gọi hàm để tránh nhầm lẫn positional arguments.


# Tóm tắt khung phân tích lỗi:
# Chương trình sai do 2 nguyên nhân chính:

# Truyền sai thứ tự tham số (positional arguments) → tính toán sai kết quả (số âm khổng lồ).
# Hàm không có return → trả về None dẫn đến TypeError khi cộng thêm phí đóng gói.

# Cần khắc phục cả thứ tự tham số và thay print bằng return để hàm hoạt động đúng.

# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(price = 100000, shipping_fee = 15000, discount = 0.1)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = f"{order_total + 5000:,}"


print("Khách hàng cần thanh toán:", final_payment)
