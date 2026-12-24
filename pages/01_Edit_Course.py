import streamlit as st
from ui_common import workspace, demo_notice
from webcore import GRADES
from features.edit_course import edit_course
st.title('Edit Course'); demo_notice()
store,wid=workspace(); courses=store.courses(wid)
if not courses: st.info('Add a course first.'); st.stop()
code=st.selectbox('Course', [c.course_code for c in courses]); c=next(c for c in courses if c.course_code==code)
with st.form('edit_'+code):
    name=st.text_input('Name',c.name)
    hours=st.number_input('Credits',1,30,c.credit_hours,step=1)
    grade=st.selectbox('Grade',GRADES,index=GRADES.index(c.grade))
    if st.form_submit_button('Save changes'):
        try: edit_course(store,wid,code,name,int(hours),grade); st.success(f'Saved. GPA: {store.gpa(wid):.2f}')
        except ValueError as e: st.error(str(e))

