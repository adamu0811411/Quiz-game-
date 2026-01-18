# A small quiz about my name
st.title("welcome to the Name Quiz!")

#Ask the player their name
player_name = st.text_input("what is your name?")

#Ask a simple question about your name
answer = st.text_input(f"Is your name really '{player_name}'? (yes/no) ")

# check the answer and give feedback
if answer.lower() == "yes" :
    st.success("okay!")(f"great! Nice to meet you,{player_name}!")
else :
    st.error("sorry!")("maybe you mistyped it!" ) # shows a red error message

    # End of the quiz
st.title("Thanks for playing!")
