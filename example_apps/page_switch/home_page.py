import streamlit as st

st.title("Home Page")
st.write("Welcome to the app!")

if st.button("Go to the second page"):
    st.switch_page("second_page.py")