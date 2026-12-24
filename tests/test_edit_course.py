import pytest
from features.edit_course import edit_course
from webcore import Store

def test_edit(store):
    store.add('a','CS','Intro',3,'B'); store.add('b','CS','Other',3,'B')
    edit_course(store,'a','cs','Updated',4,'A')
    c=Store(store.path).courses('a')[0]
    assert (c.name,c.credit_hours,c.grade)==('Updated',4,'A')
    assert store.gpa('a')==4 and store.gpa('b')==3

@pytest.mark.parametrize('hours,grade',[(0,'A'),(3,'X')])
def test_invalid_edit(store,hours,grade):
    store.add('a','CS','Intro',3,'B')
    with pytest.raises(ValueError): edit_course(store,'a','CS','Changed',hours,grade)
    assert store.courses('a')[0].name=='Intro'

def test_missing(store):
    with pytest.raises(ValueError): edit_course(store,'a','CS','Intro',3,'A')
