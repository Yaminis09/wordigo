import streamlit as st

st.markdown(
    "<style>.stApp {background-color: #DCEBFA;}</style>",
    unsafe_allow_html=True)

st.title('Wordigo')
# Wertigo
# stopping the white board from erasing

if "player_guess_word_list" not in st.session_state :
    st.session_state ['player_guess_word_list']= []
    
if "secret_word" not in st.session_state :
    st.session_state ['secret_word']=   "APPLE"

  
with st.form("guess_form"):
    player_guess = st.text_input("Enter a 5-letter word", max_chars=5)
    submitted = st.form_submit_button("Submit your guess")

player_guess_word_list = st.session_state["player_guess_word_list"]


if submitted:
    if len(player_guess_word_list) >= 5:
        st.warning("No attempts left")
    elif len(player_guess) == 5 and player_guess.isalpha():
        st.session_state ['player_guess_word_list'].append(player_guess.upper())
    else:
        st.error("Enter a 5 letter word")


for guess_word in player_guess_word_list:
   
    st.write(guess_word)

slot = "<div style='width:48px; border-bottom:3px solid black; text-align:center; font-size:38px; font-weight:700'>A</div>"
