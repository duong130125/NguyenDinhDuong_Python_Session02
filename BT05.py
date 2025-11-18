# Nhập vào một số nguyên dương
n = int(input("Nhập một số nguyên dương: "))

# Chuyển số thành chuỗi để kiểm tra đối xứng
chuoi = str(n)

# Kiểm tra chuỗi có bằng với chuỗi đảo ngược hay không
if chuoi == chuoi[::-1]: # tạo chuỗi đảo ngược bằng cách sử dụng slicing
    print("Số vừa nhập là số đối xứng")
else:
    print("Số vừa nhập không phải là số đối xứng")
