from abc import ABC, abstractmethod

class AbstractUser(ABC):
    @abstractmethod
    def get_role(self):
        pass


class Student(AbstractUser):
    def __init__(self, student_id: str, name: str, theory: float, practice: float, project: float):
        self.__id = student_id
        self.__name = name
        self.__theory_score = theory
        self.__practice_score = practice
        self.__project_score = project
        self.__final_score = 0.0
        self.__academic_rank = "Yếu"
        self.calculate_final_score()
        self.classify_academic_rank()

    def get_role(self):
        return "Sinh viên"

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def theory_score(self):
        return self.__theory_score

    @theory_score.setter
    def theory_score(self, value: float):
        self.__theory_score = value
        self.calculate_final_score()
        self.classify_academic_rank()

    @property
    def practice_score(self):
        return self.__practice_score

    @practice_score.setter
    def practice_score(self, value: float):
        self.__practice_score = value
        self.calculate_final_score()
        self.classify_academic_rank()

    @property
    def project_score(self):
        return self.__project_score

    @project_score.setter
    def project_score(self, value: float):
        self.__project_score = value
        self.calculate_final_score()
        self.classify_academic_rank()

    @property
    def final_score(self):
        return self.__final_score

    @property
    def academic_rank(self):
        return self.__academic_rank

    def calculate_final_score(self):
        self.__final_score = (self.__theory_score * 0.2) + (self.__practice_score * 0.3) + (self.__project_score * 0.5)

    def classify_academic_rank(self):
        if self.__final_score < 5.0:
            self.__academic_rank = "Yếu"
        elif self.__final_score < 7.0:
            self.__academic_rank = "Trung bình"
        elif self.__final_score < 8.5:
            self.__academic_rank = "Khá"
        else:
            self.__academic_rank = "Giỏi"

    def show_info(self):
        print(f"{self.__id:<8} | {self.__name:<20} | {self.__theory_score:<14.1f} | {self.__practice_score:<14.1f} | {self.__project_score:<10.1f} | {self.__final_score:<13.1f} | {self.__academic_rank:<8}")


class StudentManager:
    def __init__(self):
        self.students = []

    def _validate_score(self, prompt: str) -> float:
        while True:
            try:
                score = float(input(prompt))
                if 0.0 <= score <= 10.0:
                    return score
                print("Lỗi: Điểm số phải nằm trong khoảng từ 0.0 đến 10.0!")
            except ValueError:
                print("Lỗi: Định dạng điểm không hợp lệ! Vui lòng nhập số thực.")

    def _validate_string(self, prompt: str) -> str:
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print("Lỗi: Nội dung nhập vào không được để trống!")

    def add_student(self):
        print("\n--- NHẬP THÔNG TIN SINH VIÊN MỚI ---")
        while True:
            student_id = self._validate_string("Mã SV: ")
            exists = any(s.id == student_id for s in self.students)
            if not exists:
                break
            print("Lỗi: Mã SV này đã tồn tại trong hệ thống!")

        name = self._validate_string("Họ tên: ")
        theory = self._validate_score("Điểm lý thuyết: ")
        practice = self._validate_score("Điểm thực hành: ")
        project = self._validate_score("Điểm đồ án: ")

        new_student = Student(student_id, name, theory, practice, project)
        self.students.append(new_student)
        print("Thêm sinh viên và tính điểm tự động thành công!")

    def show_all(self):
        if not self.students:
            print("\nDanh sách trống! Hiện chưa có sinh viên nào trong hệ thống.")
            return

        print("\n" + "="*95)
        print(f"{'Mã SV':<8} | {'Họ tên':<20} | {'Điểm Lý Thuyết':<14} | {'Điểm Thực Hành':<14} | {'Điểm Đồ Án':<10} | {'Điểm Tổng Kết':<13} | {'Học Lực':<8}")
        print("-"*95)
        for student in self.students:
            student.show_info()
        print("="*95)

    def update_student(self):
        print("\n--- CẬP NHẬT THÔNG TIN SINH VIÊN ---")
        student_id = input("Nhập mã sinh viên cần cập nhật: ").strip()
        
        for student in self.students:
            if student.id == student_id:
                print(f"Đã tìm thấy sinh viên: {student.name}")
                student.theory_score = self._validate_score("Nhập điểm lý thuyết mới: ")
                student.practice_score = self._validate_score("Nhập điểm thực hành mới: ")
                student.project_score = self._validate_score("Nhập điểm đồ án mới: ")
                print("Cập nhật và tính toán lại điểm thành công!")
                return
        
        print("Lỗi: Không tìm thấy sinh viên có mã trên trong hệ thống!")

    def delete_student(self):
        print("\n--- XÓA SINH VIÊN ---")
        student_id = input("Nhập mã sinh viên cần xóa: ").strip()

        for student in self.students:
            if student.id == student_id:
                print(f"Đã tìm thấy sinh viên: {student.name}")
                confirm = input("Bạn có chắc muốn xóa sinh viên này không? (Y/N): ").strip().lower()
                if confirm == 'y':
                    self.students.remove(student)
                    print("Xóa sinh viên thành công!")
                else:
                    print("Đã hủy bỏ thao tác xóa.")
                return

        print("Lỗi: Không tìm thấy sinh viên có mã trên trong hệ thống!")

    def search_student(self):
        print("\n--- TÌM KIẾM SINH VIÊN THEO TÊN ---")
        keyword = input("Nhập tên hoặc một phần tên cần tìm: ").strip().lower()
        
        results = [s for s in self.students if keyword in s.name.lower()]

        if not results:
            print("Không tìm thấy sinh viên phù hợp.")
            return

        print("\n" + "="*95)
        print(f"{'Mã SV':<8} | {'Họ tên':<20} | {'Điểm Lý Thuyết':<14} | {'Điểm Thực Hành':<14} | {'Điểm Đồ Án':<10} | {'Điểm Tổng Kết':<13} | {'Học Lực':<8}")
        print("-"*95)
        for student in results:
            student.show_info()
        print("="*95)


def main():
    manager = StudentManager()
    
    while True:
        print("\n================ MENU ================")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm sinh viên mới")
        print("3. Cập nhật thông tin sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên theo tên")
        print("6. Thoát")
        print("=====================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()

        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_student()
            case '3':
                manager.update_student()
            case '4':
                manager.delete_student()
            case '5':
                manager.search_student()
            case '6':
                print("\nCảm ơn bạn đã sử dụng hệ thống quản lý học tập!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 6.")


if __name__ == "__main__":
    main()