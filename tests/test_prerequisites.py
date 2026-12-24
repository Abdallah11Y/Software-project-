import pytest
from features.prerequisites import add_rule,check_eligibility

def test_states(store):
    add_rule(store,'a','ADV','ONE'); add_rule(store,'a','ADV','TWO'); add_rule(store,'a','ADV','THREE')
    store.add('a','ONE','One',3,'D'); store.add('a','TWO','Two',3,'F')
    assert check_eligibility(store,'a','adv')=={'ONE':'passed','TWO':'failed','THREE':'missing'}
    assert check_eligibility(store,'b','ADV')=={}

def test_invalid_rules(store):
    add_rule(store,'a','A','B'); add_rule(store,'a','B','C')
    for x,y in [('C','A'),('A','A'),('A','B'),('','B')]:
        with pytest.raises(ValueError): add_rule(store,'a',x,y)
