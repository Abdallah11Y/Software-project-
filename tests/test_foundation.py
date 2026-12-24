import pytest
from webcore import Store

def test_add_search_gpa(store):
    store.add('a',' cs101 ','Programming',3,'a')
    store.add('a','MATH','Calculus',2,'B')
    assert store.gpa('a') == 3.6
    assert [c.course_code for c in store.courses('a','program')] == ['CS101']
    assert len(store.courses('a','math')) == 1

def test_empty_and_isolated(store):
    store.add('a','CS','Intro',3,'A')
    assert store.courses('b') == []
    assert store.gpa('b') == 0.0
    store.add('b','CS','Other',2,'F')
    assert store.gpa('a') == 4.0 and store.gpa('b') == 0.0

@pytest.mark.parametrize('code,name,hours,grade',[('', 'Name',3,'A'),('X','',3,'A'),('X','Name',0,'A'),('X','Name',31,'A'),('X','Name',3.5,'A'),('X','Name',True,'A'),('X','Name',3,'Z')])
def test_invalid(store,code,name,hours,grade):
    with pytest.raises(ValueError): store.add('a',code,name,hours,grade)
    assert store.courses('a') == []

def test_duplicate_and_persistence(store):
    store.add('a','CS','Intro',3,'A')
    with pytest.raises(ValueError): store.add('a','cs','Duplicate',2,'B')
    assert Store(store.path).courses('a')[0].name == 'Intro'
