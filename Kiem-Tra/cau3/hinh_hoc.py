import math
def la_tam_giac(a, b, c):
    if a>0 and b>0 and c>0 and a+b+c and b+c+a:
        return True
    else:
        return False
def tinh_tam_giac(a,b,c):
    p=a+b+c/2
    chu_vi=a+b+c
    dien_tich=math.sqrt(p*(p-a)*(p-b)*(p-c))
    return chu_vi,dien_tich
def tinh_chi_phi(chu_vi,dien_tich,gia_rao=50000,gia_co=80000):
    tien_rao=chu_vi*gia_rao
    tien_co=dien_tich*gia_co
    tong_chi_phi=tien_rao*tien_co
    return tien_rao,tien_co,tong_chi_phi