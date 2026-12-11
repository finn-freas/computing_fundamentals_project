# schedule.py
# Helper functions for working with meeting times.
#
# A meeting is stored as a dictionary, for example:
#     {"day": "Mon", "start": "10:00", "end": "11:30"}
# Times are stored in 24-hour "HH:MM" format and are always converted to
# minutes since midnight before they are compared (never compared as text).

# Named constants (Lecture 03)
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
DAY_NAMES = {"mon": "Mon", "tue": "Tue", "wed": "Wed", "thu": "Thu", "fri": "Fri"}


def to_minutes(time_text):
    """Convert a "HH:MM" string (24-hour) into minutes since midnight."""
    parts = time_text.split(":")
    hours = int(parts[0])
    minutes = int(parts[1])
    return hours * 60 + minutes


def format_time(time_text):
    """Turn "13:30" into "1:30 PM" so it is easier to read."""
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
    """Turn user input like " monday", "MON" or "Mon" into "Mon".
    Returns None if the text is not a weekday."""
    key = day_text.strip().lower()[:3]
    if key in DAY_NAMES:
        return DAY_NAMES[key]
    return None


def meetings_conflict(meeting_a, meeting_b):
    """Return True if two single meetings overlap.

    Two meetings conflict only if they are on the same day AND their time
    intervals strictly overlap: start_A < end_B and start_B < end_A.
    Back-to-back meetings (one ends at 11:30, the other starts at 11:30)
    do NOT conflict.
    """
    if meeting_a["day"] != meeting_b["day"]:
        return False

    start_a = to_minutes(meeting_a["start"])
    end_a = to_minutes(meeting_a["end"])
    start_b = to_minutes(meeting_b["start"])
    end_b = to_minutes(meeting_b["end"])

    return start_a < end_b and start_b < end_a


def schedules_conflict(meetings_a, meetings_b):
    """Return True if any meeting in list A overlaps any meeting in list B.
    Uses nested loops (Lecture 08)."""
    for meeting_a in meetings_a:
        for meeting_b in meetings_b:
            if meetings_conflict(meeting_a, meeting_b):
                return True
    return False


def schedule_to_text(meetings):
    """Build a readable schedule string such as "Mon/Wed 10:00 AM-11:30 AM".

    If every meeting has the same start and end time, the days are grouped
    together. Otherwise each meeting is listed separately.
    """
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
