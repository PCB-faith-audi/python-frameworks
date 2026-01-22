import streamlit as st
import pandas as pd

st.write("# Hello, Streamlit World!")
df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
st.line_chart(df)