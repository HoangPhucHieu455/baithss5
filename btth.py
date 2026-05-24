num_employees = int(input("Nhập số lượng nhân viên: "))

for i in range(num_employees):
    name = input(f"Nhập tên nhân viên {i+1}: ")
    days = int(input(f"Nhập số ngày làm việc trong tháng của {name}: "))

    if days < 0 or days > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if days == 0:
        print(f"{name}: Nhân viên nghỉ toàn bộ tháng")
        continue

    print(f"{name}: Biểu đồ ngày làm việc")
    for r in range(days):
        for c in range(1):
            print("*", end="")
        print()

    if days >= 18:
        print(f"{name}: Làm việc chăm chỉ")
    elif days < 10:
        print(f"{name}: Làm việc ít")
    else:
        print(f"{name}: Làm việc bình thường")
