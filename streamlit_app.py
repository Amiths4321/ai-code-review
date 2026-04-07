import streamlit as st
import requests

API_URL = "http://localhost:8000/review"

st.title("💻 AI Code Review Agent")

code = st.text_area("Paste your code here", height=200)

if st.button("Review Code"):
    res = requests.post(API_URL, json={"code": code})
    st.write(res.json()["response"])