import streamlit as st

st.title("Second Page")
st.write("You've arrived at the second page.")

if st.button("Return to the homepage"):
    st.switch_page("home_page.py")