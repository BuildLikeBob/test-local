import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Streamlit App")

st.write("Welcome! This is a simple app to show how Streamlit works.")

name = st.text_input("Enter your name", "Guest")
st.write(f"Hello, {name}!")

data = pd.DataFrame(
    np.random.randn(20,3),
    columns=['a','b','c']
)

st.line_chart(data)