DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
DAY_NAMES = {"mon": "Mon", "tue": "Tue", "wed": "Wed", "thu": "Thu", "fri": "Fri"}


def to_minutes(time_text):
    parts = time_text.split(":")
    hours = int(parts[0])
    minutes = int(parts[1])
    return hours * 60 + minutes


def format_time(time_text):
    total = to_minutes(time_text)
    hours = total // 60
    minutes = total % 60

    if hours < 12:
        suffix = "AM"
    else:
        suffix = "PM"

    display_hour = hours % 12
    if display_hour == 0:
        display_hour = 12

    if minutes < 10:
        minute_text = "0" + str(minutes)
    else:
        minute_text = str(minutes)

    return str(display_hour) + ":" + minute_text + " " + suffix


def normalize_day(day_text):
    key = day_text.strip().lower()[:3]
    if key in DAY_NAMES:
        return DAY_NAMES[key]
    return None


def meetings_conflict(meeting_a, meeting_b):
    if meeting_a["day"] != meeting_b["day"]:
        return False

    start_a = to_minutes(meeting_a["start"])
    end_a = to_minutes(meeting_a["end"])
    start_b = to_minutes(meeting_b["start"])
    end_b = to_minutes(meeting_b["end"])

    return start_a < end_b and start_b < end_a


def schedules_conflict(meetings_a, meetings_b):
    for meeting_a in meetings_a:
        for meeting_b in meetings_b:
            if meetings_conflict(meeting_a, meeting_b):
                return True
    return False


def schedule_to_text(meetings):
    if len(meetings) == 0:
        return "TBA"

    same_times = True
    first = meetings[0]
    for meeting in meetings:
        if meeting["start"] != first["start"] or meeting["end"] != first["end"]:
            same_times = False

    if same_times:
        days = ""
        for meeting in meetings:
            if days != "":
                days = days + "/"
            days = days + meeting["day"]
        return days + " " + format_time(first["start"]) + "-" + format_time(first["end"])

    text = ""
    for meeting in meetings:
        if text != "":
            text = text + ", "
        text = text + meeting["day"] + " " + format_time(meeting["start"]) + "-" + format_time(meeting["end"])
    return text
