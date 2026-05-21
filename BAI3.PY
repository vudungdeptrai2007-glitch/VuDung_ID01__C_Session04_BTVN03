print("--- HỆ THỐNG KIỂM TOÁN CA RIKKEI STORE ---")

# Nhập số lượng hóa đơn
bill_count = int(input("Nhập số lượng hóa đơn trong ca: "))

# Nhập hóa đơn đầu tiên để khởi tạo Max và Min
first_bill = int(input("Nhập giá trị hóa đơn thứ 1: "))

max_bill = first_bill
min_bill = first_bill

# Vòng lặp nhập các hóa đơn còn lại
for i in range(2, bill_count + 1):

    bill_value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    # Kiểm tra hóa đơn lớn nhất
    if bill_value > max_bill:
        max_bill = bill_value

    # Kiểm tra hóa đơn nhỏ nhất
    if bill_value < min_bill:
        min_bill = bill_value

# In kết quả
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print("Hóa đơn có giá trị cao nhất:", max_bill, "VND")
print("Hóa đơn có giá trị thấp nhất:", min_bill, "VND")