MAX_CREDITS = 13


def load_data():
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
        "ECE399": {"name": "Engineering Seminar", "credits": 1, "instructor": "Dr. S. Brooks",
                   "capacity": 40, "enrolled": 20, "prereqs": [],
                   "schedule": {"day": "Fri", "start": "15:30", "end": "16:30"}},
        "ECE401": {"name": "Machine Learning", "credits": 4, "instructor": "Dr. P. Nair",
                   "capacity": 20, "enrolled": 10, "prereqs": ["ECE301"],
                   "schedule": {"day": "Wed", "start": "13:30", "end": "15:10"}},
        "MATH210": {"name": "Linear Algebra", "credits": 4, "instructor": "Dr. J. Weiss",
                    "capacity": 30, "enrolled": 22, "prereqs": [],
                    "schedule": {"day": "Mon", "start": "11:00", "end": "12:30"}},
        "PHYS151": {"name": "Physics for Engineering", "credits": 4, "instructor": "Dr. E. Novak",
                    "capacity": 40, "enrolled": 38, "prereqs": [],
                    "schedule": {"day": "Thu", "start": "13:00", "end": "14:40"}},
    }
    students = {
        "S1001": {"name": "Alex Kim", "year": "Freshman", "completed": [], "registered": []},
        "S1002": {"name": "Jordan Lee", "year": "Sophomore", "completed": ["ECE101"],
                  "registered": ["ECE201"]},
        "S1003": {"name": "Casey Rivera", "year": "Senior",
                  "completed": ["ECE101", "ECE201", "ECE301", "MATH210"],
                  "registered": ["ECE401", "ECE360", "PHYS151"]},
    }
    return courses, students
