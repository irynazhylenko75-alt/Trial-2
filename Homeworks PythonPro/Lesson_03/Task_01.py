
from copy import deepcopy

class Validator:
    def __init__(self, expected_type, verification, notification):
        self.expected_type = expected_type
        self.verification = verification
        self.notification = notification

    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, None)

    def __set__(self, instance, value):
        if not isinstance(value, self.expected_type):
            raise TypeError(self.notification)

        if not self.verification(value):
            raise ValueError(self.notification)

        setattr(instance, self.private_name, value)



class Person:
    age = Validator(
        int,
        lambda x: 16 <= x <= 100,
        "Вік повинен бути від 16 до 100 років"
    )

    email = Validator(
        str,
        lambda x: (
            x.count("@") == 1
            and " " not in x
            and x.split("@")[0] != ""
            and "." in x.split("@")[1]
            and x.split("@")[1].split(".")[0] != ""
            and not x.split("@")[1].endswith(".")
        ),
        "Некоректний email"
    )

    def __init__(self, name, surname, age, email):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")

        if not isinstance(surname, str) or not surname.strip():
            raise ValueError("Прізвище не може бути порожнім")

        self.name = name
        self.surname = surname
        self.age = age
        self.email = email

    def __str__(self):
        return (
            f"{self.name} {self.surname}, "
            f"вік: {self.age}, email: {self.email}"
        )




class Student(Person):
    average_grade = Validator(
        (int, float),
        lambda x: 0 <= x <= 100,
        "Середній бал повинен бути від 0 до 100"
    )

    def __init__(self, name, surname, age, email,
                 group, courses, average_grade):

        super().__init__(name, surname, age, email)

        self.group = group
        self.courses = list(courses)
        self.average_grade = average_grade

    def __str__(self):
        return (
            f"Студент: {super().__str__()}, "
            f"група: {self.group}, "
            f"курси: {self.courses}, "
            f"середній бал: {self.average_grade}"
        )

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade < other.average_grade

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade == other.average_grade




class Teacher(Person):
    hourly_rate = Validator(
        (int, float),
        lambda x: x > 0,
        "Погодинна ставка повинна бути більше нуля"
    )

    def __init__(self, name, surname, age, email,
                 specialization, experience, hourly_rate):

        super().__init__(name, surname, age, email)

        self.specialization = specialization
        self.experience = experience
        self.hourly_rate = hourly_rate

    def __str__(self):
        return (
            f"Викладач: {super().__str__()}, "
            f"спеціалізація: {self.specialization}, "
            f"досвід: {self.experience} років, "
            f"ставка: {self.hourly_rate}"
        )

    def __lt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience < other.experience




class Administrator(Person):

    def __init__(self, name, surname, age, email,
                 position, access_level):

        super().__init__(name, surname, age, email)

        self.position = position
        self.access_level = access_level

    def __str__(self):
        return (
            f"Адміністратор: {super().__str__()}, "
            f"посада: {self.position}, "
            f"рівень доступу: {self.access_level}"
        )




class Prototype:
    def clone(self):
        return deepcopy(self)


class StudyGroup(Prototype):
    def __init__(self, name, students):
        self.name = name
        self.students = students


class CourseTemplate(Prototype):
    def __init__(self, name, topics):
        self.name = name
        self.topics = topics


class StudyPlan(Prototype):
    def __init__(self, name, courses):
        self.name = name
        self.courses = courses




# 1) Неправильний вік 
try:
    student3 = Student(
        "Джулія", "Робертс", 14,
        "krasotka@gmail.com", "JU-21",
        ["Python"], 90
    )
except (ValueError, TypeError) as error:
    print("Помилка створення студента:", error)


# 2. Неправильний середній бал
try:
    student4 = Student(
        "Івась", "Телесик", 21,
        "ivan@gmail.com", "РО-23",
        ["Python"], 130
    )
except (ValueError, TypeError) as error:
    print("Помилка створення студента:", error)


# 3. Неправильна ставка викл
try:
    teacher3 = Teacher(
        "Інна", "Неслухняна", 69,
        "kvitochkaa@gmail.com", "Python",
        8, -100
    )
except (ValueError, TypeError) as error:
    print("Помилка створення викладача:", error)


# 4. Неправильний тип ставки
try:
    teacher4 = Teacher(
        "Абдул", "Ашбар", 45,
        "salamaleikum@gmail.com", "Java",
        12, "100"
    )
except (ValueError, TypeError) as error:
    print("Помилка створення викладача:", error)


# 5. Неправильний email адмін
try:
    admin2 = Administrator(
        "Сибіла", "Мовчазна", 27,
        "tired gmail.com",
        "Адміністратор", 2
    )
except (ValueError, TypeError) as error:
    print("Помилка створення адміністратора:", error)


# 6. Неправильний вік адмінf
try:
    admin3 = Administrator(
        "Мойсей", "Нечистий", 110,
        "dontask@gmail.com",
        "Головний", 3
    )
except (ValueError, TypeError) as error:
    print("Помилка створення адміністратора:", error)

        
group1 = StudyGroup("КН-21", ["Орландо", "Кіра"])
group2 = group1.clone()

group2.students.append("Джонні")

print(group1.students)
print(group2.students)     
