from schedule import schedule_to_text, normalize_day


class Course:
    def __init__(self, course_id, name, credits, instructor, capacity,
                 enrolled, meetings, prerequisites):
        self.__course_id = course_id.strip().upper()
        self.__name = name
        self.__credits = credits
        self.__instructor = instructor
        self.__capacity = capacity
        self.__enrolled = enrolled
        self.__meetings = meetings
        self.__prerequisites = prerequisites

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

    def get_remaining_seats(self):
        return self.__capacity - self.__enrolled

    def is_full(self):
        return self.get_remaining_seats() <= 0

    def meets_on(self, day):
        day = normalize_day(day)
        for meeting in self.__meetings:
            if meeting["day"] == day:
                return True
        return False

    def matches(self, keyword):
        keyword = keyword.strip().lower()
        return keyword in self.__course_id.lower() or keyword in self.__name.lower()

    def add_student(self):
        if self.is_full():
            return False
        self.__enrolled = self.__enrolled + 1
        return True

    def remove_student(self):
        if self.__enrolled > 0:
            self.__enrolled = self.__enrolled - 1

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
