import streamlit as st
def show():
    st.header("⏱️ Focus Timer - Pomodoro")
    st.write("25 min padho, 5 min break. Phone side me rakh de.")
    mins = st.slider("Kitne minute padhna hai?", 10, 60, 25)
    if st.button("Focus Start Karo"):
        st.success(f"{mins} minute ka timer shuru! Ab bas padhai, no phone.")
        st.balloons()
    focus = st.slider("Aaj kitna focus tha? 1-10", 1, 10, 7)
    if focus >= 7: st.success("Ekdam top focus!")
    else: st.warning("Kal aur better karenge.")