import streamlit as st
from test import analyze

st.title("Response of entered query")

user_input = st.text_area("Enter input query")

if st.button("Analyze"):
    result = analyze(user_input)
    st.success(result)
