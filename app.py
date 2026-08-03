import streamlit as st
import pandas as pd

st.title("Studens Marks Dashboard")

df = pd.read_csv("marks.csv")
st.subheader("Students Marks")
st.dataframe(df)

st.subheader("Marks Comparison")
st.bar_chart(df.set_index("Name"))