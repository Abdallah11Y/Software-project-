import streamlit as st
from ui_common import workspace, demo_notice
from features.prerequisites import add_rule,check_eligibility
st.title('Course Prerequisites'); demo_notice(); store,wid=workspace()
with st.form('rule'):
    target=st.text_input('Advanced course code'); required=st.text_input('Required course code')
    if st.form_submit_button('Add rule'):
        try: add_rule(store,wid,target,required); st.success('Rule added.')
        except ValueError as e: st.error(str(e))
check=st.text_input('Course to check')
if check.strip():
    result=check_eligibility(store,wid,check)
    st.write(result or 'No prerequisites defined.')
    if all(v=='passed' for v in result.values()): st.success('Eligible under configured rules.')
    else: st.warning('Prerequisites not satisfied.')
st.caption('Demonstration policy: D or higher passes. Confirm the actual university policy separately.')
