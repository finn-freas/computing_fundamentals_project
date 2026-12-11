# main.py
# EECE2140 Final Project - Advanced University Course Registration System
# Menu-driven program. Run with:  python main.py

from registration_system import RegistrationSystem
from schedule import DAYS, normalize_day, to_minutes, format_time

LINE = "=" * 132


# ----------------------------------------------------------------------
# Small helper functions
# ----------------------------------------------------------------------
def pad(text, width):
    """Return text padded with spaces to exactly `width` characters.
    Text that is too long is cut short so the table columns stay lined up."""
    text = str(text)
    if len(text) > width:
        text = text[:width - 1] + "~"
    return text + " " * (width - len(text))


def ask(prompt):
    """Read a line from the user with leading/trailing spaces removed."""
    return input(prompt).strip()


def ask_number(prompt):
    """Keep asking until the user types a whole number (input validation)."""
    while True:
        text = ask(prompt)
        if text.isdigit():
            return int(text)
        print("  Please enter a whole number (for example 4).")


def pause():
    input("\nPress Enter to continue...")


# ----------------------------------------------------------------------
# Task 1: display courses in a table
# ----------------------------------------------------------------------
def print_course_table(courses, title="Courses"):
    print()
    print(LINE)
    print(title)
    print(LINE)
    if len(courses) == 0:
        print("No courses match.")
        print(LINE)
        return

    header = (pad("ID", 9) + pad("Course Name", 36) + pad("Cr", 4) + pad("Instructor", 15) +
              pad("Cap", 5) + pad("Enr", 5) + pad("Left", 6) + pad("Status", 8) +
              pad("Prereqs", 17) + "Meeting Times")
    print(header)
    print("-" * 132)

    for course in courses:
        if course.is_full():
            status = "FULL"
        else:
            status = "Open"
        row = (pad(course.get_id(), 9) + pad(course.get_name(), 36) + pad(course.get_credits(), 4) +
               pad(course.get_instructor(), 15) + pad(course.get_capacity(), 5) +
               pad(course.get_enrolled(), 5) + pad(course.get_remaining_seats(), 6) + pad(status, 8) +
               pad(course.prerequisite_text(), 17) + course.schedule_text())
        print(row)
    print(LINE)
    print(str(len(courses)) + " course(s) shown. FULL = no seats remaining.")


# ----------------------------------------------------------------------
# Task 2: student information
# ----------------------------------------------------------------------
def list_to_text(items):
    if len(items) == 0:
        return "None"
    text = ""
    for item in items:
        if text != "":
            text = text + ", "
        text = text + item
    return text


def print_student_info(system, student):
    print()
    print("-" * 60)
    print("Student:            ", student.get_name())
    print("Student ID:         ", student.get_id())
    print("Academic year:      ", student.get_year())
    print("Completed courses:  ", list_to_text(student.get_completed()))
    print("Registered courses: ", list_to_text(student.get_registered()))
    print("Total credits:      ", student.get_total_credits(), "of", system.get_max_credits(), "allowed")
    print("-" * 60)


def print_weekly_schedule(system, student):
    """Show the student's registered courses grouped by day (nested loops)."""
    print()
    print("Weekly schedule for", student.get_name())
    if len(student.get_registered()) == 0:
        print("  No registered courses.")
        return
    for day in DAYS:
        print(day + ":")
        # Collect (start time in minutes, text) tuples, then sort them by time
        classes = []
        for course_id in student.get_registered():
            course = system.find_course(course_id)
            for meeting in course.get_meetings():
                if meeting["day"] == day:
                    text = (pad(format_time(meeting["start"]) + " - " + format_time(meeting["end"]), 22) +
                            course_id + " " + course.get_name())
                    classes.append((to_minutes(meeting["start"]), text))
        classes.sort()
        if len(classes) == 0:
            print("    (no classes)")
        for start, text in classes:
            print("    " + text)


def print_student_list(system):
    print()
    print(pad("ID", 8) + pad("Name", 18) + pad("Year", 11) + "Credits")
    print("-" * 45)
    for student in system.get_all_students():
        print(pad(student.get_id(), 8) + pad(student.get_name(), 18) +
              pad(student.get_year(), 11) + str(student.get_total_credits()))


