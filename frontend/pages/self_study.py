import streamlit as st
def show():
    st.header("📚 Self Study Hub - Sabke Liye")
    cls = st.selectbox("Tu kis class me hai?", ["Class 10","Class 12","B.Tech / BCA","B.Com / BA","Govt Exam - SSC/UPSC","Other"])
    subj = st.selectbox("Subject Chun", ["Maths","Science","English","Hindi","SST","Computer","Physics","Chemistry","DSA","Accounts"])
    st.info(f"Tu {cls} - {subj} padh raha hai. Chal shuru karte hai!")
    topic = st.text_input("Aaj kya padhna hai? Topic likh")
    if st.button("Study Plan Banao"):
        st.success(f"Plan: 1. {topic} ke Notes padho (30 min)")
        st.success(f"2. {topic} ke 10 Questions karo (30 min)")
        st.success(f"3. Revision + Test (15 min)")
    st.write("🔥 Roz 1 ghanta bhi consistent padh liya toh top 10% me aa jayega.")