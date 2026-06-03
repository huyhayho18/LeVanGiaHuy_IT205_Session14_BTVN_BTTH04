student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "current_points": 800,  # Giữ cấu trúc đề bài cung cấp
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def find_student(records, student_id):
    id = str(student_id).strip().upper()
    for student in records:
        if student["student_id"] == id:
            return student
    return None

def is_valid_float(input_str):
    input_str = input_str.strip()
    if not input_str:
        return False
    if input_str[0] == "-":
        input_str = input_str[1:]
        
    if "." in input_str:
        parts = input_str.split(".")
        if len(parts) == 2:
            if (parts[0].isdigit() or parts[0] == "") and parts[1].isdigit():
                return True
    elif input_str.isdigit():
        return True  
    return False

def display_grades(records):
    if not records:
        print(">> Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("\n" + "-"*15 + " BẢNG ĐIỂM SINH VIÊN " + "-"*15)
    for index, student in enumerate(records, 1):
        avg = calculate_average(student)
        if avg >= 8.0:
            xep_loai = "Giỏi"
        elif avg >= 6.5:
            xep_loai = "Khá"
        elif avg >= 5.0:
            xep_loai = "Trung bình"
        else:
            xep_loai = "Yếu"

        print(f"{index}. [{student['student_id']}] {student['name']} | Toán: {student['math']} | Lý: {student['physics']} | Hóa: {student['chemistry']} | ĐTB: {avg} - {xep_loai}")
    print("-" * 51)

def update_student_score(records):
    raw_id = input("Nhập mã sinh viên cần cập nhật: ")
    student = find_student(records, raw_id)
    if student is None:
        clean_id = raw_id.strip().upper()
        print(f">> Lỗi: Không tìm thấy sinh viên mang mã {clean_id} trong hệ thống!")
        return
    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
    subject_choice = input("Lựa chọn (1-3): ").strip()
    if subject_choice == "1":
        subject_key = "math"
        subject_name = "Toán"
    elif subject_choice == "2":
        subject_key = "physics"
        subject_name = "Lý"
    elif subject_choice == "3":
        subject_key = "chemistry"
        subject_name = "Hóa"
    else:
        print(">> Lỗi: Lựa chọn môn học không đúng quy định!")
        return
    score_str = input("Nhập điểm mới: ").strip()
    if not is_valid_float(score_str):
        print(">> Lỗi: Điểm số không hợp lệ. Vui lòng nhập lại số!")
        return
        
    new_score = float(score_str)
    if new_score < 0.0 or new_score > 10.0:
        print(">> Lỗi: Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        return
    student[subject_key] = new_score
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{student['name']}' thành {new_score:.1f}.")

def generate_report(records):
    if not records:
        print(">> Hệ thống chưa có dữ liệu sinh viên.")
        return
    total_students = len(records)
    passed_count = 0
    failed_count = 0

    for student in records:
        dtb = calculate_average(student)
        if dtb >= 5.0:
            passed_count += 1
        else:
            failed_count += 1
    passed_percentage = (passed_count / total_students) * 100
    failed_percentage = (failed_count / total_students) * 100

    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed_count} sinh viên (Chiếm {passed_percentage:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed_count} sinh viên (Chiếm {failed_percentage:.2f}%)")

def find_valedictorian(records):
    if not records:
        print(">> Hệ thống chưa có dữ liệu sinh viên.")
        return
    valedictorian = records[0]
    max_dtb = calculate_average(valedictorian)

    for student in records:
        current_dtb = calculate_average(student)
        if current_dtb > max_dtb:
            max_dtb = current_dtb
            valedictorian = student
    print(f" Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f" Điểm Trung Bình: {max_dtb:.2f}")
    print(" Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")

if __name__ == "__main__":
    while True:
        choice = int(input("""
        ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
        1. Xem bảng điểm và học lực
        2. Cập nhật điểm thi sinh viên
        3. Báo cáo thống kê (Đỗ/Trượt)
        4. Tìm sinh viên Thủ khoa
        5. Thoát chương trình
        ======================================================
        Chọn chức năng (1-5): """))

        match choice:
            case 1:
                display_grades(student_records)
            case 2:
                update_student_score(student_records)
            case 3:
                generate_report(student_records)
            case 4:
                find_valedictorian(student_records)
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            case _:
                print("Vui lòng nhập lại (1-5)")
