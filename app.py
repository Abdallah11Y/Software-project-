import streamlit as st
from ui_common import workspace, demo_notice, course_rows
from webcore import GRADES

st.set_page_config(page_title='EduTrack', page_icon='📚', layout='wide')
st.title('EduTrack — Academic Resource Planner')
demo_notice()
store, wid = workspace()
with st.form('add_course', clear_on_submit=True):
    st.subheader('Add a course')
    code = st.text_input('Course code')
    name = st.text_input('Course name')
    hours = st.number_input('Credit hours', min_value=1, max_value=30, value=3, step=1)
    grade = st.selectbox('Grade', GRADES)
    if st.form_submit_button('Add course'):
        try:
            store.add(wid, code, name, int(hours), grade)
            st.success('Course added.')
        except ValueError as exc:
            st.error(str(exc))
courses = store.courses(wid)
a,b,c = st.columns(3)
a.metric('Cumulative GPA', f'{store.gpa(wid):.2f}')
b.metric('Courses', len(courses))
c.metric('Credit hours', sum(x.credit_hours for x in courses))
query = st.text_input('Search by code or name')
rows = course_rows(store.courses(wid, query))
if rows:
    st.dataframe(rows, hide_index=True, use_container_width=True)
else:
    st.info('No matching courses.')
