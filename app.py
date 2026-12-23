import random

import streamlit as st

from game4 import colours


    
COLOUR_HEX = {
    "green":  "#2E7D32",
    "yellow": "#D99A00",
    "red":    "#C62828",
}

st.markdown(
    """<style>.stApp {background-color: #E5EEE4;}
    header {visibility: hidden;}
    [data-testid="stToolbar"] {display: none;}
    </style>""",
    unsafe_allow_html=True)

st.title('Wordigo')
# Wertigo
# stopping the white board from erasing

if "player_guess_word_list" not in st.session_state :
    st.session_state ['player_guess_word_list']= []
    
if "secret_word" not in st.session_state :
    st.session_state ['secret_word']=   "APPLE"
    #st.session_state ['secret_word']=   random.choice(words).upper()

  
with st.form("guess_form",  clear_on_submit=True):
    player_guess = st.text_input("Enter a 5-letter word", max_chars=5)
    submitted = st.form_submit_button("Submit your guess")

player_guess_word_list = st.session_state["player_guess_word_list"]


if submitted:
    
    if st.session_state["secret_word"] in player_guess_word_list or len(player_guess_word_list) >= 5:
        st.warning("No attempts left") # secure no extra attempt if the word has been guessed. 
        
    elif len(player_guess) == 5 and player_guess.isalpha():
        st.session_state ['player_guess_word_list'].append(player_guess.upper())
        if player_guess.upper() ==  st.session_state ['secret_word'] :
            st.balloons()
        
    else:
        st.error("Enter a 5 letter word")

# ---- Board: 5 rows, 5 slots each ----

# Look of one slot: size, black line underneath, big bold centred letter.
# The letter colour is added later, one slot at a time.
SLOT_STYLE = (
    "width:48px; height:52px; border-bottom:3px solid black; "
    "text-align:center; font-size:38px; font-weight:700; line-height:52px"
)
# Draw exactly 5 rows, whatever number of guesses exist
for row_number in range(5):
    
    # Does the player have a saved guess for this row?
    if row_number < len(player_guess_word_list):
        letters = player_guess_word_list[row_number]   # the guessed word, e.g. "PEELE"
        
        # Ask the backend how each letter did: ["yellow", "red", ...]
        results = colours(letters, st.session_state["secret_word"])
        
    else:
         # No guess yet: five blank characters give five empty slots
        letters = "     "                              # five blanks
        results = ["red"] * 5      # unused, the slots are blank
        
     # Start the row: a container that puts the slots side by side
    row_html = "<div style='display:flex; justify-content:center; gap:16px; margin-bottom:14px'>"
    
        # Build one slot per character, pairing each letter with its colour label
    for letter, colour_name in zip(letters, results):
        hex_code = COLOUR_HEX[colour_name]
        row_html += f"<div style='{SLOT_STYLE}; color:{hex_code}'>{letter}</div>"
        
    # Show the finished row on the page (HTML must be allowed)
    st.markdown(row_html, unsafe_allow_html=True)




secret_word = st.session_state["secret_word"]
game_won = secret_word in player_guess_word_list
game_over = game_won or len(player_guess_word_list)>=5



#if game_won:
#    st.write("You guessed the word.")
#    st.write(f"The word is {secret_word}.")
    
#elif game_over:
#    st.write("You could not the word.")
#    st.write(f"The word is {secret_word}.")

def new_game():
    st.session_state["player_guess_word_list"] = []
    st.session_state ['secret_word']=   "APPLE"
    #st.session_state["secret_word"] = random.choice(words).upper()

    st.session_state["game_over"] = False
    st.session_state["game_won"] = False
# ... at the end of the file ...

# Define the dialog using the @st.dialog decorator
@st.dialog("Game Over")

def show_result():
    
    if game_won:
        st.write(f"Hurray!! Yes, the correct word was {secret_word}.")
        
    elif game_over:
        st.write(f"Sadly, you could not guess the word. The correct word is {secret_word}")

    #st.button("New game", on_click=new_game)
    # Use an if-statement instead of on_click so st.rerun() closes the dialog cleanly
    if st.button("New game"):
        new_game()
        st.rerun()




if game_over:
    show_result()
    












