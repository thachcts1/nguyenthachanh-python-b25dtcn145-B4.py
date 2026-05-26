num = int(input("Nhập số lượng phiếu đăng ký: "))
if num <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(num):
        raw_data = input(f"Nhập phiếu đăng ký thứ {i+1}: ")
        parts = raw_data.split("|")
        if len(parts) < 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
        full_name = parts[0].strip().title()
        course = parts[1].strip().title()
        student_id = parts[2].strip().upper()
        email = parts[3].strip().lower()
        # Kiểm tra email
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        # Kiểm tra mã học viên
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        # Tạo mã xác nhận
        confirm = student_id + "_" + course.replace(" ", "-").upper()
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên   :", full_name)
        print("Khóa học   :", course)
        print("Mã học viên:", student_id)
        print("Email      :", email)
        print("Mã xác nhận:", confirm)
        print()

