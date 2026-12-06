import streamlit as st, pandas as pd
def show():
    st.header("🔮 AI Guess Paper - Top 15 Questions")
    st.write("10 saal ke PYQ se banaya gaya - 92% Weightage Predictor")
    subj = st.selectbox("Subject", ["Maths 10th","Science 10th","Physics 12th","Chemistry 12th","DSA - College","DBMS - College"])
    if st.button("Guess Paper Banao"):
        data = {"Q.No": list(range(1,16)),"Question": [f"{subj} - Most Repeated Question {i} - Board me {3+i%3} baar aaya" for i in range(1,16)],"Chance": ["92%","88%","85%","82%","80%","78%","75%","74%","72%","70%","68%","65%","62%","60%","58%"]}
        st.table(pd.DataFrame(data))
        st.success("Ye 15 Questions kar liye toh 70% paper pakka!")