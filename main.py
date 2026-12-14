MAX_CREDITS = 13
DAYS = {"mon": "Mon", "tue": "Tue", "wed": "Wed", "thu": "Thu", "fri": "Fri"}

courses = {
    "ECE101": {"name": "Introduction to Python Programming", "credits": 4, "instructor": "Dr. A. Lin",
               "capacity": 30, "enrolled": 12, "prereqs": [],
               "schedule": {"day": "Tue", "start": "09:00", "end": "10:40"}},
    "ECE111": {"name": "Python Programming Lab", "credits": 1, "instructor": "Dr. A. Lin",
               "capacity": 15, "enrolled": 6, "prereqs": [],
               "schedule": {"day": "Mon", "start": "11:30", "end": "13:00"}},
    "ECE201": {"name": "Data Structures", "credits": 4, "instructor": "Dr. R. Patel",
               "capacity": 25, "enrolled": 18, "prereqs": ["ECE101"],
               "schedule": {"day": "Mon", "start": "10:00", "end": "11:30"}},
    "ECE301": {"name": "Algorithms", "credits": 4, "instructor": "Dr. M. Gomez",
               "capacity": 20, "enrolled": 15, "prereqs": ["ECE201"],
               "schedule": {"day": "Tue", "start": "13:30", "end": "15:10"}},
    "ECE350": {"name": "Artificial Intelligence", "credits": 4, "instructor": "Dr. K. Sato",
               "capacity": 3, "enrolled": 3, "prereqs": ["ECE201"],
               "schedule": {"day": "Thu", "start": "10:00", "end": "11:40"}},
    "ECE360": {"name": "Digital Signal Processing", "credits": 4, "instructor": "Dr. L. Okafor",
               "capacity": 20, "enrolled": 9, "prereqs": ["ECE201", "MATH210"],
               "schedule": {"day": "Fri", "start": "10:00", "end": "11:40"}},
    "ECE401": {"name": "Machine Learning", "credits": 4, "instructor": "Dr. P. Nair",
               "capacity": 20, "enrolled": 10, "prereqs": ["ECE301"],
               "schedule": {"day": "Wed", "start": "13:30", "end": "15:10"}},
    "MATH210": {"name": "Linear Algebra", "credits": 4, "instructor": "Dr. J. Weiss",
                "capacity": 30, "enrolled": 22, "prereqs": [],
                "schedule": {"day": "Mon", "start": "11:00", "end": "12:30"}},
}

students = {
    "S1001": {"name": "Alex Kim", "year": "Freshman", "completed": [], "registered": []},
    "S1002": {"name": "Jordan Lee", "year": "Sophomore", "completed": ["ECE101"], "registered": ["ECE201"]},
    "S1003": {"name": "Casey Rivera", "year": "Senior", "completed": ["ECE101", "ECE201", "ECE301", "MATH210"],
              "registered": ["ECE401", "ECE360", "ECE350"]},
    "S1004": {"name": "Finn Freas", "year": "Freshman", "completed": ["ECE101"], "registered": []},
    "S1005": {"name": "Dylan", "year": "Freshman", "completed": [], "registered": []},
}


def clean(text):
    return text.strip().upper()


def list_text(items):
    if len(items) == 0:
        return "None"
    text = ""
    for item in items:
        if text != "":
            text = text + ", "
        text = text + item
    return text


def pad(text, width):
    text = str(text)
    if len(text) >= width:
        text = text[:width - 1]
    while len(text) < width:
        text = text + " "
    return text


def to_minutes(time_text):
    parts = time_text.split(":")
    return int(parts[0]) * 60 + int(parts[1])


def schedule_text(course):
    s = course["schedule"]
    return s["day"] + " " + s["start"] + "-" + s["end"]


def times_conflict(a, b):
    if a["day"] != b["day"]:
        return False
    return to_minutes(a["start"]) < to_minutes(b["end"]) and to_minutes(b["start"]) < to_minutes(a["end"])


def remaining_seats(course):
    return course["capacity"] - course["enrolled"]


def total_credits(student):
    total = 0
    for cid in student["registered"]:
        total = total + courses[cid]["credits"]
    return total


def missing_prereqs(student, course):
    missing = []
    for prereq in course["prereqs"]:
        if prereq not in student["completed"]:
            missing.append(prereq)
    return missing


