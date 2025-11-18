a = int(input("Nhập a: "))
b = int(input("Nhập b: "))

print(f"Các số nguyên tố trong đoạn [{a}, {b}] là:")

for n in range(a, b + 1):
    if n < 2:
        continue  # bỏ qua số < 2
    la_nt = True   # giả sử n là số nguyên tố

    # kiểm tra xem n có ước từ 2 đến n-1 không
    for i in range(2, n):
        if n % i == 0:
            la_nt = False
            break

    if la_nt:
        print(n, end=" ")
