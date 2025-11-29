import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.title("streamlit app")
st.text("welcome to our dashboard")
st.header("i am a header")
st.write("you can write",10+5)

name = st.text_input("enter your name:  ")
age =st.number_input("enter your  age: ")
st.write("your name is:",name,"your age is: ",age)
st.selectbox("enter your course :",["BCA","BTECH","BBA"])
if st.button("Click Me"):
    st.success("clicked button")
file = st.file_uploader("upload your file")
if file:
    content = file.read()
    st.write("file uploaded successfully!!!")

data ={"Name":["tom","jack","pop","harry"],"Marks":[10,20,22,13]}
df =pd.DataFrame(data)

st.dataframe(df)

data = pd.DataFrame({
    "marks":[10,20,10,12]
})

st.line_chart(data)
st.bar_chart(data)

subject = ["python","java","oops"]
marks = [20,10,5]

fix,ax = plt.subplots()
ax.pie(marks,labels=subject,autopct='%1.1f%%')
st.pyplot(fix)





