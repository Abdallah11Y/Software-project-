"""SQLite-backed, isolated demonstration workspaces for EduTrack."""
from contextlib import contextmanager
from pathlib import Path
import sqlite3
from models import Course, StudentTracker

GRADES = ('A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'F')

def validated_course(code, name, hours, grade):
    code, name, grade = code.strip().upper(), name.strip(), grade.strip().upper()
    if not code or not name:
        raise ValueError('Course code and name are required.')
    if not isinstance(hours, int) or isinstance(hours, bool) or not 1 <= hours <= 30:
        raise ValueError('Credit hours must be an integer from 1 to 30.')
    if grade not in GRADES:
        raise ValueError('Unsupported grade.')
    return Course(code, name, hours, grade)

class Store:
    def __init__(self, path):
        self.path = str(path)
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        with self.connection() as db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS courses (
              workspace TEXT NOT NULL, code TEXT NOT NULL, name TEXT NOT NULL,
              hours INTEGER NOT NULL CHECK(hours BETWEEN 1 AND 30), grade TEXT NOT NULL,
              PRIMARY KEY(workspace, code));
            CREATE TABLE IF NOT EXISTS semesters (
              workspace TEXT NOT NULL, name TEXT NOT NULL, PRIMARY KEY(workspace, name));
            CREATE TABLE IF NOT EXISTS semester_courses (
              workspace TEXT NOT NULL, code TEXT NOT NULL, semester TEXT NOT NULL,
              PRIMARY KEY(workspace, code),
              FOREIGN KEY(workspace, code) REFERENCES courses(workspace, code) ON DELETE CASCADE,
              FOREIGN KEY(workspace, semester) REFERENCES semesters(workspace, name) ON DELETE CASCADE);
            CREATE TABLE IF NOT EXISTS prerequisites (
              workspace TEXT NOT NULL, target TEXT NOT NULL, required TEXT NOT NULL,
              PRIMARY KEY(workspace, target, required), CHECK(target <> required));
            """)

    @contextmanager
    def connection(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys = ON')
        try:
            with db:
                yield db
        finally:
            db.close()

    def add(self, workspace, code, name, hours, grade):
        course = validated_course(code, name, hours, grade)
        try:
            with self.connection() as db:
                db.execute('INSERT INTO courses VALUES (?, ?, ?, ?, ?)',
                           (workspace, course.course_code, course.name, course.credit_hours, course.grade))
        except sqlite3.IntegrityError as exc:
            raise ValueError('Course code already exists.') from exc

    def courses(self, workspace, query=''):
        query = query.strip().casefold()
        with self.connection() as db:
            rows = db.execute('SELECT code,name,hours,grade FROM courses WHERE workspace=? ORDER BY code',
                              (workspace,)).fetchall()
        return [Course(r['code'], r['name'], r['hours'], r['grade']) for r in rows
                if query in r['code'].casefold() or query in r['name'].casefold()]

    def gpa(self, workspace):
        tracker = StudentTracker()
        for course in self.courses(workspace):
            tracker.add_course(course)
        return tracker.calculate_gpa()