# ----------------------------------------------------------------------
# Task 3: search / filter menu
# ----------------------------------------------------------------------
def search_menu(system):
    while True:
        print()
        print("----- Search and Filter Courses -----")
        print("1. Search by course ID or name")
        print("2. Show only courses with available seats")
        print("3. Filter by credit hours")
        print("4. Filter by meeting day")
        print("0. Back to main menu")
        choice = ask("Choose an option: ")

        if choice == "1":
            keyword = ask("Enter part of a course ID or name: ")
            if keyword == "":
                print("  Search text cannot be empty.")
                continue
            print_course_table(system.search_courses(keyword), "Search results for '" + keyword + "'")
            pause()
        elif choice == "2":
            print_course_table(system.courses_with_seats(), "Courses with available seats")
            pause()
        elif choice == "3":
            credits = ask_number("Enter number of credits: ")
            print_course_table(system.courses_by_credits(credits), str(credits) + "-credit courses")
            pause()
        elif choice == "4":
            day = normalize_day(ask("Enter a day (Mon, Tue, Wed, Thu, Fri): "))
            if day is None:
                print("  That is not a valid weekday.")
                continue
            print_course_table(system.courses_by_day(day), "Courses that meet on " + day)
            pause()
        elif choice == "0":
            break
        else:
            print("  Invalid choice. Please enter 0-4.")


# ----------------------------------------------------------------------
# Tasks 4, 5, 7: student menu
# ----------------------------------------------------------------------
def register_course(system, student):
    course_id = ask("Enter the course ID to register for: ")
    success, messages = system.register(student.get_id(), course_id)
    if success:
        print("\n  SUCCESS:", messages[0])
    else:
        print("\n  Registration rejected:")
        for message in messages:
            print("   -", message)


def drop_course(system, student):
    if len(student.get_registered()) == 0:
        print("  You are not registered for any courses.")
        return
    print("  Your registered courses:", list_to_text(student.get_registered()))
    course_id = ask("Enter the course ID to drop: ")
    success, message = system.drop(student.get_id(), course_id)
    if success:
        print("\n  SUCCESS:", message)
    else:
        print("\n  Drop failed:", message)


def check_prerequisites(system, student):
    course = system.find_course(ask("Enter the course ID to check: "))
    if course is None:
        print("  That course does not exist.")
        return
    print("  Prerequisites for", course.get_id(), ":", course.prerequisite_text())
    missing = system.missing_prerequisites(student, course)
    if len(missing) == 0:
        print("  You have completed all prerequisites for", course.get_id() + ".")
    else:
        print("  You still need to complete:", list_to_text(missing))


def student_menu(system, student):
    while True:
        print()
        print("----- Student Menu:", student.describe(), "-----")
        print("1. View my information")
        print("2. Register for a course")
        print("3. Drop a course")
        print("4. Check prerequisites for a course")
        print("5. View my weekly schedule")
        print("0. Back to main menu")
        choice = ask("Choose an option: ")

        if choice == "1":
            print_student_info(system, student)
        elif choice == "2":
            register_course(system, student)
        elif choice == "3":
            drop_course(system, student)
        elif choice == "4":
            check_prerequisites(system, student)
        elif choice == "5":
            print_weekly_schedule(system, student)
        elif choice == "0":
            break
        else:
            print("  Invalid choice. Please enter 0-5.")


def select_student(system):
    """Task 2: the student must exist before any registration operation."""
    student = system.find_student(ask("Enter your student ID (e.g. S1002): "))
    if student is None:
        print("  No student with that ID was found.")
        return
    print("  Welcome,", student.get_name() + "!")
    student_menu(system, student)


# ----------------------------------------------------------------------
# Main menu
# ----------------------------------------------------------------------
def main():
    system = RegistrationSystem()
    print(LINE)
    print("Welcome to the University Course Registration System")
    print(LINE)

    while True:
        print()
        print("===== Main Menu =====")
        print("1. Display all courses")
        print("2. Search and filter courses")
        print("3. Select a student (register / drop / prerequisites)")
        print("4. List all students")
        print("0. Exit")
        choice = ask("Choose an option: ")

        if choice == "1":
            print_course_table(system.get_all_courses(), "All Available Courses")
            pause()
        elif choice == "2":
            search_menu(system)
        elif choice == "3":
            select_student(system)
        elif choice == "4":
            print_student_list(system)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice. Please enter 0-4.")


if __name__ == "__main__":
    main()
