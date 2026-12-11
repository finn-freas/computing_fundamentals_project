# test_registration.py
# Tests for the registration rules. Run with:  python test_registration.py
# Each test builds a fresh RegistrationSystem so tests do not affect each other.

from registration_system import RegistrationSystem
from schedule import to_minutes, meetings_conflict, format_time


# ----- Task 6: time handling and conflicts -----
def test_times_compared_as_numbers():
    # As text, "9:00" > "10:00" (wrong). As minutes, 9:00 comes first.
    assert to_minutes("09:00") < to_minutes("10:00")
    assert to_minutes("13:30") == 810
    assert format_time("13:30") == "1:30 PM"
    assert format_time("00:15") == "12:15 AM"
    assert format_time("12:00") == "12:00 PM"


def test_overlap_same_day_conflicts():
    a = {"day": "Mon", "start": "10:00", "end": "11:30"}
    b = {"day": "Mon", "start": "11:00", "end": "12:30"}
    assert meetings_conflict(a, b)
    assert meetings_conflict(b, a)


def test_back_to_back_is_not_conflict():
    a = {"day": "Mon", "start": "10:00", "end": "11:30"}
    b = {"day": "Mon", "start": "11:30", "end": "13:00"}
    assert not meetings_conflict(a, b)


def test_different_days_never_conflict():
    a = {"day": "Mon", "start": "10:00", "end": "11:30"}
    b = {"day": "Tue", "start": "10:00", "end": "11:30"}
    assert not meetings_conflict(a, b)


# ----- Task 1 / 2 -----
def test_remaining_seats_calculated():
    system = RegistrationSystem()
    course = system.find_course("ECE201")
    assert course.get_remaining_seats() == course.get_capacity() - course.get_enrolled()
    assert system.find_course("ECE350").is_full()


def test_ids_case_insensitive_and_trimmed():
    system = RegistrationSystem()
    assert system.find_course(" ece101") is not None
    assert system.find_student("  s1002 ") is not None
    assert system.find_student("S9999") is None


def test_seeded_credits():
    system = RegistrationSystem()
    assert system.find_student("S1004").get_total_credits() == 12
    assert system.find_student("S1001").get_total_credits() == 0


# ----- Task 3 -----
def test_partial_case_insensitive_search():
    system = RegistrationSystem()
    results = system.search_courses("python")
    ids = []
    for course in results:
        ids.append(course.get_id())
    assert "ECE101" in ids
    assert "ECE111" in ids


def test_filters():
    system = RegistrationSystem()
    for course in system.courses_with_seats():
        assert not course.is_full()
    for course in system.courses_by_credits(1):
        assert course.get_credits() == 1
    assert len(system.courses_by_credits(1)) == 2
    for course in system.courses_by_day("friday"):
        assert course.meets_on("Fri")
    assert system.courses_by_day("Sunday") == []


# ----- Task 4: each rule -----
def test_successful_registration_updates_both_records():
    system = RegistrationSystem()
    course = system.find_course("ECE101")
    before = course.get_enrolled()
    success, messages = system.register("S1001", "ece101 ")
    student = system.find_student("S1001")
    assert success
    assert student.is_registered("ECE101")
    assert student.get_total_credits() == 4
    assert course.get_enrolled() == before + 1
    assert course.get_remaining_seats() == course.get_capacity() - before - 1


def test_course_must_exist():
    system = RegistrationSystem()
    success, messages = system.register("S1001", "XYZ999")
    assert not success
    assert "does not exist" in messages[0]


def test_unknown_student_rejected():
    system = RegistrationSystem()
    success, messages = system.register("S0000", "ECE101")
    assert not success


def test_cannot_register_twice():
    system = RegistrationSystem()
    success, messages = system.register("S1002", "ECE201")
    assert not success
    assert "already registered" in messages[0]


def test_cannot_register_completed_course():
    system = RegistrationSystem()
    success, messages = system.register("S1002", "ECE101")
    assert not success
    assert "already completed" in messages[0]


def test_full_course_rejected():
    system = RegistrationSystem()
    success, messages = system.register("S1005", "ECE350")  # Riley has ECE101 only
    assert not success
    found = False
    for message in messages:
        if "full" in message:
            found = True
    assert found