def show_courses(ids):
    if len(ids) == 0:
        print("No courses match.")
        return
    print(pad("ID", 9) + pad("Name", 36) + pad("Cr", 4) + pad("Instructor", 15) + pad("Cap", 5)
          + pad("Enr", 5) + pad("Left", 6) + pad("Schedule", 17) + pad("Prereqs", 16) + "Status")
    print("-" * 117)
    for cid in ids:
        c = courses[cid]
        if remaining_seats(c) <= 0:
            status = "FULL"
        else:
            status = "Open"
        print(pad(cid, 9) + pad(c["name"], 36) + pad(c["credits"], 4) + pad(c["instructor"], 15)
              + pad(c["capacity"], 5) + pad(c["enrolled"], 5) + pad(remaining_seats(c), 6)
              + pad(schedule_text(c), 17) + pad(list_text(c["prereqs"]), 16) + status)


def search_menu():
    print("1. Search by ID or name  2. Available seats  3. By credits  4. By day")
    choice = input("Choice: ").strip()
    found = []
    if choice == "1":
        keyword = input("Search: ").strip().lower()
        for cid in courses:
            if keyword in cid.lower() or keyword in courses[cid]["name"].lower():
                found.append(cid)
    elif choice == "2":
        for cid in courses:
            if remaining_seats(courses[cid]) > 0:
                found.append(cid)
    elif choice == "3":
        text = input("Credits: ").strip()
        if not text.isdigit():
            print("Please enter a whole number.")
            return
        for cid in courses:
            if courses[cid]["credits"] == int(text):
                found.append(cid)
    elif choice == "4":
        day = input("Day (Mon-Fri): ").strip().lower()[:3]
        if day not in DAYS:
            print("Not a valid weekday.")
            return
        for cid in courses:
            if courses[cid]["schedule"]["day"] == DAYS[day]:
                found.append(cid)
    else:
        print("Invalid choice.")
        return
    show_courses(found)


def register(student, cid):
    if cid not in courses:
        print("Registration rejected: course " + cid + " does not exist.")
        return
    course = courses[cid]
    reasons = []
    if cid in student["registered"]:
        reasons.append("You are already registered for " + cid + ".")
    if cid in student["completed"]:
        reasons.append("You have already completed " + cid + ".")
    if remaining_seats(course) <= 0:
        reasons.append(cid + " is full.")
    new_total = total_credits(student) + course["credits"]
    if new_total > MAX_CREDITS:
        reasons.append("This would bring you to " + str(new_total) + " credits (limit " + str(MAX_CREDITS) + ").")
    missing = missing_prereqs(student, course)
    if len(missing) > 0:
        reasons.append("Missing prerequisite(s): " + list_text(missing) + ".")
    for other in student["registered"]:
        if other != cid:
            if times_conflict(course["schedule"], courses[other]["schedule"]):
                reasons.append("Schedule conflict with " + other + " (" + schedule_text(courses[other]) + ").")
    if len(reasons) > 0:
        print("Registration rejected:")
        for reason in reasons:
            print(" -", reason)
        return
    student["registered"].append(cid)
    course["enrolled"] = course["enrolled"] + 1
    print("Registered for " + cid + ". Total credits: " + str(total_credits(student)) + ".")


def drop(student, cid):
    if cid not in student["registered"]:
        print("You are not registered for " + cid + ".")
        return
    student["registered"].remove(cid)
    courses[cid]["enrolled"] = courses[cid]["enrolled"] - 1
    print("Dropped " + cid + ". Total credits: " + str(total_credits(student)) + ".")


def student_menu(sid):
    student = students[sid]
    while True:
        print()
        print("1. My info  2. Register  3. Drop  4. Check prerequisites  0. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            print("Name:", student["name"], "| ID:", sid, "| Year:", student["year"])
            print("Completed:", list_text(student["completed"]))
            print("Registered:", list_text(student["registered"]))
            print("Total credits:", total_credits(student))
        elif choice == "2":
            register(student, clean(input("Course ID: ")))
        elif choice == "3":
            drop(student, clean(input("Course ID: ")))
        elif choice == "4":
            cid = clean(input("Course ID: "))
            if cid not in courses:
                print("That course does not exist.")
            elif len(missing_prereqs(student, courses[cid])) == 0:
                print("All prerequisites for", cid, "are complete.")
            else:
                print("Still needed:", list_text(missing_prereqs(student, courses[cid])))
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


while True:
    print()
    print("=== Course Registration ===")
    print("1. Display all courses  2. Search/filter courses  3. Select student  0. Exit")
    choice = input("Choice: ").strip()
    if choice == "1":
        all_ids = []
        for cid in courses:
            all_ids.append(cid)
        show_courses(all_ids)
    elif choice == "2":
        search_menu()
    elif choice == "3":
        sid = clean(input("Student ID: "))
        if sid in students:
            student_menu(sid)
        else:
            print("No student with that ID.")
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
