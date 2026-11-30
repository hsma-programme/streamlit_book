import streamlit as st

st.title("Session State Example")

st.number_input(
    "Pick a number between 1 and 100",
    min_value=1,
    max_value=100,
    value=None,
    key="your_number",
    persist_state="session",
)

if st.session_state.the_final_answer is None:
    "Enter a number and then go to the next page to calculate the final answer"
else:
    f"Your answer is {st.session_state.the_final_answer} - but what was the question?"

st.divider()

name_input = st.text_input("Enter Your Name")
