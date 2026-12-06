import streamlit as st
def show():
    st.header("📊 Exam Readiness Score")
    lec = st.slider("Kitne % Lectures complete hai?", 0, 100, 60)
    pyq = st.slider("Kitne % PYQ kiye hai?", 0, 100, 40)
    test = st.slider("Mock Test me kitne marks aate hai? %", 0, 100, 55)
    score = int((lec*0.3 + pyq*0.4 + test*0.3))
    st.metric("Tera Readiness Score", f"{score}/100")
    st.progress(score/100)
    if score >= 80: st.success("Tu Exam ke liye READY hai! Bas revision kar.")
    elif score >= 50: st.warning("Thoda aur PYQ kar, 80 tak pahuch jayega.")
    else: st.error("Abhi Lectures + PYQ pe focus kar.")