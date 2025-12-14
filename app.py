import streamlit as st
from backend.retriever import retrieve_answers

st.title("Dynamic Chatbot knowledge base")

q = st.text_input("Ask question")

if st.button("Ask"):
    answers = retrieve_answers(q)
    for a in answers:
        st.write("👉", a)
