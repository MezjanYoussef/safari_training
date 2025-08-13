import streamlit as st
import string
import random

if 'students' not in st.session_state:
    st.session_state.students = []


st.title("Student Regestriation App ")
b=st.text_input("Full Name")
c=st.number_input("Age",max_value=100,min_value=1,value=None)

Gender=[["Male","Female"]]
Select=("Art","Geography","Math","French","English")

for i in range(len(Gender)):
    d=st.radio("Gender",Gender[i],index=None)

e=st.multiselect("Select Courses",Select)

a=st.button("Register")



if a:
    if  b and c and d and e:
        st.success(f"{b} Has been regestired")
        st.header("Registered Students")
        st.session_state.students.append((b,c,d,e))
        i = 0 
        for student in st.session_state.students :
            st.write(f"{i+1} - " ,student[0],"|",student[1],"|",student[2],"|"," & ".join(student[3]))
            i +=1
    if not b:
        st.warning("Enter Your Name")
    if not c:
        st.warning("Enter Your Age")
    if not d:
        st.warning("Enter Your Gender ")
    if not e:
        st.warning("Select Your Course")



    

