import streamlit as st

st.title("student Registration form ")
st.text_input("Enter student name")
st.text_input("Enter Father name")
st.text_input("Enter Mother name")
st.text_input("Enter Mobile Number")
st.text_input("Enter Email ID")
st.text_input("Enter Address")
st.text_input("Enter Date of Birth")
st.text_input("Enter Aadhar Number")
st.text_input("Enter Student ID")
st.text_input("Enter Course")
st.text_input("Enter Branch")
st.selectbox("Gender",["Male","Female","Other"])
st.multiselect("Select Subjects",["Maths","Physics","Chemistry","Biology","Computer Science","English"])
st.slider("year of study",1,5)
if st.button("Submit"):
    st.success("Form Submitted Successfully")
    st.balloons()
    st.write("Thank you for registering!")

