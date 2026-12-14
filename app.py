HOC_PHI = 80000
lop = [
 {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
 {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
 {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]
def _tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None


def dang_ky(ma_lop, ma_sv):
    item = _tim_lop(ma_lop)
    if item is None:
        return False

    if len(item["ds_sv"]) >= item["si_so"]:
        return False

    if ma_sv in item["ds_sv"]:
        return False

    item["ds_sv"].append(ma_sv)
    return True
def xem_lop():
    for item in lop:
        so_sv = len(item["ds_sv"])
        print(f"{item['ma']} - {item['ten']} | Đã đăng ký: {so_sv}/{item['si_so']}")
    return 0
def xem_lop():
    tong_hoc_phi = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        tong_hoc_phi += so_sv * HOC_PHI
        print(f"{item['ma']} - {item['ten']} | Đã đăng ký: {so_sv}/{item['si_so']}")
    return tong_hoc_phi



def chuyen_lop(ma_sv, lop_cu, lop_moi):
    obj_cu = _tim_lop(lop_cu)
    obj_moi = _tim_lop(lop_moi)

    # Một trong hai lớp không tồn tại
    if obj_cu is None or obj_moi is None:
        return False

    # Sinh viên không có trong lớp cũ
    if ma_sv not in obj_cu["ds_sv"]:
        return False

    # Lớp mới đã đủ sĩ số hoặc sinh viên đã có trong lớp mới
    if len(obj_moi["ds_sv"]) >= obj_moi["si_so"] or ma_sv in obj_moi["ds_sv"]:
        return False

    obj_cu["ds_sv"].remove(ma_sv)
    obj_moi["ds_sv"].append(ma_sv)
    return True
if __name__ == "__main__":
 print("Đăng ký lớp kỹ năng")