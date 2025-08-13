import streamlit as st
from random import randint 
import string 

st.title("📝 Quiz App")

s=0
for j in range(10):
    s+=1
    break


quetions=["Quelle est le capital de Spain?" , "Quelle est le capital de Morocco?","Quelle est le capital de France?"]
choices=[["Madrid","Paris","Rabat"] ,["Tindouf","Rabat","Lisbon"] , ["Paris","Martil","Barcelona"]  ]
ansewrs=["Madrid" , "Rabat","Paris"]
user=[]


for i in range(len(quetions)):
    st.header(f"Q{i+1}:{quetions[i]}")
    p=st.radio("Choose your answer:", choices[i] , key=str(i) +quetions[i] , index=None )
    user.insert( i , p )
    

if st.button("See The result"):
    score=0

    for i in range(len(quetions)):
        if user[i] is None:
            st.warning(f"vous n'avez pas repondu à la question {i+1}")
        else:
            if user[i]==ansewrs[i]:
                score+=1
                st.success(f" Q{i+1} ✅Correct  ")
            else:
                st.error(f" Q{i+1} ❌Incorrect , (Bonne Reponse : {ansewrs[i]})")

    st.subheader(f"📝Votre Resultat final est : {score}/{len(quetions)}")
    
    if score==len(quetions):
        st.success("Excellent 🎉")
    elif score>=len(quetions)//2:
        st.info("Bien Joué 👍")
    else:
        st.warning("Il faut pratiquer plus 👍")

