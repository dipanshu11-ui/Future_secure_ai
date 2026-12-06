import streamlit as st
from models import predict_placement
def show():
    st.header("🎯 Placement Prediction")
    cgpa = st.slider("CGPA", 5.0, 10.0, 8.0)
    skills = st.slider("Skills 0-5", 0, 5, 3)
    intern = st.slider("Internships", 0, 3, 1)
    back = st.slider("Backlogs", 0, 5, 0)
    if st.button("Predict Karo"):
        p = predict_placement(cgpa, skills, intern, back)
        st.metric("Placement Chance", f"{p}%")
        if p > 70: st.success("Tu on-track hai!")
        else: st.warning("DSA + 1 Project aur kar le.")