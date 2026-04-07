import streamlit as st

st.title("Qasim ChatBot")


if "message" not in st.session_state:
    st.session_state.message = []

text = st.text_input("You:", key="prompt_input")

if text:
    st.session_state.message.append(text)
    # clear the input box
    st.session_state.prompt_input = ""



for message in st.session_state.message:
    st.write(message)

