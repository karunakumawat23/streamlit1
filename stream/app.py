import streamlit as st


name = st.text_input("Enter your name")
age = st.number_input("Enter your age")

st.title("Welcome to Streamlit Application")
st.write("This is our first Application")


st.write("hello!" ,name)
st.write("your age is",age)

