blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026",
]


def display_inventory(inventory):
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return
    print("--- DANH SÁCH KHO MÁU ---")
    print(
        f"{'Mã Túi':<7} | {'Người Hiến':<15} | {'Nhóm Máu':<5} | {'Thể Tích':<8} | Ngày Hết Hạn"
    )
    total_volume = 0
    for blood_info in inventory:
        parts = blood_info.split("-")
        bag_id = parts[0]
        name = parts[1]

        if parts[3] == "":
            blood_type = parts[2] + "-"
            volume = int(parts[-2])
            expiration_date = parts[-1]
        else:
            blood_type = parts[2]
            volume = int(parts[-2])
            expiration_date = parts[-1]

        total_volume += volume
        blood_data = {
            "bag_id": bag_id,
            "donor_name": name,
            "blood_type": blood_type,
            "volume": f"{volume} ml",
            "expiration_date": expiration_date,
        }
        print("{bag_id} | {donor_name} | {blood_type} | {volume} | {expiration_date}".format_map(blood_data ))
    print(f"Tổng thể tích máu trong kho: {total_volume} ml")


def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")

    while True:
        bag_id = input("Nhập mã túi máu mới: ").strip().upper()
        if bag_id == "":
            print("Lỗi: Mã túi máu không được để trống!")
            continue
        found = False
        for blood_bag in inventory:
            if blood_bag.split("-")[0] == bag_id:
                print(f"Lỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
                found = True
                break
        if found == False:
            break

    while True:
        name = input("Nhập tên người hiến: ").strip().title()
        if name == "":
            print("Lỗi: Tên người hiến không được để trống!")
            continue
        else:
            break

    while True:
        blood_list = ["O+", "O-", "A+", "A-", "AB+", "AB-", "B+", "B-"]
        blood_type = input("Nhập nhóm máu: ").strip().upper()
        if blood_type not in blood_list:
            print("Nhóm máu nhập vào ko hợp lệ! Vui lòng nhập lại!")
        else:
            break

    while True:
        volume = input("Nhập thể tích (ml): ").strip()
        if not volume.isdigit() or int(volume) <= 0:
            print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        else:
            break

    while True:
        expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
        if expiry_date == "":
            print("Ngày hết hạn không được để trống!")
        else:
            break

    new_blood_bag = "-".join([bag_id, name, blood_type, volume, expiry_date])
    inventory.append(new_blood_bag)

    print(f"Thành công: Đã nhập túi máu {bag_id} vào kho!")
    print("Dữ liệu được lưu:")
    print(new_blood_bag)


def update_expiry(inventory):
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    while True:

        bag_id_update = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
        if bag_id_update == "":
            print("Lỗi: Mã túi máu không được để trống!")
        else:
            break

    for index in range(len(inventory)):
        parts = inventory[index].split("-")
        if parts[0] == bag_id_update:
            while True:
                new_expiry = input("Nhập ngày hết hạn mới: ").strip()
                if new_expiry == "":
                    print("Ngày hết hạn không được để trống!")
                else:
                    break
    
            parts[-1] = new_expiry
            inventory[index] = "-".join(parts)

            print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id_update}!")
            return
    print(f"Lỗi: Không tìm thấy túi máu {bag_id_update} trong kho!")


def remove_blood_bag(inventory):
    print("--- XUẤT / HỦY TÚI MÁU ---")

    while True:
        bag_id_delete = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
        if bag_id_delete == "":
            print("Lỗi: Mã túi máu không được để trống!")
        else:
            break
    for index in range(len(inventory)):

        if inventory[index].split("-")[0] == bag_id_delete:
            inventory.pop(index)
     
            print(f"Thành công: Đã xuất túi máu {bag_id_delete} khỏi kho!")
            return
    print(f"Lỗi: Không tìm thấy túi máu {bag_id_delete} trong kho!")

def main():
    while True:
        print("""=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
    1. Xem danh sách túi máu trong kho
    2. Nhập túi máu mới
    3. Gia hạn / Sửa ngày hết hạn
    4. Xuất / Hủy túi máu
    5. Thoát chương trình 
======================================== """)
        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()