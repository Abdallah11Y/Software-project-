import streamlit as st
from ui_common import workspace,demo_notice
from webcore import GRADES
from features.prediction import predict_gpa
st.title('GPA Prediction'); demo_notice(); store,wid=workspace()
st.metric('Current GPA',f'{store.gpa(wid):.2f}')
n=st.number_input('Number of hypothetical courses',1,12,1,step=1)
future=[]
for i in range(int(n)):
    a,b=st.columns(2)
    hours=a.number_input(f'Course {i+1} credits',1,30,3,step=1)
    grade=b.selectbox(f'Course {i+1} expected grade',GRADES)
    future.append((int(hours),grade))
st.metric('Predicted cumulative GPA',f'{predict_gpa(store.courses(wid),future):.2f}')
st.caption('Hypothetical grades are not saved.')
