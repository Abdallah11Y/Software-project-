import streamlit as st
from ui_common import workspace,demo_notice
from features.reports import report_for_workspace
st.title('PDF Academic Report'); demo_notice(); store,wid=workspace()
st.download_button('Download academic report',report_for_workspace(store,wid),file_name='edutrack-report.pdf',mime='application/pdf')
