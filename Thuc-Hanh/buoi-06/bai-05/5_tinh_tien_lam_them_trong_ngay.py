def tinh_luong(so_gio, don_gia, he_so_tang_ca=1.5):

    def tinh_tien_tang_ca(gio_tang_ca):
        return gio_tang_ca * don_gia * he_so_tang_ca

    gio_thuong = min(so_gio, 8)
    gio_tang_ca = max(so_gio - 8, 0)

    tien_thuong = gio_thuong * don_gia
    tien_tang_ca = tinh_tien_tang_ca(gio_tang_ca)
    tong_tien = tien_thuong + tien_tang_ca

    return tien_thuong, tien_tang_ca, tong_tien


so_gio = float(input("Nhap so gio lam: "))
don_gia = float(input("Nhap don gia moi gio: "))

a, b, c = tinh_luong(so_gio, don_gia)

print(f"{a:.0f}")
print(f"{b:.0f}")
print(f"{c:.0f}")

print(tinh_luong(so_gio, don_gia, 2))