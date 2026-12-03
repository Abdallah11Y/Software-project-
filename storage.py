class Course:
    def __init__(self, course_code: str, name: str, credit_hours: int, grade: str):
        self.course_code = course_code
        self.name = name
        self.credit_hours = credit_hours
        self.grade = grade.upper()

    def get_grade_points(self) -> float:
        grade_map = {
            'A+': 4.0, 'A': 4.0, 'A-': 3.7,
            'B+': 3.3, 'B': 3.0, 'B-': 2.7,
            'C+': 2.3, 'C': 2.0, 'C-': 1.7,
            'D+': 1.3, 'D': 1.0, 'F': 0.0
        }
        return grade_map.get(self.grade, 0.0)

    def to_dict(self):
        return {
            "course_code": self.course_code,
            "name": self.name,
            "credit_hours": self.credit_hours,
            "grade": self.grade
        }


class StudentTracker:
    def __init__(self):
        self.courses = []

    def add_course(self, course: Course):
        self.courses.append(course)

    def calculate_gpa(self) -> float:
        if not self.courses:
            return 0.0
        total_points = sum(c.get_grade_points() * c.credit_hours for c in self.courses)
        total_hours = sum(c.credit_hours for c in self.courses)
        return round(total_points / total_hours, 2) if total_hours > 0 else 0.0