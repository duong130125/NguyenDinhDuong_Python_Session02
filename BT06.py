# Nhập vào một số nguyên dương
n = int(input("Nhập số nguyên dương n: "))

# Tính giai thừa n!
giai_thua = 1

for i in range(1, n + 1):
    giai_thua *= i

# In kết quả
print(f"{n}! =", giai_thua)
