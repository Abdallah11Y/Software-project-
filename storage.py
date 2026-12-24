import json
import os
from models import Course, StudentTracker

class StorageManager:
    def __init__(self, filename="data.json"):
        self.filename = filename

    def save_data(self, tracker: StudentTracker):
        data = [course.to_dict() for course in tracker.courses]
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_data(self, tracker: StudentTracker):
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                tracker.courses = [
                    Course(item["course_code"], item["name"], item["credit_hours"], item["grade"])
                    for item in data
                ]
        except json.JSONDecodeError:
            print("Warning: Data file corrupted, starting fresh.")

    def search_courses(self, tracker: StudentTracker, query: str):
        query = query.lower()
        return [c for c in tracker.courses if query in c.course_code.lower() or query in c.name.lower()]

