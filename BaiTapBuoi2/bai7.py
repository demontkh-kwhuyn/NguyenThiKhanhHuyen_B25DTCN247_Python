
a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))

if a + b > c and a + c > b and b + c > a:
    result = "La 3 canh tam giac"
else:
    result = "Khong phai 3 canh tam giac"

print(result)
