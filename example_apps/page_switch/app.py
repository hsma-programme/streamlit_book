import streamlit as st

pg = st.navigation([
    st.Page("home_page.py", title="Welcome!", icon=":material/home:"),
    st.Page("second_page.py", title="Second Page", icon=":material/arrow_forward:"),
])

pg.run()