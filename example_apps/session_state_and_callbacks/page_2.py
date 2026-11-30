import streamlit as st

your_number = st.session_state.get("your_number")

if your_number is None:
    st.write("Go back to the previous page and enter a number!")
else:
    st.write(f"I remember your number! It's {your_number}")

    st.session_state.the_final_answer = your_number * 42
    st.write("I've calculated the final answer and put it back on the first page...")

st.divider()

st.write("Your name? Let me look up what your name is.")

try:
    st.write(name_input)
except:
    st.write("I don't seem to remember your name...")
