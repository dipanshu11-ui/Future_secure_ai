import streamlit as st
def show():
    st.header("🎤 Interview Prep")
    st.write("**Q1. OOP kya hai?**")
    ans = st.text_area("Tera Answer Likh")
    if st.button("Check Karo"):
        if len(ans) > 20: st.success("Badhiya! Ab bol ke practice kar.")
        else: st.warning("Thoda lamba answer likh, example ke saath.")