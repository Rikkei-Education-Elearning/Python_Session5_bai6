# Phan tich:
# Input: so chi nhanh, so lop, so hoc vien, lua chon menu
# Output: tong hoc vien, chi nhanh dong nhat, lop duoi 10 hoc vien

# Giai phap:
# Dung while de lap menu
# Dung for de duyet chi nhanh va lop
# Dung if else de kiem tra dieu kien

# Pseudocode:
# Hien thi menu
# Neu chon 1 thi nhap du lieu va thong ke
# Neu chon 2 thi hien thi huong dan
# Neu chon 3 thi thoat
# Neu sai thi nhap lai

while True:

    print("\n1. Nhap du lieu")
    print("2. Huong dan")
    print("3. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":

        while True:
            branch_input = input("Nhap so chi nhanh: ")

            if branch_input.isdigit():
                branch_count = int(branch_input)
                break

            else:
                print("Du lieu khong hop le")

        max_students = 0
        best_branch = 0
        found_low = False

        for branch in range(1, branch_count + 1):

            while True:
                class_input = input(f"Nhap so lop cua chi nhanh {branch}: ")

                if class_input.isdigit():
                    class_count = int(class_input)
                    break

                else:
                    print("Du lieu khong hop le")

            total_students = 0

            for cls in range(1, class_count + 1):

                while True:
                    student_input = input(
                        f"Nhap so hoc vien cua chi nhanh {branch} lop {cls}: "
                    )

                    if student_input.isdigit():
                        students = int(student_input)
                        break

                    else:
                        print("So hoc vien khong hop le")

                total_students += students

                if students < 10:
                    found_low = True
                    print(
                        f"Lop duoi 10 hoc vien: Chi nhanh {branch} - Lop {cls}"
                    )

            print(f"Tong hoc vien chi nhanh {branch}: {total_students}")

            if total_students > max_students:
                max_students = total_students
                best_branch = branch

        print(f"\nChi nhanh dong hoc vien nhat: {best_branch}")
        print(f"So hoc vien: {max_students}")

        if found_low == False:
            print("Khong co lop nao duoi 10 hoc vien")

    elif choice == "2":

        print("\nHuong dan:")
        print("Nhap so theo yeu cau cua chuong trinh")
        print("Chon dung menu de su dung")

    elif choice == "3":

        print("Thoat chuong trinh")
        break

    else:
        print("Lua chon khong hop le")

