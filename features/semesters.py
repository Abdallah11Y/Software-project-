import sqlite3
from models import StudentTracker

def create_semester(store,wid,name):
    name=name.strip()
    if not name: raise ValueError('Semester name is required.')
    try:
        with store.connection() as db: db.execute('INSERT INTO semesters VALUES (?,?)',(wid,name))
    except sqlite3.IntegrityError as e: raise ValueError('Semester already exists.') from e

def list_semesters(store,wid):
    with store.connection() as db: return [r['name'] for r in db.execute('SELECT name FROM semesters WHERE workspace=? ORDER BY name',(wid,))]

def assign_course(store,wid,code,semester):
    try:
        with store.connection() as db:
            db.execute('INSERT INTO semester_courses VALUES (?,?,?) ON CONFLICT(workspace,code) DO UPDATE SET semester=excluded.semester',(wid,code.strip().upper(),semester))
    except sqlite3.IntegrityError as e: raise ValueError('Course or semester not found.') from e

def semester_summary(store,wid,semester):
    if semester not in list_semesters(store,wid): raise ValueError('Semester not found.')
    with store.connection() as db:
        codes={r['code'] for r in db.execute('SELECT code FROM semester_courses WHERE workspace=? AND semester=?',(wid,semester))}
    tracker=StudentTracker()
    for c in store.courses(wid):
        if c.course_code in codes: tracker.add_course(c)
    return {'courses':tracker.courses,'credits':sum(c.credit_hours for c in tracker.courses),'gpa':tracker.calculate_gpa()}
