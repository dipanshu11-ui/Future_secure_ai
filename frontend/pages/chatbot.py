import streamlit as st
def show():
    st.header("🤖 AI Chatbot")
    q = st.text_input("Kuch pucho...")
    if q:
        q = q.lower()
        if "placement" in q: st.write("Bot: Roz 2 ghante DSA + 1 Project. 3 mahine me placement pakki.")
        elif "cgpa" in q: st.write("Bot: PYQ + Notes revision kar.")
        else: st.write("Bot: Roz thoda-thoda consistent padh, bada result aayega.")