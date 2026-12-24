import os
import secrets
import streamlit as st
from webcore import Store

def workspace():
    if 'workspace_id' not in st.session_state:
        st.session_state.workspace_id = secrets.token_hex(24)
    return Store(os.environ.get('EDUTRACK_DB', 'data/edutrack.sqlite3')), st.session_state.workspace_id

def demo_notice():
    st.caption('Demonstration only. Use fictional data. Records are isolated by browser session; a new session starts a new workspace.')

def course_rows(courses):
    return [dict(Code=c.course_code, Course=c.name, Credits=c.credit_hours, Grade=c.grade) for c in courses]
