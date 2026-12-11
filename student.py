VALID_YEARS = ("Freshman", "Sophomore", "Junior", "Senior")


class Person:
    def __init__(self, name, person_id):
        self.__name = name
        self.__id = person_id.strip().upper()

    def get_name(self):
        return self.__name

    def get_id(self):
        return self.__id

    def describe(self):
        return self.__name + " (" + self.__id + ")"


class Student(Person):
    def __init__(self, name, student_id, year, completed_courses):
        super().__init__(name, student_id)
        if year not in VALID_YEARS:
            year = "Freshman"
        self.__year = year
        self.__completed = list(completed_courses)
        self.__registered = []
        self.__total_credits = 0

    def get_year(self):
        return self.__year

    def get_completed(self):
        return self.__completed

    def get_registered(self):
        return self.__registered

    def get_total_credits(self):
        return self.__total_credits

    def has_completed(self, course_id):
        return course_id in self.__completed

    def is_registered(self, course_id):
        return course_id in self.__registered

    def add_course(self, course):
        self.__registered.append(course.get_id())
        self.__total_credits = self.__total_credits + course.get_credits()

    def remove_course(self, course):
        if course.get_id() in self.__registered:
            self.__registered.remove(course.get_id())
            self.__total_credits = self.__total_credits - course.get_credits()

    def describe(self):
        return super().describe() + " - " + self.__year