def test_credit_limit_is_inclusive():
    system = RegistrationSystem()
    # Casey has 12 credits. A 1-credit course brings the total to exactly 13: allowed.
    success, messages = system.register("S1004", "ECE399")
    assert success
    assert system.find_student("S1004").get_total_credits() == 13
    # Another 1-credit course would make 14: rejected.
    success, messages = system.register("S1004", "ECE111")
    assert not success
    assert "Credit limit" in messages[0]


def test_missing_prerequisite_rejected():
    system = RegistrationSystem()
    success, messages = system.register("S1001", "ECE201")  # needs ECE101
    assert not success
    assert "ECE101" in messages[0]


def test_multiple_prerequisites_all_required():
    system = RegistrationSystem()
    student = system.find_student("S1002")      # has ECE101, MATH120 only
    course = system.find_course("ECE360")       # needs ECE201 AND MATH210
    missing = system.missing_prerequisites(student, course)
    assert missing == ["ECE201", "MATH210"]
    student3 = system.find_student("S1003")     # has both
    assert system.missing_prerequisites(student3, course) == []


def test_schedule_conflict_rejected():
    system = RegistrationSystem()
    # Jordan is in ECE201 (Mon/Wed 10:00-11:30); MATH210 is Mon/Wed 11:00-12:30.
    success, messages = system.register("S1002", "MATH210")
    assert not success
    assert "conflict" in messages[0]


def test_back_to_back_registration_allowed():
    system = RegistrationSystem()
    # ECE111 lab is Mon 11:30-13:00, right after ECE201 ends at 11:30.
    success, messages = system.register("S1002", "ECE111")
    assert success


def test_all_violations_reported():
    system = RegistrationSystem()
    # Riley (ECE101 only) -> ECE350: full AND missing ECE201.
    success, messages = system.register("S1005", "ECE350")
    assert not success
    assert len(messages) >= 2


# ----- Task 7: drop -----
def test_drop_updates_records():
    system = RegistrationSystem()
    course = system.find_course("ECE201")
    before = course.get_enrolled()
    success, message = system.drop("S1002", " ece201")
    student = system.find_student("S1002")
    assert success
    assert not student.is_registered("ECE201")
    assert student.get_total_credits() == 0
    assert course.get_enrolled() == before - 1
    assert not student.has_completed("ECE201")   # dropping is not completing


def test_drop_not_registered_rejected():
    system = RegistrationSystem()
    success, message = system.drop("S1001", "ECE101")
    assert not success
    assert "not registered" in message


def test_freed_seat_available_immediately():
    system = RegistrationSystem()
    # ECE350 is full (3/3). When a seat is freed, another student can take it at once.
    course = system.find_course("ECE350")
    course.remove_student()             # one of the existing students leaves
    assert not course.is_full()
    success, messages = system.register("S1004", "ECE350")  # Casey: has ECE201, 12 credits -> 16
    assert not success                                        # rejected by credit limit
    system.drop("S1004", "PHYS151")                           # Casey now has 8 credits
    success, messages = system.register("S1004", "ECE350")
    assert success
    assert course.is_full()


def test_reregister_after_drop_rechecks_rules():
    system = RegistrationSystem()
    system.drop("S1002", "ECE201")
    success, messages = system.register("S1002", "ECE201")
    assert success
    # Drop again, fill the seat with other students, then re-registering fails.
    system.drop("S1002", "ECE201")
    course = system.find_course("ECE201")
    while not course.is_full():
        course.add_student()
    success, messages = system.register("S1002", "ECE201")
    assert not success


# ----------------------------------------------------------------------
TESTS = [
    test_times_compared_as_numbers, test_overlap_same_day_conflicts,
    test_back_to_back_is_not_conflict, test_different_days_never_conflict,
    test_remaining_seats_calculated, test_ids_case_insensitive_and_trimmed,
    test_seeded_credits, test_partial_case_insensitive_search, test_filters,
    test_successful_registration_updates_both_records, test_course_must_exist,
    test_unknown_student_rejected, test_cannot_register_twice,
    test_cannot_register_completed_course, test_full_course_rejected,
    test_credit_limit_is_inclusive, test_missing_prerequisite_rejected,
    test_multiple_prerequisites_all_required, test_schedule_conflict_rejected,
    test_back_to_back_registration_allowed, test_all_violations_reported,
    test_drop_updates_records, test_drop_not_registered_rejected,
    test_freed_seat_available_immediately, test_reregister_after_drop_rechecks_rules,
]

if __name__ == "__main__":
    for test in TESTS:
        print("Running", test.__name__, "...")
        test()
    print()
    print("All", len(TESTS), "tests passed.")
