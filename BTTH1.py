invoice = int(input("Nhập tổng tiền hoá đơn ban đầu: "))

print("--- HOÁ ĐƠN THANH TOÁN REKKEI STORE")

if (invoice >= 500000):
    discount = invoice - (invoice * 0.9)
else:
    discount = 0

total_money = invoice - discount
print(f"Số tiền được giảm giá: ", discount, "VNĐ")

print(f"Tổng tiền khách phải trả: ", total_money, "VNĐ")