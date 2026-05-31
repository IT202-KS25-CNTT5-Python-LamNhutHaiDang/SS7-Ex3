raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

# Lưu dữ liệu sau khi chuẩn hóa để phục vụ tìm kiếm
employees = []

def normalize_data():
    global employees
    employees = []

    # Tách từng nhân viên
    records = raw_data.split("|")

    for record in records:
        parts = record.split(";")

        # Làm sạch dữ liệu từng trường
        emp_id = parts[0].strip().upper()
        name = parts[1].strip().title()
        phone = parts[2].strip()
        department = parts[3].strip().upper()

        # Xử lý số điện thoại
        phone_clean = phone.replace("-", "")

        if not phone_clean.isdigit():
            phone_result = "Invalid Format"
        else:
            phone_result = "******" + phone_clean[-4:]

        employees.append({
            "id": emp_id,
            "name": name,
            "phone": phone_result,
            "department": department
        })


def show_normalized_report():
    normalize_data()

    print("\n{:<10} {:<20} {:<20} {:<15}".format(
        "ID", "HỌ TÊN", "SỐ ĐIỆN THOẠI", "PHÒNG BAN"
    ))
    print("-" * 70)

    for emp in employees:
        print("{:<10} {:<20} {:<20} {:<15}".format(
            emp["id"],
            emp["name"],
            emp["phone"],
            emp["department"]
        ))


def search_employee():
    normalize_data()

    search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()

    for emp in employees:
        if emp["id"] == search_id:
            print("\n=== KẾT QUẢ TÌM KIẾM ===")
            print("ID:", emp["id"])
            print("Họ tên:", emp["name"])
            print("SĐT:", emp["phone"])
            print("Phòng ban:", emp["department"])
            return

    print("Không tìm thấy nhân viên")


def show_raw_data():
    print("\nDỮ LIỆU GỐC:")
    print(raw_data)


# ================= MENU =================
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")  
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice == 1:
        show_raw_data()

    elif choice == 2:
        show_normalized_report()

    elif choice == 3:
        search_employee()

    elif choice == 4:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")