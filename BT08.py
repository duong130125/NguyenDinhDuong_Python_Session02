# Nhập 3 cạnh của tam giác
a = int(input("Nhập cạnh a: "))
b = int(input("Nhập cạnh b: "))
c = int(input("Nhập cạnh c: "))

# Kiểm tra điều kiện để 3 cạnh tạo thành tam giác
# Tổng hai cạnh bất kỳ phải lớn hơn cạnh còn lại
if a + b > c and a + c > b and b + c > a:
    print("Là 3 cạnh tam giác")
else:
    print("Không phải 3 cạnh tam giác")
