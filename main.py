class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            lecturer.grades.setdefault(course, []).append(grade)
        else:
            return 'Ошибка'

    def _average_grade(self):
        all_grades = [grade for grades_list in self.grades.values() for grade in grades_list]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        avg = self._average_grade()
        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __lt__(self, other):
        if not isinstance(other, Student): return False
        return self._average_grade() < other._average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _average_grade(self):
        all_grades = [grade for grades_list in self.grades.values() for grade in grades_list]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        avg = self._average_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg:.1f}"

    def __lt__(self, other):
        if not isinstance(other, Lecturer): return False
        return self._average_grade() < other._average_grade()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            student.grades.setdefault(course, []).append(grade)
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

some_reviewer = Reviewer('Some', 'Buddy')
print(some_reviewer)

print()

some_lecturer = Lecturer('Some', 'Buddy')
some_lecturer.courses_attached += ['Python']
some_lecturer.grades['Python'] = [10, 10, 10, 10, 10, 10, 10, 10, 9, 10]
print(some_lecturer)

print()

some_student = Student('Ruoy', 'Eman', 'your_gender')
some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses += ['Введение в программирование']
some_student.grades['Python'] = [10, 10, 10, 10, 10, 10, 10, 10, 9, 10] # Для 9.9
print(some_student)
print()

# --- Функции для подсчета средних оценок (Задание 4) ---

def average_student_grade(students, course):
    """
    Подсчитывает среднюю оценку за ДЗ по всем студентам в рамках конкретного курса.
    :param students: список экземпляров класса Student
    :param course: строка с названием курса
    :return: среднее значение или 0, если оценок нет
    """
    total_sum = 0
    count = 0

    for student in students:
        if course in student.grades:
            grades_list = student.grades[course]
            total_sum += sum(grades_list)
            count += len(grades_list)

    if count == 0:
        return 0
    return total_sum / count


def average_lecturer_grade(lecturers, course):
    total_sum = 0
    count = 0

    for lecturer in lecturers:
        if course in lecturer.grades:
            grades_list = lecturer.grades[course]
            total_sum += sum(grades_list)
            count += len(grades_list)

    if count == 0:
        return 0
    return total_sum / count


# Полевые испытания (Тестирование)

# Экземпляры
student_1 = Student('Ruoy', 'Eman', 'your_gender')
student_1.courses_in_progress += ['Python', 'Git']
student_1.finished_courses += ['Введение в программирование']

student_2 = Student('Ivan', 'Ivanov', 'M')
student_2.courses_in_progress += ['Python', 'Java']
student_2.finished_courses += ['Linux']

lecturer_1 = Lecturer('Some', 'Buddy')
lecturer_1.courses_attached += ['Python', 'Git']

lecturer_2 = Lecturer('Petr', 'Petrov')
lecturer_2.courses_attached += ['Python', 'Java']

reviewer_1 = Reviewer('Cool', 'Reviewer')
reviewer_1.courses_attached += ['Python', 'Git', 'Java']

reviewer_2 = Reviewer('Strict', 'Teacher')
reviewer_2.courses_attached += ['Python']

# Методы (выставление оценок)

# Ревьюеры ставят оценки студентам
reviewer_1.rate_hw(student_1, 'Python', 10)
reviewer_1.rate_hw(student_1, 'Python', 9)
reviewer_1.rate_hw(student_1, 'Git', 8)

reviewer_1.rate_hw(student_2, 'Python', 7)
reviewer_2.rate_hw(student_2, 'Python', 6)
reviewer_1.rate_hw(student_2, 'Java', 9)

# Студенты ставят оценки лекторам
# Важно: студент может оценить только того лектора, который ведет курс, который студент изучает
student_1.rate_lecture(lecturer_1, 'Python', 10)
student_1.rate_lecture(lecturer_1, 'Python', 9)
student_1.rate_lecture(lecturer_1, 'Git', 8)

student_2.rate_lecture(lecturer_2, 'Python', 7)
student_2.rate_lecture(lecturer_2, 'Python', 8)
student_2.rate_lecture(lecturer_2, 'Java', 9)

# Попытка ошибки (студент 1 не изучает Java, а лектор 2 ведет Java - но студент 1 не может оценить)
print(student_1.rate_lecture(lecturer_2, 'Java', 10))  # Ошибка

# 3. Вывод информации через __str__
print("=== Студенты ===")
print(student_1)
print()
print(student_2)
print()

print("=== Лекторы ===")
print(lecturer_1)
print()
print(lecturer_2)
print()

print("=== Ревьюеры ===")
print(reviewer_1)
print()
print(reviewer_2)
print()

# Сравнение студентов
print("=== Сравнение ===")
print(f"student_1 > student_2: {student_1 > student_2}")
print(f"lecturer_1 > lecturer_2: {lecturer_1 > lecturer_2}")
print()

# функции для подсчета средних оценок по курсу
students_list = [student_1, student_2]
lecturers_list = [lecturer_1, lecturer_2]

course_name = 'Python'

avg_studend_python = average_student_grade(students_list, course_name)
avg_lector_python = average_lecturer_grade(lecturers_list, course_name)

print(f"Средняя оценка студентов по курсу {course_name}: {avg_studend_python:.1f}")
print(f"Средняя оценка лекторов по курсу {course_name}: {avg_lector_python:.1f}")

# Проверка для курса, которого нет у всех или где мало оценок
course_name_git = 'Git'
avg_stud_git = average_student_grade(students_list, course_name_git)
print(f"Средняя оценка студентов по курсу {course_name_git}: {avg_studend_python:.1f}")