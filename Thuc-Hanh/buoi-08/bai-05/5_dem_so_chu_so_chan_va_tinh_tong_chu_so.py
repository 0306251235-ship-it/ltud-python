def thong_ke_chu_so(n):
    dem = 0
    tong = 0

    if n == 0:
      return 1, 0

    while n > 0:
     cs = n % 10

     if cs % 2 == 0:
      dem += 1

     tong += cs
     n //= 10

    return dem, tong

n = int(input())

dem, tong = thong_ke_chu_so(n)

print(dem)
print(tong)
