# Hằng số ngưỡng sĩ số thấp
NGUONG_SI_SO_THAP = 10

while True:
    print("\n=== MENU ===")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    while True:
        try:
            choice = int(input("Chọn chức năng (1-3): "))
            if choice in [1, 2, 3]:
                break
            else:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")

    if choice == 1:
        while True:
            try:
                so_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))
                if so_chi_nhanh > 0:
                    break
                else:
                    print("Số chi nhánh phải lớn hơn 0. Nhập lại.")
            except ValueError:
                print("Vui lòng nhập số nguyên.")

        branch_data = []  
        totals = []       

        for branch_idx in range(1, so_chi_nhanh + 1):
            print(f"\n--- Chi nhánh {branch_idx} ---")

            while True:
                try:
                    so_lop = int(input("Nhập số lớp học: "))
                    if so_lop > 0:
                        break
                    else:
                        print("Số lớp phải lớn hơn 0. Nhập lại.")
                except ValueError:
                    print("Vui lòng nhập số nguyên.")

            class_sizes = []   
            total_branch = 0

            for class_idx in range(1, so_lop + 1):
                while True:
                    try:
                        students = int(input(f"  Nhập sĩ số lớp {class_idx}: "))
                        if students >= 0:
                            break
                        else:
                            print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                    except ValueError:
                        print("Vui lòng nhập số nguyên.")

                class_sizes.append(students)
                total_branch += students

            branch_data.append(class_sizes)
            totals.append(total_branch)

        print("\n========== BÁO CÁO THỐNG KÊ ==========")

        for idx, total in enumerate(totals, start=1):
            print(f"Chi nhánh {idx}: {total} học viên")

        max_total = max(totals)
        max_branch = totals.index(max_total) + 1
        print(f"Chi nhánh có tổng số học viên cao nhất: Chi nhánh {max_branch} ({max_total} học viên)")

        found_low = False
        print("Các lớp có sĩ số dưới 10 học viên:")
        for branch_idx, class_list in enumerate(branch_data, start=1):
            for class_idx, students in enumerate(class_list, start=1):
                if students < NGUONG_SI_SO_THAP:
                    print(f"  Chi nhánh {branch_idx} - Lớp {class_idx}: {students} học viên")
                    found_low = True

        if not found_low:
            print("  Không có lớp nào dưới 10 học viên.")

    elif choice == 2:
        print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
        print("1. Chọn chức năng 1 để nhập dữ liệu:")
        print("   - Nhập số chi nhánh, sau đó nhập số lớp và sĩ số từng lớp.")
        print("   - Hệ thống sẽ tính tổng học viên mỗi chi nhánh, tìm chi nhánh cao nhất,")
        print("     và liệt kê các lớp có sĩ số dưới 10 học viên.")
        print("2. Chọn chức năng 2 để xem hướng dẫn này.")
        print("3. Chọn chức năng 3 để thoát chương trình.")
        print("Lưu ý: Số học viên không được âm, nếu nhập sai sẽ yêu cầu nhập lại.")

    else: 
        print("Thoát chương trình")
        break