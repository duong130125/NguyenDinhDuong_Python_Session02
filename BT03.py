# Yêu cầu người dùng nhập vào một số nguyên
n = int(input("Nhập một số nguyên: "))

# Kiểm tra chia hết cho 3 và 5
if n % 3 == 0 and n % 5 == 0:
    print("Số vừa nhập chia hết cho cả 3 và 5")
elif n % 3 == 0:
    print("Số vừa nhập chia hết cho 3")
elif n % 5 == 0:
    print("Số vừa nhập chia hết cho 5")
else:
    print("Số vừa nhập không chia hết cho 3 hoặc 5")
