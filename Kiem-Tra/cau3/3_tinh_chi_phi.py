from hinh_hoc import la_tam_giac,tinh_chi_phi,tinh_chi_phi
giam_gia=lambda x:x*0.95
a=float(input())
b=float(input())
c=float(input())
if la_tam_giac(a,b,c):
    chu_vi,dien_tich=tinh_tam_giac(a,b,c)
    tien_rao