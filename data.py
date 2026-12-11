# data.py
# Starting data for the registration system.
#
# Each course and student is stored as a dictionary (Lecture 13) so the data
# is easy to read and change. registration_system.py turns these dictionaries
# into Course and Student objects when the program starts.
#
# NOTE: "enrolled" is the number of students already in the course when the
# program starts. It INCLUDES the students listed below who are already
# registered for that course, plus other students who are not in this demo.

MAX_CREDITS = 13   # credit limit is inclusive: exactly 13 is allowed

COURSES = [
    {"id": "ECE101", "name": "Introduction to Python Programming", "credits": 4,
     "instructor": "Dr. A. Lin", "capacity": 30, "enrolled": 12,
     "meetings": [{"day": "Tue", "start": "09:00", "end": "10:40"},
                  {"day": "Fri", "start": "09:00", "end": "10:40"}],
     "prerequisites": []},

    {"id": "ECE201", "name": "Data Structures", "credits": 4,
     "instructor": "Dr. R. Patel", "capacity": 25, "enrolled": 18,
     "meetings": [{"day": "Mon", "start": "10:00", "end": "11:30"},
                  {"day": "Wed", "start": "10:00", "end": "11:30"}],
     "prerequisites": ["ECE101"]},

    {"id": "ECE301", "name": "Algorithms", "credits": 4,
     "instructor": "Dr. M. Gomez", "capacity": 20, "enrolled": 15,
     "meetings": [{"day": "Tue", "start": "13:30", "end": "15:10"},
                  {"day": "Thu", "start": "13:30", "end": "15:10"}],
     "prerequisites": ["ECE201"]},

    {"id": "ECE350", "name": "Artificial Intelligence", "credits": 4,
     "instructor": "Dr. K. Sato", "capacity": 3, "enrolled": 3,
     "meetings": [{"day": "Mon", "start": "14:00", "end": "15:40"},
                  {"day": "Thu", "start": "09:50", "end": "11:30"}],
     "prerequisites": ["ECE201"]},

    {"id": "ECE360", "name": "Digital Signal Processing", "credits": 4,
     "instructor": "Dr. L. Okafor", "capacity": 20, "enrolled": 9,
     "meetings": [{"day": "Tue", "start": "10:00", "end": "11:40"},
                  {"day": "Thu", "start": "10:00", "end": "11:40"}],
     "prerequisites": ["ECE201", "MATH210"]},

    {"id": "ECE401", "name": "Machine Learning", "credits": 4,
     "instructor": "Dr. P. Nair", "capacity": 20, "enrolled": 10,
     "meetings": [{"day": "Wed", "start": "13:30", "end": "15:10"},
                  {"day": "Fri", "start": "13:30", "end": "15:10"}],
     "prerequisites": ["ECE301"]},

    {"id": "ECE111", "name": "Python Programming Lab", "credits": 1,
     "instructor": "Dr. A. Lin", "capacity": 15, "enrolled": 6,
     "meetings": [{"day": "Mon", "start": "11:30", "end": "13:00"}],
     "prerequisites": []},

    {"id": "ECE399", "name": "Engineering Seminar", "credits": 1,
     "instructor": "Dr. S. Brooks", "capacity": 40, "enrolled": 20,
     "meetings": [{"day": "Fri", "start": "15:30", "end": "16:30"}],
     "prerequisites": []},

    {"id": "MATH120", "name": "Calculus I", "credits": 4,
     "instructor": "Dr. H. Reyes", "capacity": 35, "enrolled": 30,
     "meetings": [{"day": "Mon", "start": "08:00", "end": "09:40"},
                  {"day": "Wed", "start": "08:00", "end": "09:40"}],
     "prerequisites": []},

    {"id": "MATH210", "name": "Linear Algebra", "credits": 4,
     "instructor": "Dr. J. Weiss", "capacity": 30, "enrolled": 22,
     "meetings": [{"day": "Mon", "start": "11:00", "end": "12:30"},
                  {"day": "Wed", "start": "11:00", "end": "12:30"}],
     "prerequisites": ["MATH120"]},

    {"id": "PHYS151", "name": "Physics for Engineering", "credits": 4,
     "instructor": "Dr. E. Novak", "capacity": 40, "enrolled": 38,
     "meetings": [{"day": "Tue", "start": "11:45", "end": "13:25"},
                  {"day": "Thu", "start": "11:45", "end": "13:25"}],
     "prerequisites": []},

    {"id": "ENGW101", "name": "First-Year Writing", "credits": 4,
     "instructor": "Prof. D. Marsh", "capacity": 20, "enrolled": 19,
     "meetings": [{"day": "Wed", "start": "15:30", "end": "17:10"},
                  {"day": "Fri", "start": "11:00", "end": "12:40"}],
     "prerequisites": []},
]

STUDENTS = [
    {"id": "S1001", "name": "Alex Kim", "year": "Freshman",
     "completed": [],
     "registered": []},

    {"id": "S1002", "name": "Jordan Lee", "year": "Sophomore",
     "completed": ["ECE101", "MATH120"],
     "registered": ["ECE201"]},

    {"id": "S1003", "name": "Taylor Morgan", "year": "Junior",
     "completed": ["ECE101", "ECE201", "MATH120", "MATH210"],
     "registered": ["ECE301", "ECE360"]},

    {"id": "S1004", "name": "Casey Rivera", "year": "Senior",
     "completed": ["ECE101", "ECE201", "ECE301", "MATH120", "MATH210"],
     "registered": ["ECE401", "PHYS151", "ENGW101"]},

    {"id": "S1005", "name": "Riley Chen", "year": "Sophomore",
     "completed": ["ECE101"],
     "registered": []},
]
