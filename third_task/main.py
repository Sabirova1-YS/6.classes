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

    def get_average_hw_grade(self):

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

    def get_average_lecture_grade(self):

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



some_reviewer = Reviewer('Some', 'Buddy')
some_lecturer = Lecturer('Some', 'Buddy')
some_student = Student('Ruoy', 'Eman', 'your_gender')


some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses += ['Введение в программирование']
some_student.grades['Python'] = [9, 10, 8]
some_student.grades['Git'] = [10, 9]

some_lecturer.courses_attached += ['Python']
some_lecturer.grades['Python'] = [9, 10, 9, 10]


print(some_reviewer)
print()
print(some_lecturer)
print()
print(some_student)
print()


lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')
lecturer1.grades['Python'] = [8, 9, 7]
lecturer2.grades['Java'] = [9, 9, 10]
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print()


student1 = Student('Анна', 'Сидорова', 'Ж')
student2 = Student('Мария', 'Иванова', 'Ж')
student1.grades['Python'] = [7, 8, 6]
student2.grades['Python'] = [9, 9, 8]
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")
print(f"student1 > student2: {student1 > student2}")