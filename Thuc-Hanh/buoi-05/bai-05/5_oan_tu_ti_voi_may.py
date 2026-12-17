import random
def may_chon():
    return random.choice(["keo", "bua", "bao"])


def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif nguoi == "keo" and may == "bao":
        return "Thắng"
    elif nguoi == "bua" and may == "keo":
        return "Thắng"
    elif nguoi == "bao" and may == "bua":
        return "Thắng"
    else:
        return "Thua"
nguoi = input()

if nguoi != "keo" and nguoi != "bua" and nguoi != "bao":
    print("Không hợp lệ")
else:
    may = may_chon()
    ket_qua = xac_dinh_ket_qua(nguoi, may)

    print("Máy chọn:", may)
    print(ket_qua)
