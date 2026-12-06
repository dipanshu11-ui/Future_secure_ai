import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

import streamlit as st
import datetime
import pandas as pd
import plotly.express as px
from database import save_study, get_study

def show(user):
    st.header("📚 Study Journal - Mera Daily Record")
    st.write(f"Hi {user['name']} 👋, aaj kya padha? Yaha likh de, taaki tera progress dikhe.")

    # --- 1. NAYA ENTRY ADD KARO ---
    st.subheader("➕ Aaj Ki Padhai Add Karo")
    c1, c2 = st.columns(2)
    with c1:
        subject = st.selectbox("Subject", ["Maths","Science","Physics","Chemistry","English","Hindi","SST","Computer","DSA","DBMS","OS","CN","Accounts","Other"])
        topic = st.text_input("Topic kya padha? - jaise Real Numbers, DBMS Joins")
    with c2:
        hours = st.number_input("Kitne Ghante Padha?", 0.5, 12.0, 1.0, step=0.5)
        mood = st.selectbox("Aaj padh ke kaisa laga?", ["🔥 Ekdum Badhiya","🙂 Thik Tha","😴 Neend Aa Rahi Thi","😩 Samajh Nahi Aaya"])

    if st.button("✅ Journal Me Save Karo"):
        if topic == "":
            st.warning("Topic toh likh de bhai, warna yaad kaise rahega?")
        else:
            # database.py wale function me save kar rahe hai
            save_study(user["email"], f"{subject} - {topic} ({mood})", hours, str(datetime.date.today()))
            st.success(f"Ho gaya! {subject} - {topic} - {hours} ghante save ho gaya.")
            st.balloons()
            st.rerun()

    st.markdown("---")

    # --- 2. MERA DATA DIKHAO ---
    data = get_study(user["email"])

    if not data:
        st.info("Abhi koi entry nahi hai. Upar se pehli entry add kar, fir yaha graph dikhega.")
        st.image("https://cdn-icons-png.flaticon.com/512/3208/3208723.png", width=150)
        return

    df = pd.DataFrame(data)
    # database me columns hai: id, email, subject, hours, date

    # Total Stats - Green Cards
    total_hours = df["hours"].sum()
    total_days = df["date"].nunique()
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("📚 Total Ghante Padhe", f"{total_hours} hrs")
    with c2: st.metric("📅 Total Din Padhe", f"{total_days} din")
    with c3: st.metric("📝 Total Entries", f"{len(df)}")

    st.markdown("---")

    # --- 3. GRAPH ---
    st.subheader("📊 Mera Progress Graph")
    # Date ke hisaab se group karke total hours
    chart_df = df.groupby("date")["hours"].sum().reset_index()
    fig = px.bar(chart_df, x="date", y="hours", color="hours", color_continuous_scale="Greens", title="Roz Kitne Ghante Padha?")
    st.plotly_chart(fig, use_container_width=True)

    # --- 4. SUBJECT WISE ---
    st.subheader("📖 Subject Wise Kitna Padha?")
    # Subject nikalne ke liye - pehle wala part
    df["Subject_Only"] = df["subject"].apply(lambda x: x.split(" - ")[0])
    subj_df = df.groupby("Subject_Only")["hours"].sum().reset_index()
    fig2 = px.pie(subj_df, values="hours", names="Subject_Only", color_discrete_sequence=px.colors.sequential.Greens_r)
    st.plotly_chart(fig2, use_container_width=True)

    # --- 5. POORI LIST ---
    st.subheader("📋 Meri Poori History")
    # Nayi entry sabse upar dikhe
    st.dataframe(df[["date","subject","hours"]].sort_values("date", ascending=False), use_container_width=True)

    # Streak
    st.markdown("---")
    if total_days >= 7:
        st.success(f"🔥 {total_days} din ka streak! Tu toh topper banega!")
    elif total_days >= 3:
        st.success(f"🔥 {total_days} din ho gaye, bas aise hi continue rakh!")
    else:
        st.info("Roz entry daal, 7 din ka streak bana ke dikha!")