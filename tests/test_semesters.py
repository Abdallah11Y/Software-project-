import pytest
from features.semesters import create_semester,list_semesters,assign_course,semester_summary
from webcore import Store

def test_semesters(store):
    create_semester(store,'a','Fall'); create_semester(store,'a','Spring')
    assert semester_summary(store,'a','Fall')['gpa']==0
    store.add('a','CS','Intro',3,'A'); store.add('a','M','Math',2,'B')
    assign_course(store,'a','CS','Fall'); assign_course(store,'a','M','Fall')
    summary=semester_summary(Store(store.path),'a','Fall')
    assert summary['gpa']==3.6 and summary['credits']==5
    assign_course(store,'a','CS','Spring')
    assert semester_summary(store,'a','Fall')['credits']==2
    assert list_semesters(store,'b')==[]

def test_invalid(store):
    create_semester(store,'a','Fall')
    with pytest.raises(ValueError): create_semester(store,'a','Fall')
    with pytest.raises(ValueError): create_semester(store,'a',' ')
    with pytest.raises(ValueError): assign_course(store,'a','missing','Fall')
