import streamlit as st
import pandas as pd
import matplotlib as plt
st.title("Student Performance visualization")
st.write("upload a CSV")
uploaded_file = st.file_uploader("Choose a file", type="csv")
#uploaded_file = "data/Data_visulization.csv"
if uploaded_file is not None:
    df= pd.read_csv(uploaded_file)
    st.dataframe(df)
    st.subheader("tail of the dataset")
    st.dataframe(df.tail(10))
    st.subheader("head of the dataset")
    st.dataframe(df.head(10))
    st.subheader("description of the dataset")
    st.snow()
