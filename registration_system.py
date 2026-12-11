from course import Course
from student import Student
from schedule import schedules_conflict, normalize_day
from data import COURSES, STUDENTS, MAX_CREDITS


def clean_id(text):
    return text.strip().upper()


class RegistrationSystem:
    def __init__(self, course_data=COURSES, student_data=STUDENTS, max_credits=MAX_CREDITS):
        self.__max_credits = max_credits
        self.__courses = {}
        self.__students = {}

        for info in course_data:
            course = Course(info["id"], info["name"], info["credits"], info["instructor"],
                            info["capacity"], info["enrolled"], info["meetings"],
                            info["prerequisites"])
            self.__courses[course.get_id()] = course

        for info in student_data:
            student = Student(info["name"], info["id"], info["year"], info["completed"])
            for course_id in info["registered"]:
                course = self.find_course(course_id)
                if course is not None:
                    student.add_course(course)
            self.__students[student.get_id()] = student

    def get_max_credits(self):
        return self.__max_credits

    def find_course(self, course_id):
        course_id = clean_id(course_id)
        if course_id in self.__courses:
            return self.__courses[course_id]
        return None

    def find_student(self, student_id):
        student_id = clean_id(student_id)
        if student_id in self.__students:
            return self.__students[student_id]
        return None

    def get_all_courses(self):
        ids = list(self.__courses.keys())
        ids.sort()
        result = []
        for course_id in ids:
            result.append(self.__courses[course_id])
        return result

    def get_all_students(self):
        ids = list(self.__students.keys())
        ids.sort()
        result = []
        for student_id in ids:
            result.append(self.__students[student_id])
        return result

    def search_courses(self, keyword):
        result = []
        for course in self.get_all_courses():
            if course.matches(keyword):
                result.append(course)
        return result

    def courses_with_seats(self):
        result = []
        for course in self.get_all_courses():
            if not course.is_full():
                result.append(course)
        return result

    def courses_by_credits(self, credits):
        result = []
        for course in self.get_all_courses():
            if course.get_credits() == credits:
                result.append(course)
        return result

    def courses_by_day(self, day):
        result = []
        day = normalize_day(day)
        if day is None:
            return result
        for course in self.get_all_courses():
            if course.meets_on(day):
                result.append(course)
        return result

    def missing_prerequisites(self, student, course):
        missing = []
        for prereq in course.get_prerequisites():
            if not student.has_completed(prereq):
                missing.append(prereq)
        return missing

    def find_conflicts(self, student, course):
        conflicts = []
        for registered_id in student.get_registered():
            registered = self.find_course(registered_id)
            if registered is None or registered_id == course.get_id():
                continue
            if schedules_conflict(registered.get_meetings(), course.get_meetings()):
                conflicts.append(registered_id)
        return conflicts

    def check_registration(self, student, course_id):
        reasons = []

        course = self.find_course(course_id)
        if course is None:
            reasons.append("Course '" + clean_id(course_id) + "' does not exist.")
            return reasons

        cid = course.get_id()

        if student.is_registered(cid):
            reasons.append("You are already registered for " + cid + ".")
        if student.has_completed(cid):
            reasons.append("You have already completed " + cid + ".")

        if course.is_full():
            reasons.append(cid + " is full (" + str(course.get_enrolled()) + "/" +
                           str(course.get_capacity()) + " seats taken).")

        new_total = student.get_total_credits() + course.get_credits()
        if new_total > self.__max_credits:
            reasons.append("Credit limit exceeded: you have " + str(student.get_total_credits()) +
                           " credits and " + cid + " adds " + str(course.get_credits()) +
                           " (total " + str(new_total) + ", limit " + str(self.__max_credits) + ").")

        missing = self.missing_prerequisites(student, course)
        if len(missing) > 0:
            text = ""
            for prereq in missing:
                if text != "":
                    text = text + ", "
                text = text + prereq
            reasons.append("Missing prerequisite(s) for " + cid + ": " + text + ".")

        if not student.is_registered(cid):
            conflicts = self.find_conflicts(student, course)
            for other_id in conflicts:
                other = self.find_course(other_id)
                reasons.append("Schedule conflict: " + cid + " (" + course.schedule_text() +
                               ") overlaps " + other_id + " (" + other.schedule_text() + ").")

        return reasons

    def register(self, student_id, course_id):
        student = self.find_student(student_id)
        if student is None:
            return False, ["Student '" + clean_id(student_id) + "' does not exist."]

        reasons = self.check_registration(student, course_id)
        if len(reasons) > 0:
            return False, reasons

        course = self.find_course(course_id)
        course.add_student()
        student.add_course(course)
        message = (student.get_name() + " is now registered for " + course.get_id() + " " +
                   course.get_name() + ". Total credits: " + str(student.get_total_credits()) +
                   ". Seats left in " + course.get_id() + ": " + str(course.get_remaining_seats()) + ".")
        return True, [message]

    def drop(self, student_id, course_id):
        student = self.find_student(student_id)
        if student is None:
            return False, "Student '" + clean_id(student_id) + "' does not exist."

        course = self.find_course(course_id)
        if course is None:
            return False, "Course '" + clean_id(course_id) + "' does not exist."

        if not student.is_registered(course.get_id()):
            return False, "You are not registered for " + course.get_id() + ", so it cannot be dropped."

        student.remove_course(course)
        course.remove_student()
        message = (course.get_id() + " " + course.get_name() + " was dropped. Total credits: " +
                   str(student.get_total_credits()) + ". Seats left in " + course.get_id() +
                   ": " + str(course.get_remaining_seats()) + ".")
        return True, message
