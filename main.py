from data import load_data
from registration import clean, fix_day, list_text, schedule_text, remaining_seats, total_credits
from registration import missing_prereqs, search, with_seats, by_credits, by_day, register, drop


def pad(text, width):
    text = str(text)
    if len(text) >= width:
        text = text[:width - 1]
    while len(text) < width:
        text = text + " "
    return text


def show_courses(courses, ids):
    if len(ids) == 0:
        print("No courses match.")
        return
    print(pad("ID", 9) + pad("Name", 36) + pad("Cr", 4) + pad("Instructor", 15) + pad("Cap", 5)
          + pad("Enr", 5) + pad("Left", 6) + pad("Schedule", 25) + pad("Prereqs", 16) + "Status")
    print("-" * 125)
    for cid in ids:
        c = courses[cid]
        if remaining_seats(c) <= 0:
            status = "FULL"
        else:
            status = "Open"
        print(pad(cid, 9) + pad(c["name"], 36) + pad(c["credits"], 4) + pad(c["instructor"], 15)
              + pad(c["capacity"], 5) + pad(c["enrolled"], 5) + pad(remaining_seats(c), 6)
              + pad(schedule_text(c), 25) + pad(list_text(c["prereqs"]), 16) + status)


def show_student(student, sid, courses):
    print("Name:", student["name"], "| ID:", sid, "| Year:", student["year"])
    print("Completed:", list_text(student["completed"]))
    print("Registered:", list_text(student["registered"]))
    print("Total credits:", total_credits(student, courses))


def search_menu(courses):
    print("1. Search by ID or name  2. Available seats  3. By credits  4. By day")
    choice = input("Choice: ").strip()
    if choice == "1":
        show_courses(courses, search(courses, input("Search: ")))
    elif choice == "2":
        show_courses(courses, with_seats(courses))
    elif choice == "3":
        text = input("Credits: ").strip()
        if text.isdigit():
            show_courses(courses, by_credits(courses, int(text)))
        else:
            print("Please enter a whole number.")
    elif choice == "4":
        day = fix_day(input("Day (Mon-Fri): "))
        if day == "":
            print("Not a valid weekday.")
        else:
            show_courses(courses, by_day(courses, day))
    else:
        print("Invalid choice.")


def student_menu(student, sid, courses):
    while True:
        print()
        print("1. My info  2. Register  3. Drop  4. Check prerequisites  0. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            show_student(student, sid, courses)
        elif choice == "2":
            ok, messages = register(student, input("Course ID: "), courses)
            if ok:
                print("Success:")
            else:
                print("Registration rejected:")
            for message in messages:
                print(" -", message)
        elif choice == "3":
            ok, message = drop(student, input("Course ID: "), courses)
            print(message)
        elif choice == "4":
            cid = clean(input("Course ID: "))
            if cid not in courses:
                print("That course does not exist.")
            else:
                missing = missing_prereqs(student, courses[cid])
                if len(missing) == 0:
                    print("All prerequisites for", cid, "are complete.")
                else:
                    print("Still needed:", list_text(missing))
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def main():
    courses, students = load_data()
    while True:
        print()
        print("=== Course Registration ===")
        print("1. Display all courses  2. Search/filter courses  3. Select student  0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            all_ids = []
            for cid in courses:
                all_ids.append(cid)
            show_courses(courses, all_ids)
        elif choice == "2":
            search_menu(courses)
        elif choice == "3":
            sid = clean(input("Student ID: "))
            if sid in students:
                student_menu(students[sid], sid, courses)
            else:
                print("No student with that ID.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


main()
