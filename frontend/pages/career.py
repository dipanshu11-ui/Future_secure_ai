import streamlit as st
from models import get_career_roadmap
def show():
    st.header("💼 Career Guidance")
    i = st.selectbox("Interest", ["Web Dev","Data Science","AI/ML","Cyber Security","App Dev"])
    if st.button("Roadmap Dekho"):
        for line in get_career_roadmap(i): st.success(line)