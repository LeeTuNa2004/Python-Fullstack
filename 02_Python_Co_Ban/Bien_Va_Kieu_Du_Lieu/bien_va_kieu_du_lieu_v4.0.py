# Nhap va xuat du lieu trong Python

name = "Tuan"
age = 22

# print() hien thi du lieu ra tren Terminal
print("Name: ", name)
print("Age: ", age)

# Hien thi du lieu chuyen nghiep hon bang dinh dang chuoi f-string
# Dung f-string de chen bien vao chuoi, la cu phap de tao mot 'formatted string'
# Bien duoc dat trong {} ben trong chuoi va se duoc thay the bang gia tri cua no khi chuong trinh chay
print(f"My name is {name} and I'm {age} years old.")

# input() cho phep nhap du lieu tu ban phim
username = input("Nhap ten cua ban: ")
user_age = int(input("Nhap tuoi cua ban: "))
print(f"Ten cua ban la {username} va tuoi cua ban la {user_age}")
