import streamlit as st
from ui_common import workspace, demo_notice
from features.delete_course import delete_course
st.title('Delete Course'); demo_notice()
store,wid=workspace(); courses=store.courses(wid)
if not courses: st.info('No courses to delete.'); st.stop()
code=st.selectbox('Course to remove',[c.course_code for c in courses])
confirm=st.checkbox('I confirm permanent removal', key='confirm_'+code)
if st.button('Delete course',disabled=not confirm):
    try: delete_course(store,wid,code); st.success(f'Deleted. GPA: {store.gpa(wid):.2f}')
    except ValueError as e: st.error(str(e))
