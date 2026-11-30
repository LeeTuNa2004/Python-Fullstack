# Kiem tra so nhap vao la so duong hay am, hoac la 0

num = int(input("Moi nhap so: "))
if num > 0:
    print(f"So '{num}' la so duong.")
elif num < 0:
    print(f"So '{num}' la so am.")
else:
    print(f"So '{num}' la so 0.")
