def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return gia_goc * 0.5
    elif tuoi >= 60:
        return gia_goc * 0.7
    else:
        return gia_goc
tuoi = int(input())
gia_goc_moi = int(input())

ve_1 = tinh_gia_ve(tuoi)
ve_2 = tinh_gia_ve(tuoi, gia_goc_moi)

print(int(ve_1))
print(int(ve_2))