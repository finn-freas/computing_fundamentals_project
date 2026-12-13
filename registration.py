from data import MAX_CREDITS

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]


def clean(text):
    return text.strip().upper()


def to_minutes(time_text):
    parts = time_text.split(":")
    return int(parts[0]) * 60 + int(parts[1])


def format_time(time_text):
    hours, minutes = to_minutes(time_text) // 60, to_minutes(time_text) % 60
    suffix = "AM" if hours < 12 else "PM"
    hours = hours % 12
    if hours == 0:
        hours = 12
    return str(hours) + ":" + str(minutes).zfill(2) + " " + suffix


def schedule_text(course):
    s = course["schedule"]
    return s["day"] + " " + format_time(s["start"]) + "-" + format_time(s["end"])


def times_conflict(a, b):
    if a["day"] != b["day"]:
        return False
    return to_minutes(a["start"]) < to_minutes(b["end"]) and to_minutes(b["start"]) < to_minutes(a["end"])


def remaining_seats(course):
    return course["capacity"] - course["enrolled"]


def total_credits(student, courses):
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


def search(courses, keyword):
    keyword = keyword.strip().lower()
    return [cid for cid in courses if keyword in cid.lower() or keyword in courses[cid]["name"].lower()]


def with_seats(courses):
    return [cid for cid in courses if remaining_seats(courses[cid]) > 0]


def by_credits(courses, credits):
    return [cid for cid in courses if courses[cid]["credits"] == credits]


def by_day(courses, day):
    day = day.strip()[:3].capitalize()
    return [cid for cid in courses if courses[cid]["schedule"]["day"] == day]


def check_registration(student, cid, courses):
    if cid not in courses:
        return ["Course " + cid + " does not exist."]
    course = courses[cid]
    reasons = []
    if cid in student["registered"]:
        reasons.append("You are already registered for " + cid + ".")
    if cid in student["completed"]:
        reasons.append("You have already completed " + cid + ".")
    if remaining_seats(course) <= 0:
        reasons.append(cid + " is full.")
    new_total = total_credits(student, courses) + course["credits"]
    if new_total > MAX_CREDITS:
        reasons.append("This would bring you to " + str(new_total) + " credits (limit " + str(MAX_CREDITS) + ").")
    missing = missing_prereqs(student, course)
    if len(missing) > 0:
        reasons.append("Missing prerequisite(s): " + ", ".join(missing) + ".")
    for other in student["registered"]:
        if other != cid and times_conflict(course["schedule"], courses[other]["schedule"]):
            reasons.append("Schedule conflict with " + other + " (" + schedule_text(courses[other]) + ").")
    return reasons


def register(student, cid, courses):
    cid = clean(cid)
    reasons = check_registration(student, cid, courses)
    if len(reasons) > 0:
        return False, reasons
    student["registered"].append(cid)
    courses[cid]["enrolled"] = courses[cid]["enrolled"] + 1
    return True, ["Registered for " + cid + ". Total credits: " + str(total_credits(student, courses)) + "."]


def drop(student, cid, courses):
    cid = clean(cid)
    if cid not in student["registered"]:
        return False, "You are not registered for " + cid + "."
    student["registered"].remove(cid)
    courses[cid]["enrolled"] = courses[cid]["enrolled"] - 1
    return True, "Dropped " + cid + ". Total credits: " + str(total_credits(student, courses)) + "."
