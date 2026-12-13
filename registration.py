from data import MAX_CREDITS

DAYS = {"mon": "Mon", "tue": "Tue", "wed": "Wed", "thu": "Thu", "fri": "Fri"}


def clean(text):
    return text.strip().upper()


def fix_day(text):
    text = text.strip().lower()[:3]
    if text in DAYS:
        return DAYS[text]
    return ""


def list_text(items):
    if len(items) == 0:
        return "None"
    text = ""
    for item in items:
        if text != "":
            text = text + ", "
        text = text + item
    return text


def to_minutes(time_text):
    parts = time_text.split(":")
    return int(parts[0]) * 60 + int(parts[1])


def format_time(time_text):
    total = to_minutes(time_text)
    hours = total // 60
    minutes = total % 60
    if hours < 12:
        suffix = "AM"
    else:
        suffix = "PM"
    hours = hours % 12
    if hours == 0:
        hours = 12
    if minutes < 10:
        return str(hours) + ":0" + str(minutes) + " " + suffix
    return str(hours) + ":" + str(minutes) + " " + suffix


def schedule_text(course):
    s = course["schedule"]
    return s["day"] + " " + format_time(s["start"]) + "-" + format_time(s["end"])


def times_conflict(a, b):
    if a["day"] != b["day"]:
        return False
    start_a = to_minutes(a["start"])
    end_a = to_minutes(a["end"])
    start_b = to_minutes(b["start"])
    end_b = to_minutes(b["end"])
    return start_a < end_b and start_b < end_a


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
    found = []
    for cid in courses:
        if keyword in cid.lower() or keyword in courses[cid]["name"].lower():
            found.append(cid)
    return found


def with_seats(courses):
    found = []
    for cid in courses:
        if remaining_seats(courses[cid]) > 0:
            found.append(cid)
    return found


def by_credits(courses, credits):
    found = []
    for cid in courses:
        if courses[cid]["credits"] == credits:
            found.append(cid)
    return found


def by_day(courses, day):
    found = []
    for cid in courses:
        if courses[cid]["schedule"]["day"] == day:
            found.append(cid)
    return found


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
        reasons.append("Missing prerequisite(s): " + list_text(missing) + ".")
    for other in student["registered"]:
        if other != cid:
            if times_conflict(course["schedule"], courses[other]["schedule"]):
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
