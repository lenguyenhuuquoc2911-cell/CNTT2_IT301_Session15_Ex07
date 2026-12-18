"""Gom chuyến đi Xanh SM theo quận cho bảng điều phối khung giờ cao điểm."""


def group_by_district(trips, districts):
    # trips: list các cặp (mã chuyến, quận đón khách); districts: list quận cần hiển thị.
    # Trả dict: mỗi quận trong districts (đúng thứ tự, kể cả quận chưa có chuyến) -> list mã chuyến
    # theo thứ tự trong trips; chuyến ở quận ngoài districts gom vào khóa "Khác" (chỉ có khi có ít nhất một chuyến).
    groups = {district: [] for district in districts}  # Sửa: tạo list riêng cho mỗi quận thay vì dict.fromkeys dùng chung 1 list
    for code, district in trips:
        if district in groups:
            groups[district].append(code)
        else:
            groups.setdefault("Khác", []).append(code)  # Sửa: nối thêm vào list "Khác" thay vì ghi đè bằng [code]
    return groups


def busiest(groups):
    # Quận có nhiều chuyến nhất; bằng nhau thì lấy quận đứng trước. groups rỗng thì trả None.
    if not groups:
        return None
    # Sửa: duyệt từng cặp (quận, list chuyến) để so sánh số chuyến len(trip_list) thay vì len(tên quận)
    best_district = None
    best_count = -1
    for district, trip_list in groups.items():
        if len(trip_list) > best_count:  # Dùng '>' để giữ quận đứng trước khi số chuyến bằng nhau
            best_count = len(trip_list)
            best_district = district
    return best_district


if __name__ == "__main__":
    trips = [("CX101", "Ba Đình"), ("CX102", "Cầu Giấy"), ("CX103", "Ba Đình"), ("CX104", "Long Biên"),
             ("CX105", "Cầu Giấy"), ("CX106", "Ba Đình"), ("CX107", "Gia Lâm")]
    groups = group_by_district(trips, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
    for district in groups:
        print(district, "->", groups[district])
    print("Đông nhất:", busiest(groups))