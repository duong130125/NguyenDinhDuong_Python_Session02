# Yêu cầu người dùng nhập vào một số nguyên dương N
N = int(input("Nhập N = "))

# Khởi tạo biến tổng
tong = 0

# Sử dụng vòng lặp để cộng dồn các số từ 1 đến N
for i in range(1, N + 1):
    tong += i

# In kết quả
print("Tổng =", tong)
