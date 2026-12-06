import streamlit as st
def show():
    st.header("📝 My Notes + To-Do")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Notes Likho")
        note = st.text_area("Yaha apna note likh")
        if st.button("Note Save"):
            st.success("Note save ho gaya!"); st.write(note)
    with c2:
        st.subheader("Aaj ka To-Do")
        t1 = st.checkbox("1. Maths ke 20 Questions")
        t2 = st.checkbox("2. Science Notes Revision")
        t3 = st.checkbox("3. 1 PYQ Paper")
        t4 = st.checkbox("4. 30 min English Reading")
        done = sum([t1,t2,t3,t4])
        st.progress(done/4); st.write(f"{done}/4 kaam ho gaya! 🔥")