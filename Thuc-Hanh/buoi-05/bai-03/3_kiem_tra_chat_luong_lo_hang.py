def phan_tich_lo_hang(tong_so, so_loi):
    so_dat = tong_so - so_loi
    ti_le = so_loi / tong_so * 100
    if ti_le <= 5:
        ket_qua = True
    else:
        ket_qua = False

    return so_dat, ti_le, ket_qua
tong_so = int(input())

so_loi = int(input())

so_dat, ti_le, ket_qua = phan_tich_lo_hang(tong_so, so_loi)

print(so_dat)
print(f"{ti_le:.2f}%")

if ket_qua:
    print("Đạt yêu cầu")
else:
    print("Không đạt yêu cầu")
