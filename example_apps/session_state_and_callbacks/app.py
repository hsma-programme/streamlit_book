import streamlit as st

if "the_final_answer" not in st.session_state:
    st.session_state.the_final_answer = None

pg = st.navigation(
    [
        st.Page("page_1.py", title="Start here!"),
        st.Page("page_2.py", title="Now go here"),
    ]
)

pg.run()
