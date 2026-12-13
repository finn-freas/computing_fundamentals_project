from data import load_data
from registration import times_conflict, register, drop, search

mon_10 = {"day": "Mon", "start": "10:00", "end": "11:30"}
assert times_conflict(mon_10, {"day": "Mon", "start": "11:00", "end": "12:30"})
assert not times_conflict(mon_10, {"day": "Mon", "start": "11:30", "end": "13:00"})
assert not times_conflict(mon_10, {"day": "Tue", "start": "10:00", "end": "11:30"})

courses, students = load_data()
assert "ECE101" in search(courses, "python")

jordan = students["S1002"]
assert not register(jordan, "MATH210", courses)[0]
assert register(jordan, " ece111", courses)[0]
assert not register(jordan, "ECE201", courses)[0]

casey = students["S1003"]
assert register(casey, "ECE399", courses)[0]
assert not register(casey, "ECE111", courses)[0]

alex = students["S1001"]
assert not register(alex, "ECE201", courses)[0]
assert len(register(alex, "ECE350", courses)[1]) >= 2

before = courses["ECE201"]["enrolled"]
assert drop(jordan, "ECE201", courses)[0]
assert courses["ECE201"]["enrolled"] == before - 1
assert "ECE201" not in jordan["completed"]
assert not drop(jordan, "ECE201", courses)[0]

print("All tests passed.")
