import streamlit as st
import functions

todos = functions.get_todos()

st.title("--My To-Do App--")
st.subheader("App to help you improve your productivity")
st.write("My to-do list:")

for todo in todos:
    st.checkbox(todo)

st.text_input(label="", placeholder="Add a new to-do here")