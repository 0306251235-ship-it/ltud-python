so_phut = int(input("Nhap so phut da hoc: "))
muc_tieu = int(input("Nhap so phut muc tieu: "))

phan_tram = lambda a, b: min(a / b * 100, 100)

print(f"{phan_tram(so_phut, muc_tieu):.2f}%")