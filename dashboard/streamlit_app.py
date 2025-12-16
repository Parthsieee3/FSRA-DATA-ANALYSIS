import streamlit as st
import sys
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)


st.set_page_config(page_title='FSRA Analytics (Enhanced)', layout='wide')
st.title('FSRA Analytics — Enhanced Multi-Page Dashboard')
st.markdown('Use the left sidebar (Streamlit pages) to switch between pages. This app includes Overview, Claims Analysis, Modeling, Fraud Detection, and Data Export pages.')
