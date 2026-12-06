import streamlit as st, pandas as pd, plotly.express as px
def show():
    st.header("📊 PYQ Analytics")
    df = pd.DataFrame({"Topic":["Normalization","Deadlock","Trees","OSI Model","SQL Joins"], "Baar Aaya":[18,15,22,10,20]})
    st.plotly_chart(px.bar(df, x="Topic", y="Baar Aaya"))
    st.write("Sabse zyada: **Trees aur SQL Joins**")