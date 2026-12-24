import pytest
from features.delete_course import delete_course
from webcore import Store

def test_delete(store):
    store.add('a','CS','Intro',3,'A'); store.add('a','M','Math',3,'B'); store.add('b','CS','Other',3,'A')
    delete_course(store,'a','cs')
    assert store.gpa('a')==3 and len(store.courses('b'))==1
    assert [c.course_code for c in Store(store.path).courses('a')]==['M']

def test_missing(store):
    with pytest.raises(ValueError): delete_course(store,'a','CS')

def test_cascade(store):
    store.add('a','CS','Intro',3,'A')
    with store.connection() as db:
        db.execute('INSERT INTO semesters VALUES (?,?)',('a','Fall'))
        db.execute('INSERT INTO semester_courses VALUES (?,?,?)',('a','CS','Fall'))
    delete_course(store,'a','CS')
    with store.connection() as db: assert db.execute('SELECT COUNT(*) FROM semester_courses').fetchone()[0]==0
