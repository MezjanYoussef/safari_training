import streamlit as st
import string
import random 

st.title("🔒Password Strength Checker")
p=st.text_input("Enter a Password",type="password")
if p:
    st.header("✅Condition Checks")

    has_length = False
    has_lowers = False 
    has_uppers = False
    has_digit = False
    has_string = False



    
    for i in p : 

        if len(p)>=8:
            has_length = True

        if i.islower() : 
            has_lowers = True 

        if i.isupper():
            has_uppers = True

        if i.isdigit():
            has_digit = True

        if i in string.punctuation:
            has_string = True

    if has_length:
        st.write("✅ Length>=8")
    else:
        st.write("❌ Length>=8")

    if has_lowers : 
        st.write("✅ Lowercase") 
    else:
        st.write("❌ Lowercase") 

    if has_uppers:
        st.write("✅ Uppercase") 
    else:
        st.write("❌ Upperercase")

    if has_digit:
        st.write("✅ Digit")
    else:
        st.write("❌ Digit")

    if has_string:
        st.write("✅ Special Chart")
    else:
        st.write("❌ Special Chart")
    
    if has_lowers and has_digit and has_string and has_uppers and has_length:
        st.badge("Your Password is Strong",color="red")
    else:
        st.badge("Your password is Faible",color="red")
        st.header("Generate Password")
        num_letters = st.number_input("How many letters you want?" ,max_value=10 , min_value=4)
        num_numbers = st.number_input("How many numbers you want? ",max_value=10 , min_value=2 )
        num_special = st.number_input("How many special charts you want?",max_value=10,min_value=2)


        letters = ""

        for i in range(num_letters):
            letters += string.ascii_letters[random.randint(0 , len(string.ascii_letters)  - 1 )] 
        
        
        for i in range(num_numbers):
            letters += string.digits[random.randint(0,len(string.digits)-1)]

        for i in range(num_special):
            letters+=string.punctuation[random.randint(0,len(string.punctuation)-1)]
       
        st.badge(letters  , color="red")

        
        #random.choice