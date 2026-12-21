try:
    n=int(input())
    if n <100 or n >999:
        print("Dữ liệu không hợp lệ")
    else:
        tram=n//100
        chuc=(n//10)%10
        donvi=n%10
        sodao=donvi*100+chuc*10+tram
        tong=tram+chuc+donvi
        print(sodao)
        print(tong)
        if n==sodao:
            print("True")
        else:
            print("False")
        if n==tram**3+chuc**3+donvi**3:
                print("True")
        else:
             print("False")
except ValueError:
     print("Dữ liệu không hợp lệ")
        