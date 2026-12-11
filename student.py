# student.py
# Person and Student classes (Lecture 14: OOP, Lecture 15: inheritance,
# super(), constructor chaining and method overriding).

VALID_YEARS = ("Freshman", "Sophomore", "Junior", "Senior")  # tuple: fixed values (Lecture 13)


class Person:
    """Base (parent) class: anyone at the university has a name and an ID."""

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
    """Child class of Person (single inheritance, Lecture 15)."""

    def __init__(self, name, student_id, year, completed_courses):
        super().__init__(name, student_id)   # constructor chaining with super()
        if year not in VALID_YEARS:
            year = "Freshman"
        self.__year = year
        # Copy the list so the student does not share (alias) the caller's list (Lecture 12)
        self.__completed = list(completed_courses)
        self.__registered = []
        self.__total_credits = 0

    # ----- getters -----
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

    # ----- changing the registration record -----
    def add_course(self, course):
        """Add a course to this student's registered list and update credits."""
        self.__registered.append(course.get_id())
        self.__total_credits = self.__total_credits + course.get_credits()

    def remove_course(self, course):
        """Remove a course from the registered list and reduce the credits.
        Dropping a course does NOT add it to the completed courses."""
        if course.get_id() in self.__registered:
            self.__registered.remove(course.get_id())
            self.__total_credits = self.__total_credits - course.get_credits()

    # ----- method overriding (polymorphism, Lecture 15) -----
    def describe(self):
        return super().describe() + " - " + self.__year
