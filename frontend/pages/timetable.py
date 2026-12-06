import streamlit as st, pandas as pd
def show():
    st.header("🗓️ Mera Timetable")
    day = st.selectbox("Din", ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
    df = pd.DataFrame({"Time": ["6-7 AM","7-9 AM","4-6 PM","7-9 PM","9-10 PM"],"Kaam": ["Revision","School/College","Self Study - Maths","Self Study - Science","PYQ Practice"]})
    st.table(df)
    t1 = st.text_input("Subah kya padhega?")
    t2 = st.text_input("Shaam ko kya padhega?")
    if st.button("Timetable Save Karo"):
        st.success(f"Save ho gaya! Subah: {t1} | Shaam: {t2}")