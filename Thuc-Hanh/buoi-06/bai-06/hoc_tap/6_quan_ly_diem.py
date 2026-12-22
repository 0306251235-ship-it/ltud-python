from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

a = float(input("Nhap diem 1: "))
b = float(input("Nhap diem 2: "))
c = float(input("Nhap diem 3: "))

diem = tinh_trung_binh(a, b, c)

print(f"{diem:.2f}")
print(xep_loai(diem))