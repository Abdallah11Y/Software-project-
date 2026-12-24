import streamlit as st
from ui_common import workspace,demo_notice,course_rows
from features.semesters import create_semester,list_semesters,assign_course,semester_summary
st.title('Semester Planning'); demo_notice(); store,wid=workspace()
with st.form('semester'):
    name=st.text_input('Semester name')
    if st.form_submit_button('Create semester'):
        try: create_semester(store,wid,name); st.success('Semester created.')
        except ValueError as e: st.error(str(e))
semesters=list_semesters(store,wid)
if not semesters: st.stop()
semester=st.selectbox('Semester',semesters); courses=store.courses(wid)
if courses:
    code=st.selectbox('Course to assign or move',[c.course_code for c in courses])
    if st.button('Assign course'):
        try: assign_course(store,wid,code,semester); st.success('Assigned.')
        except ValueError as e: st.error(str(e))
summary=semester_summary(store,wid,semester)
st.metric('Semester GPA',f"{summary['gpa']:.2f}"); st.metric('Credits',summary['credits'])
st.dataframe(course_rows(summary['courses']),hide_index=True)
