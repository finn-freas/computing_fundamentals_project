# course.py
# The Course class (Lecture 14: classes, constructors, encapsulation).

from schedule import schedule_to_text, normalize_day


class Course:
    """One course offered by the university.

    The data members are private (double underscore, Lecture 14) so they
    can only be changed through the class's own methods. This stops other
    code from, for example, setting the enrolled count above the capacity.
    """

    def __init__(self, course_id, name, credits, instructor, capacity,
                 enrolled, meetings, prerequisites):
        self.__course_id = course_id.strip().upper()
        self.__name = name
        self.__credits = credits
        self.__instructor = instructor
        self.__capacity = capacity
        self.__enrolled = enrolled
        self.__meetings = meetings            # list of {"day", "start", "end"} dictionaries
        self.__prerequisites = prerequisites  # list of course IDs, may be empty

    # ----- public "getter" methods to read the private members -----
    def get_id(self):
        return self.__course_id

    def get_name(self):
        return self.__name

    def get_credits(self):
        return self.__credits

    def get_instructor(self):
        return self.__instructor

    def get_capacity(self):
        return self.__capacity

    def get_enrolled(self):
        return self.__enrolled

    def get_meetings(self):
        return self.__meetings

    def get_prerequisites(self):
        return self.__prerequisites

    # ----- values that are calculated, not stored -----
    def get_remaining_seats(self):
        """Remaining seats are always calculated from capacity - enrolled."""
        return self.__capacity - self.__enrolled

    def is_full(self):
        return self.get_remaining_seats() <= 0

    def meets_on(self, day):
        """True if the course meets on the given day ("Mon", "Tue", ...)."""
        day = normalize_day(day)
        for meeting in self.__meetings:
            if meeting["day"] == day:
                return True
        return False

    def matches(self, keyword):
        """Partial, case-insensitive search on the course ID or name.
        e.g. "python" matches "Introduction to Python Programming"."""
        keyword = keyword.strip().lower()
        return keyword in self.__course_id.lower() or keyword in self.__name.lower()

    # ----- methods that change the enrollment -----
    def add_student(self):
        """Take one seat. Returns False if the course is already full."""
        if self.is_full():
            return False
        self.__enrolled = self.__enrolled + 1
        return True

    def remove_student(self):
        """Free one seat so it is available to other students right away."""
        if self.__enrolled > 0:
            self.__enrolled = self.__enrolled - 1

    # ----- text helpers for display -----
    def schedule_text(self):
        return schedule_to_text(self.__meetings)

    def prerequisite_text(self):
        if len(self.__prerequisites) == 0:
            return "None"
        text = ""
        for prereq in self.__prerequisites:
            if text != "":
                text = text + ", "
            text = text + prereq
        return text
