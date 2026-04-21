class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        if course not in self.courses_in_progress:
            return 'Ошибка'
        if course not in lecturer.courses_attached:
            return 'Ошибка'
        if not (1 <= grade <= 10):
            return 'Ошибка: оценка должна быть от 1 до 10'

        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]
        return None

    def get_average_hw_grade(self): #средняя оценка за домашние задания
        if not self.grades:
            return 0
        total_grades = sum(sum(grades) for grades in self.grades.values())
        total_count = sum(len(grades) for grades in self.grades.values())
        return round(total_grades / total_count, 1) if total_count > 0 else 0

    def __str__(self):
        average_grade = self.get_average_hw_grade()
        courses_in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'нет'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'нет'

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {average_grade}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() < other.get_average_hw_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() <= other.get_average_hw_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() == other.get_average_hw_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() != other.get_average_hw_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() > other.get_average_hw_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() >= other.get_average_hw_grade()
        return NotImplemented

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_lecture_grade(self): #средняя оценка за лекции
        if not self.grades:
            return 0
        total_grades = sum(sum(grades) for grades in self.grades.values())
        total_count = sum(len(grades) for grades in self.grades.values())
        return round(total_grades / total_count, 1) if total_count > 0 else 0

    def __str__(self):
        average_grade = self.get_average_lecture_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {average_grade}")

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() < other.get_average_lecture_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() <= other.get_average_lecture_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() == other.get_average_lecture_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() != other.get_average_lecture_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() > other.get_average_lecture_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() >= other.get_average_lecture_grade()
        return NotImplemented

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return 'Ошибка'
        if course not in self.courses_attached:
            return 'Ошибка'
        if course not in student.courses_in_progress:
            return 'Ошибка'
        if not (1 <= grade <= 10):
            return 'Ошибка: оценка должна быть от 1 до 10'

        if course in student.grades:
            student.grades[course].append(grade)
        else:
            student.grades[course] = [grade]
        return 'Оценка успешно выставлена'

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")

def average_student_grade_by_course(students, course): # Функции для подсчёта средних оценок
    total_grades = 0
    total_count = 0

    for student in students:
        if course in student.grades:
            total_grades += sum(student.grades[course])
            total_count += len(student.grades[course])

    if total_count == 0:
        return 0
    return round(total_grades / total_count, 1)

def average_lecturer_grade_by_course(lecturers, course): #оценки за лекции всех лекторов
    total_grades = 0
    total_count = 0

    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades += sum(lecturer.grades[course])
            total_count += len(lecturer.grades[course])

    if total_count == 0:
        return 0
    return round(total_grades / total_count, 1)

student1 = Student('Анна', 'Сидорова', 'Ж')
student2 = Student('Мария', 'Иванова', 'Ж')

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')

reviewer1 = Reviewer('Алексей', 'Алексеев')
reviewer2 = Reviewer('Сергей', 'Сергеев')

student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student1.grades['Python'] = [9, 10, 8]
student1.grades['Git'] = [10, 9]

student2.courses_in_progress += ['Python', 'Java']
student2.finished_courses += ['Основы алгоритмов']
student2.grades['Python'] = [7, 8, 6]
student2.grades['Java'] = [8, 9]

lecturer1.courses_attached += ['Python', 'Git']
lecturer1.grades['Python'] = [8, 9, 7]
lecturer1.grades['Git'] = [9, 9]

lecturer2.courses_attached += ['Java', 'Python']
lecturer2.grades['Java'] = [9, 9, 10]
lecturer2.grades['Python'] = [10, 8]

reviewer1.courses_attached += ['Python', 'Git']
reviewer2.courses_attached += ['Java', 'Python']

print("Проверка rate_hw:")
print(reviewer1.rate_hw(student1, 'Python', 9))  # Оценка успешно выставлена
print(reviewer2.rate_hw(student2, 'Java', 8))   # Оценка успешно выставлена
print(reviewer1.rate_hw(student1, 'C++', 7))  # Ошибка (курс не прикреплён к ревьюеру)
print()

print("Проверка rate_lecture:")
print(student1.rate_lecture(lecturer1, 'Git', 8))    # None (успешно)
print(student2.rate_lecture(lecturer2, 'Java', 9))   # None (успешно)
print(student1.rate_lecture(lecturer2, 'C++', 7))  # Ошибка (курс не в progress у студента)
print(student1.rate_lecture(reviewer1, 'Python', 5)) # Ошибка (reviewer не Lecturer)
print()

print("Ревьюер 1:")
print(reviewer1)
print("\nРевьюер 2:")
print(reviewer2)
print("\nЛектор 1:")
print(lecturer1)
print("\nЛектор 2:")
print(lecturer2)
print("\nСтудент 1:")
print(student1)
print("\nСтудент 2:")
print(student2)
print()

print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print()

print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")
print(f"student1 > student2: {student1 > student2}")
print()

avg_student_python = average_student_grade_by_course([student1, student2], 'Python')
print(f"Средняя оценка за домашние задания по курсу Python: {avg_student_python}")

avg_student_java = average_student_grade_by_course([student1, student2], 'Java')
print(f"Средняя оценка за домашние задания по курсу Java: {avg_student_java}")

avg_student_git = average_student_grade_by_course([student1, student2], 'Git')
print(f"Средняя оценка за домашние задания по курсу Git: {avg_student_git}")
print()

avg_lecturer_python = average_lecturer_grade_by_course([lecturer1, lecturer2], 'Python')
print(f"Средняя оценка за лекции по курсу Python: {avg_lecturer_python}")

avg_lecturer_git = average_lecturer_grade_by_course([lecturer1, lecturer2], 'Git')
print(f"Средняя оценка за лекции по курсу Git: {avg_lecturer_git}")

avg_lecturer_java = average_lecturer_grade_by_course([lecturer1, lecturer2], 'Java')
print(f"Средняя оценка за лекции по курсу Java: {avg_lecturer_java}")