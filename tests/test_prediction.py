import pytest
from features.prediction import predict_gpa
from models import Course

def test_prediction():
    assert predict_gpa([Course('CS','Intro',3,'A')],[(2,'B')])==3.6
    assert predict_gpa([],[(3,'A')])==4
    assert predict_gpa([],[])==0

@pytest.mark.parametrize('future',[[(0,'A')],[(3,'X')],[(2.5,'B')]])
def test_invalid(future):
    with pytest.raises(ValueError): predict_gpa([],future)
