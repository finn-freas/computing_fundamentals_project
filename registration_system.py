# registration_system.py
# The RegistrationSystem class holds every course and student and enforces
# all registration rules (Tasks 1-7).

from course import Course
from student import Student
from schedule import schedules_conflict, normalize_day
from data import COURSES, STUDENTS, MAX_CREDITS


def clean_id(text):
    """IDs are matched case-insensitively with spaces ignored:
    " ece101 " becomes "ECE101"."""
    return text.strip().upper()


class RegistrationSystem:

    def __init__(self, course_data=COURSES, student_data=STUDENTS, max_credits=MAX_CREDITS):
        self.__max_credits = max_credits
        self.__courses = {}    # dictionary: course ID -> Course object
        self.__students = {}   # dictionary: student ID -> Student object

        for info in course_data:
            course = Course(info["id"], info["name"], info["credits"], info["instructor"],
                            info["capacity"], info["enrolled"], info["meetings"],
                            info["prerequisites"])
            self.__courses[course.get_id()] = course

        for info in student_data:
            student = Student(info["name"], info["id"], info["year"], info["completed"])
            # Registrations already in the starting data are part of the
            # course's starting "enrolled" count, so only the student record
            # is updated here.
            for course_id in info["registered"]:
                course = self.find_course(course_id)
                if course is not None:
                    student.add_course(course)
            self.__students[student.get_id()] = student

    def get_max_credits(self):
        return self.__max_credits

    # ------------------------------------------------------------------
    # Task 1 / Task 2: looking things up
    # ------------------------------------------------------------------
    def find_course(self, course_id):
        """Return the Course for this ID, or None if it does not exist."""
        course_id = clean_id(course_id)
        if course_id in self.__courses:
            return self.__courses[course_id]
        return None

    def find_student(self, student_id):
        """Return the Student for this ID, or None if it does not exist."""
        student_id = clean_id(student_id)
        if student_id in self.__students:
            return self.__students[student_id]
        return None

    def get_all_courses(self):
        """All courses as a list sorted by course ID (Lecture 12: sort)."""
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

    # ------------------------------------------------------------------
    # Task 3: search and filter
    # ------------------------------------------------------------------
    def search_courses(self, keyword):
        """Partial, case-insensitive search on course ID or name."""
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

    # ------------------------------------------------------------------
    # Task 5: prerequisites
    # ------------------------------------------------------------------
    def missing_prerequisites(self, student, course):
        """Return a list of the prerequisites the student has NOT completed.
        An empty list means every prerequisite is satisfied."""
        missing = []
        for prereq in course.get_prerequisites():
            if not student.has_completed(prereq):
                missing.append(prereq)
        return missing

    # ------------------------------------------------------------------
    # Task 6: scheduling conflicts
    # ------------------------------------------------------------------
    def find_conflicts(self, student, course):
        """Return a list of the student's registered course IDs whose
        meeting times overlap with the given course."""
        conflicts = []
        for registered_id in student.get_registered():
            registered = self.find_course(registered_id)
            if registered is None or registered_id == course.get_id():
                continue
            if schedules_conflict(registered.get_meetings(), course.get_meetings()):
                conflicts.append(registered_id)
        return conflicts

    # ------------------------------------------------------------------
    # Task 4: register
    # ------------------------------------------------------------------
    def check_registration(self, student, course_id):
        """Check every registration rule and return a list of reasons why
        the registration is not allowed. An empty list means it is allowed.
        Every rule that is broken is reported, not only the first one."""
        reasons = []

        course = self.find_course(course_id)
        # Rule 1: the course must exist (nothing else can be checked without it)
        if course is None:
            reasons.append("Course '" + clean_id(course_id) + "' does not exist.")
            return reasons

        cid = course.get_id()

        # Rule 2: no registering twice (also no re-taking a completed course)
        if student.is_registered(cid):
            reasons.append("You are already registered for " + cid + ".")
        if student.has_completed(cid):
            reasons.append("You have already completed " + cid + ".")

        # Rule 3: there must be a free seat
        if course.is_full():
            reasons.append(cid + " is full (" + str(course.get_enrolled()) + "/" +
                           str(course.get_capacity()) + " seats taken).")

        # Rule 4: credit limit (inclusive: exactly the limit is allowed)
        new_total = student.get_total_credits() + course.get_credits()
        if new_total > self.__max_credits:
            reasons.append("Credit limit exceeded: you have " + str(student.get_total_credits()) +
                           " credits and " + cid + " adds " + str(course.get_credits()) +
                           " (total " + str(new_total) + ", limit " + str(self.__max_credits) + ").")

        # Rule 5: prerequisites
        missing = self.missing_prerequisites(student, course)
        if len(missing) > 0:
            text = ""
            for prereq in missing:
                if text != "":
                    text = text + ", "
                text = text + prereq
            reasons.append("Missing prerequisite(s) for " + cid + ": " + text + ".")

        # Rule 6: schedule conflicts (skip if already registered: same course)
        if not student.is_registered(cid):
            conflicts = self.find_conflicts(student, course)
            for other_id in conflicts:
                other = self.find_course(other_id)
                reasons.append("Schedule conflict: " + cid + " (" + course.schedule_text() +
                               ") overlaps " + other_id + " (" + other.schedule_text() + ").")

        return reasons

    def register(self, student_id, course_id):
        """Try to register a student for a course.
        Returns two values (Lecture 11): success (True/False) and a list of messages."""
        student = self.find_student(student_id)
        if student is None:
            return False, ["Student '" + clean_id(student_id) + "' does not exist."]

        reasons = self.check_registration(student, course_id)
        if len(reasons) > 0:
            return False, reasons

        course = self.find_course(course_id)
        course.add_student()        # update the course record
        student.add_course(course)  # update the student record
        message = (student.get_name() + " is now registered for " + course.get_id() + " " +
                   course.get_name() + ". Total credits: " + str(student.get_total_credits()) +
                   ". Seats left in " + course.get_id() + ": " + str(course.get_remaining_seats()) + ".")
        return True, [message]

    # ------------------------------------------------------------------
    # Task 7: drop
    # ------------------------------------------------------------------
    def drop(self, student_id, course_id):
        """Drop a registered course. Returns success and a message."""
        student = self.find_student(student_id)
        if student is None:
            return False, "Student '" + clean_id(student_id) + "' does not exist."

        course = self.find_course(course_id)
        if course is None:
            return False, "Course '" + clean_id(course_id) + "' does not exist."

        if not student.is_registered(course.get_id()):
            return False, "You are not registered for " + course.get_id() + ", so it cannot be dropped."

        student.remove_course(course)   # update the student record
        course.remove_student()         # seat is free for others right away
        message = (course.get_id() + " " + course.get_name() + " was dropped. Total credits: " +
                   str(student.get_total_credits()) + ". Seats left in " + course.get_id() +
                   ": " + str(course.get_remaining_seats()) + ".")
        return True, message
