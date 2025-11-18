# Yêu cầu người dùng nhập vào một số nguyên
n = int(input("Nhập một số nguyên: "))

# Kiểm tra số âm hay số dương
if n > 0:
    print("Số vừa nhập là số dương")
elif n < 0:
    print("Số vừa nhập là số âm")
else:
    print("Số vừa nhập là số 0")
