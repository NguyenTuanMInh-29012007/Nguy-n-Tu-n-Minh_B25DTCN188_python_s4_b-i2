total_price = 0
count = 0

for item in range(1,8):
    revenue = int(input(f"Nhập doanh thu Ngày {item}: "))

    # Đếm số ngày đạt doanh thu >= 5000000
    if revenue >= 5000000:
        count += 1

    # Tổng doanh thu
    total_price += revenue


# Doanh thu trung bình
avg_price = total_price / 7


print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tổng doanh thu cả tuần: ", total_price , "VND")
print("Doanh thu trung bình mỗi ngày: ", avg_price , "VND")
print("Số ngày đạt doanh thu (>= 5.000.000 VND): ", count ,"ngày")