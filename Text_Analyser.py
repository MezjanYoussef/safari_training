import streamlit as st


st.title("Welcome into :red[text analyser] web app")
r=st.text_area("Enter the text to analyse")
a=st.checkbox("Do you want to convert string to uppercase?")
b=st.checkbox("Do you want to convert string to lowercase?")
c=st.checkbox("Do you want to search for index?")
d=st.checkbox("Do you want to slice the string?")
e=st.checkbox("Do you want to calculate the len?")
f=st.checkbox("Do you want to replace a characters?")
g=st.checkbox("Do you Want to Count characters?")

########

if r:
    if a:
        st.header("String to uppercase converter")
        st.write("converting the string to uppercase",r.upper())
        st.divider()

    #######


    if b:
        st.header("String to lowercase converter")
        st.write("converting the string to lowercase",r.lower())
        st.divider()

    #######


    if c:
        st.header("String search")
        t=st.text_input("Enter the key do you want to find")
        if t:
            st.write("the index of ",r,"is",r.find(t))
            st.divider()

    #######

    if d:
        st.header("String slicer")
        x=st.slider("x",0,len(r),(0,len(r)))
        st.write(x[0] , x[1])
        st.write(r[x[0]:x[1]])
        st.divider()

    #######

    if e:
        st.header("String length identifier")
        st.write("The length of the sentence is:",len(r))
        st.divider()

    ######

    if f:
        st.header("String replace")
        w=st.text_input("Enter the caracter do you want to replace")
        v=st.text_input("Enter the new caracter do you want to replace with")
        st.write(r.replace(w,v))
        st.divider()
        
    ########

    if g:
        st.header("String Count")
        A=st.text_input("Enter the caracter you want to count")
        st.write("The number of the caracter is:",r.count(A))
        st.divider()
