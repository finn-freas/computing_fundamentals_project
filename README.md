# Advanced University Course Registration System

EECE2140 Computing Fundamentals for Engineers, final project.

A menu-driven Python program that simulates a university registration system. It manages courses and students, enforces the registration rules, and keeps enrollment counts accurate as students register for and drop courses.

## How to run

You need Python 3. No extra packages are required.

```
python main.py               # start the menu-driven program
python test_registration.py  # run the automated tests
```

## Project files

| File | What it contains |
|---|---|
| `main.py` | Menus, user input and validation, and all printed output, including the formatted course table |
| `registration_system.py` | `RegistrationSystem` class: stores all courses and students in dictionaries and enforces every registration rule |
| `course.py` | `Course` class with private data members, calculated remaining seats, and search helpers |
| `student.py` | `Person` base class and `Student` child class (inheritance, `super()`, method overriding) |
| `schedule.py` | Time conversion and schedule-conflict functions |
| `data.py` | Starting course and student data, plus the credit limit constant |
| `test_registration.py` | 25 tests that cover every rule and edge case in the assignment |

## Sample data

| Student ID | Name | Year | Completed | Registered |
|---|---|---|---|---|
| S1001 | Alex Kim | Freshman | none | none |
| S1002 | Jordan Lee | Sophomore | ECE101, MATH120 | ECE201 |
| S1003 | Taylor Morgan | Junior | ECE101, ECE201, MATH120, MATH210 | ECE301, ECE360 |
| S1004 | Casey Rivera | Senior | ECE101, ECE201, ECE301, MATH120, MATH210 | ECE401, PHYS151, ENGW101 (12 credits) |
| S1005 | Riley Chen | Sophomore | ECE101 | none |

The course list contains 12 courses, including every course in the assignment's prerequisite table. ECE350 starts full, so it shows the FULL marker. ECE360 needs two prerequisites (ECE201 and MATH210).

A course's `enrolled` number in `data.py` is its starting enrollment. It includes the demo students already registered for that course plus other students who aren't in the demo.

## How each task is implemented

**Task 1: Display courses.** `print_course_table()` in `main.py` prints every required field in aligned columns. A Status column marks full courses as FULL. Remaining seats are never stored; `Course.get_remaining_seats()` calculates them as `capacity - enrolled`.

**Task 2: Student information.** Each student has a name, a unique ID, an academic year, a list of completed courses, a list of registered courses, and total credits. Choosing "Select a student" asks for an ID and opens the student menu only if that student exists.

**Task 3: Search and filter.** You can search by course ID or name (partial and case-insensitive, so `python` matches "Introduction to Python Programming"). You can also show only courses with open seats, filter by credit hours, or filter by meeting day (`fri`, `Friday` and `FRI` all work).

**Task 4: Register.** `RegistrationSystem.check_registration()` checks all six rules and returns a list of every rule the registration breaks, not just the first one:
1. The course must exist.
2. The student can't already be registered for the course or have completed it.
3. The course must have an open seat.
4. Total credits can't exceed 13. The limit is inclusive: exactly 13 is allowed and 14 is rejected.
5. Every prerequisite must be completed.
6. The course can't conflict with the student's schedule.

Student and course IDs are matched case-insensitively, with leading and trailing spaces ignored. A successful registration updates both the student record and the course record.

**Task 5: Prerequisites.** `missing_prerequisites()` returns the prerequisites the student hasn't completed. Courses can have more than one prerequisite, and all of them are required. The student menu has a "Check prerequisites" option.

**Task 6: Schedule conflicts.** Each meeting is stored as `{"day": "Mon", "start": "10:00", "end": "11:30"}`. Times are converted to minutes since midnight before they are compared. Two meetings conflict only if they are on the same day and `start_A < end_B and start_B < end_A`, so back-to-back classes are allowed. A course can meet more than once a week; every pair of meetings is checked with nested loops.

**Task 7: Drop.** `drop()` first checks that the student is registered for the course. It then removes the course, reduces the student's credits, and frees the seat right away. A dropped course is not added to the completed courses. Registering for the course again goes through all of the Task 4 rules again.

## Course concepts used

- Variables, named constants, and console input (Lecture 3)
- `if`, `if-else`, `if-elif-else`, and logical operators (Lectures 4-5)
- `while` and `for` loops, `range`, nested loops, `break` and `continue` (Lectures 6-9)
- Functions with return values, default and keyword arguments, and multiple return values (Lectures 10-11)
- Lists (searching, `sort`, copying to avoid aliasing), tuples, and dictionaries (Lectures 12-13)
- Classes, constructors, `self`, and encapsulation with private members and getter methods (Lecture 14)
- Inheritance, `super()`, constructor chaining, and method overriding (Lecture 15)
- Git and GitHub for version control

Input validation uses `str.isdigit()` and menu loops instead of `try`/`except`. The only features used that the lectures didn't cover are a few string methods the assignment itself requires (`strip`, `upper`, `lower`, `split`, `isdigit`).
