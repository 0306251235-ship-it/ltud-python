tong = 0
dem = 0

while True:
 diem = float(input())

 if diem == -1:
  break

if diem >= 0 and diem <= 10:
 tong += diem
 dem += 1

if dem == 0:
 print("Khong co")
else:
 print(dem)
 print("{:.2f}".format(tong / dem))