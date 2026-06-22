class CourseRegistration():
    def __init__(self, id, student_name, course_name, tuition_fee, discount, extra_fee):
        self.id = id
        self.student_name = student_name
        self.course_name = course_name
        self.tuition_fee = tuition_fee
        self.discount = discount
        self.extra_fee = extra_fee
        self.total_fee = 0
        self.fee_type = ""

    def calculate_total_fee(self):
        self.total_fee = self.tuition_fee - self.discount + self.extra_fee
        if self.total_fee < 0:
            self.total_fee = 0

    def classify_fee(self):
        if self.total_fee < 3000000:
            self.fee_type = "Thấp"
        elif self.total_fee < 7000000:
            self.fee_type = "Trung bình"
        elif self.total_fee < 15000000:
            self.fee_type = "Cao"
        else:
            self.fee_type = "Rất cao"


class CourseRegistrationManager():
    def __init__(self):
        self.registrations = []

    def add_registration(self):
        id = input("Nhập vào mã đăng ký: ")

        if id == "":
            print("Mã đăng ký không được để trống!")
            return

        for registration in self.registrations:
            if registration.id == id:
                print("Mã đăng ký đã tồn tại!")
                return

        student_name = input("Nhập họ và tên của học viên: ")
        if student_name == "":
            print("Họ tên không được để trống!")
            return

        course_name = input("Nhập tên của khóa học: ")
        if course_name == "":
            print("Tên khóa học không được để trống!")
            return

        tuition_fee = float(input("Nhập học phí gốc: "))
        discount = float(input("Nhập vào số tiền được giảm giá: "))
        extra_fee = float(input("Nhập vào phụ phí khóa học: "))

        if tuition_fee < 0 or discount < 0 or extra_fee < 0:
            print("Các khoản tiền không được âm!")
            return

        if discount > tuition_fee:
            print("Giảm giá không được lớn hơn học phí!")
            return

        new_registration = CourseRegistration(id, student_name, course_name, tuition_fee, discount, extra_fee)
        new_registration.calculate_total_fee()
        new_registration.classify_fee()

        self.registrations.append(new_registration)
        print("Thông báo: Thêm đăng ký khóa học thành công!")

    def show_all(self):
        if len(self.registrations) == 0:
            print("Danh sách đăng ký khóa học đang rỗng!")
            return

        print("--- DANH SÁCH ĐĂNG KÝ KHÓA HỌC ---")
        print(f"{'Mã đăng ký':<10} | {'Họ tên':<20} | {'Tên khóa học':<20} | {'Học phí gốc':<12} | {'Giảm giá':<10} | {'Phụ phí':<10} | {'Tổng học phí':<15} | {'Phân loại':<12}")

        for registration in self.registrations:
            print(f"{registration.id:<10} | {registration.student_name:<20} | {registration.course_name:<20} | {registration.tuition_fee:<12} | {registration.discount:<10} | {registration.extra_fee:<10} | {registration.total_fee:<15} | {registration.fee_type:<12}")

    def update_registration(self):
        update_id = input("Nhập mã đăng kí cần cập nhật: ")

        for registration in self.registrations:
            if registration.id == update_id:
                registration.tuition_fee = float(input("Nhập học phí gốc cần sửa: "))
                registration.discount = float(input("Nhập số tiền giảm giá cần cập nhật: "))
                registration.extra_fee = float(input("Nhập phụ phí khóa học cần sửa: "))

                registration.calculate_total_fee()
                registration.classify_fee()

                print("Cập nhật học phí thành công!")
                return

        print("Không tìm thấy đăng ký khóa học cần cập nhật!")

    def delete_registration(self):
        delete_id = input("Nhập mã đăng ký cần xóa: ")

        for registration in self.registrations:
            if registration.id == delete_id:
                confirm = input("Bạn có chắc muốn xóa đăng ký khóa học này không? (Y/N): ")

                if confirm == "Y" or confirm == "y":
                    self.registrations.remove(registration)
                    print("Xóa đăng ký khóa học thành công!")
                elif confirm == "N" or confirm == "n":
                    print("Đã hủy thao tác xóa!")
                else:
                    print("Lựa chọn không hợp lệ!")
                return

        print("Không tìm thấy đăng ký khóa học cần xóa!")

    def search_registration(self):
        keyword = input("Nhập từ khóa tìm kiếm: ").lower()

        found = False

        for registration in self.registrations:
            if keyword in registration.student_name.lower() or keyword in registration.course_name.lower():
                print(f"{registration.id} - {registration.student_name} - {registration.course_name}")
                found = True

        if found == False:
            print("Không tìm thấy đăng ký khóa học phù hợp!")


main = CourseRegistrationManager()

while True:
    print('''
================ MENU ================
1. Hiển thị danh sách đăng ký khóa học
2. Thêm đăng ký khóa học mới
3. Cập nhật học phí
4. Xóa đăng ký khóa học
5. Tìm kiếm đăng ký
6. Thoát
=====================================
''')

    choice = int(input("Nhập lựa chọn của bạn: "))

    match choice:
        case 1:
            main.show_all()

        case 2:
            main.add_registration()

        case 3:
            main.update_registration()

        case 4:
            main.delete_registration()

        case 5:
            main.search_registration()

        case 6:
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý khóa học!")
            break

        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại")