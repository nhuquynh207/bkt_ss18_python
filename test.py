students = [{"id": "SV001", "name": "Nguyen Van A", "math_score": 8.5, "physic_score": 7.0, "chemis_score": 9.0, "avg_score": 8.17, "ranking": "Gioi"},
    {"id": "SV002", "name": "Tran Thi B", "math_score": 6.0, "physic_score": 5.5, "chemis_score": 6.5, "avg_score": 6.00, "ranking": "Trung binh"},
    {"id": "SV003", "name": "Le Van C", "math_score": 4.0, "physic_score": 5.0, "chemis_score": 4.5, "avg_score": 4.50, "ranking": "Yeu"}]

def avg_score(math,physic,chemistry):
    return round((math+physic+chemistry)/3,2)

def display_students(student_list):
    print("\n===== DANH SÁCH HỌC VIÊN =====")
    print("-" * 85)
    for student in student_list:
        print("{id:<6} | {name:<25} | {math_score:<4} | {physic_score:<4} | {chemis_score:<4} | {avg_score:<5} | {ranking:<5}".format_map(student))
    print("-" * 85)

def evaluate_rank(avg_score):
    if avg_score >= 8.0:
        return "Gioi"
    elif avg_score >= 6.5:
        return "Kha"
    elif avg_score >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"
    
def find_student_by_id(student_list, student_id):
    for idx, student in enumerate(student_list):
        if student["id"] == student_id:
            return idx

    return -1

def add_student(student_list):
    print("\n===== TIẾP NHẬN SINH VIÊN MỚI =====")
    id_input = input("Nhập mã sinh viên:").strip().upper()
    check_id = find_student_by_id(student_list, id_input)

    if check_id != -1:
        print("Mã học viên đã tồn tại!")
        return

    name_input = input("Nhập tên sinh viên:").strip().title()
    math_input = float(input("Nhập điểm toán:"))
    phy_input = float(input("Nhập điểm môn Lý:"))
    chemis_input = float(input("Nhập điểm môn Hóa:"))
    avg = avg_score(math_input+phy_input+chemis_input)
    rank = evaluate_rank(avg)
    new_student = {
        "id": id_input, 
         "name": name_input, 
         "math_score": math_input, 
         "physic_score": phy_input, 
         "chemis_score": chemis_input, 
         "avg_score": avg,
         "ranking":rank
    }
    student_list.append(new_student)
    print(f"Thêm sinh viên có mã ID {id_input} thành công")


def update_student(student_list):
    while True:
        find_id = input("Nhập mã sinh viên cần cập nhật:").strip().upper()
        index = find_student_by_id(student_list,find_id)
        if index == -1:
            print("Mã sinh viên không tồn tại!Nhập lại")
        else:
            print("Đã tìm thấy sinh viên có ID:",find_id)
            break
            
    upd_math = float(input("Nhập điểm toán:"))
    upd_phy = float(input("Nhập điểm Lý:"))
    upd_chemis = float(input("Nhập điểm hóa:"))
    new_avg = avg_score(upd_math,upd_phy,upd_chemis)
    new_rank = evaluate_rank(new_avg)

    student_list[index]['math_score'] = upd_math
    student_list[index]['physic_score'] = upd_phy
    student_list[index]['chemis_score'] = upd_chemis
    student_list[index]['avg_score'] = new_avg
    student_list[index]['ranking'] = new_rank

    print("Cập nhật thành công!")

def delete_student(student_list):
    while True:
        find_id = input("Nhập mã sinh viên cần xóa:").strip().upper()
        index = find_student_by_id(student_list,find_id)
        if index == -1:
            print("Mã sinh viên không tồn tại!Nhập lại")
        else:
            print("Đã tìm thấy sinh viên có ID:",find_id)
            break

    choice = input("Bạn có chắc muốn xóa (y/n):").strip().lower()
    if choice == 'n':
        print("Hủy hành động!")
    elif choice == 'y':
        student_list.pop(index)
        print(f"Xóa sinh viên có ID {find_id} thành công !")
    else:
        print("Lựa chọn ko hợp lệ!Hủy hành động")

def search_student(student_list):
    print("==== TÌM KIẾM SINH VIÊN ====")
    search = input("Tìm kiếm sinh viên theo (ID/Name):").strip().lower()
    if search == "id":
        while True:
            find_id = input("Nhập mã sinh viên cần tìm:").strip().upper()
            index = find_student_by_id(student_list,find_id)
            if index == -1:
                print("Mã sinh viên không tồn tại!Nhập lại")
            else:
                print('=== THÔNG TIN SINH VIÊN ===')
                print("{id:<6} | {name:<25} | {math_score:<4} | {physic_score:<4} | {chemis_score:<4} | {avg_score:<5} | {ranking:<5}".format_map(student_list[index]))
                break


        
    
def report(student_list):
    print("      BÁO CÁO THỐNG KÊ HỌC LỰC CUỐI KỲ       ")
    print("=============================================")
    status = {
        "Gioi": 0,
        "Kha": 0,
        "Trung binh": 0,
        "Yeu": 0
    }
    total_students = len(student_list)
    for student in student_list:
        rank = student.get("ranking")
        if rank in status:
            status[rank] += 1
    print(f"Tổng số sinh viên: {total_students}")
    print("-" * 45)
    print(f"{'Nhóm học lực':<15} | {'Số lượng':<10} | {'Tỷ lệ (%)':<10}")
    print("-" * 45)
    display_names = {
        "Gioi": "Giỏi",
        "Kha": "Khá",
        "Trung binh": "Trung bình",
        "Yeu": "Yếu"
    }
    
    for key, count in status.items():
        if total_students > 0:
            percentage = (count / total_students * 100) 
        else:
            percentage = 0
        
        print(f"{display_names[key]:<13} | {count:<10} | {percentage:<10}%")
        
    print("=============================================")


def main():
    while True:
        choice = input("""=====  Rikkei Education =====
1. Hiển thị danh sách sinh viên 
2. Tiếp nhận sinh viên 
3. Cập nhật kết quả học tập 
4. Xóa sinh viên
5. Tìm kiếm sinh viên 
6. Thống kê điểm TB 
7. Thoát
                       
Nhập lựa chọn (1-7):""")
        match choice:
            case '1':
                display_students(students)
            case '2':
                add_student(students)
            case '3':
                update_student(students)
            case '4':
                delete_student(students)
            case '5':
                search_student(students)
            case '6':
                report(students)
            case '7':
                print("Thoát hương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ !Nhập lại.")
    
main()