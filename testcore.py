import unittest
from models import Course, StudentTracker

class TestEduTrack(unittest.TestCase):
    def test_gpa_calculation(self):
        tracker = StudentTracker()
        tracker.add_course(Course("CS101", "Programming 1", 3, "A"))
        tracker.add_course(Course("MATH1", "Calculus", 3, "B"))
        self.assertEqual(tracker.calculate_gpa(), 3.5)

if __name__ == '__main__':
    unittest.main()