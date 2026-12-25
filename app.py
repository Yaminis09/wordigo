
import random
import streamlit as st
from game4 import colours, words
import base64
from pathlib import Path
import time


    
COLOUR_HEX = {
    "green":  "#2E7D32",
    "yellow": "#D99A00",
    "red":    "#C62828",
}

#--------------------------------------------------------------------------------------------------------


# ---- Named background colours (all light) ----
SAGE       = "#E5EEE4"   # soft grey-green
OAT        = "#F6F4E8"   # warm off-white
BLUSH      = "#FFDDDD"   # pale pink
SAND       = "#F9F0E0"   # light beige
SKY        = "#CFEBFF"   # pale blue
PEARL      = "#FFFAF3"   # creamy white
MINT       = "#DAF9DE"   # fresh light green
PETAL      = "#FFD8DF"   # rose pink
DUSTY_ROSE = "#E7D3D3"   # muted pink-grey
VANILLA    = "#FCF9EC"   # pale cream
BUTTER     = "#FFF9D2"   # pale yellow

# ---- Pairs for the gradient: (start colour, end colour) ----
BG_PAIRS = [
    (SKY, MINT),            # fresh morning
    (SKY, PEARL),           # airy
    (PETAL, SKY),           # candy
    (BLUSH, SAND),          # peachy
    (SAGE, VANILLA),        # calm garden
    (MINT, BUTTER),         # spring
    (OAT, SKY),             # soft day
    (DUSTY_ROSE, PEARL),    # vintage rose
]

DURATION = 420  # 3 minutes in seconds

#--------------------------------------------------------------------------------------------------------

@st.cache_data
def image_to_base64(file_name):
    path = Path(__file__).parent / "image" / file_name
    return base64.b64encode(path.read_bytes()).decode()

img = image_to_base64("ornaments_small.png")

#--------------------------------------------------------------------------------------------------------

if "bg_pairs" not in st.session_state:
    st.session_state["bg_pairs"] = random.choice(BG_PAIRS)
bg_colour1, bg_colour2 = st.session_state["bg_pairs"]

#--------------------------------------------------------------------------------------------------------

st.markdown(
    f"""<style>
    @import url('https://fonts.googleapis.com/css2?family=Mountains+of+Christmas:wght@700&display=swap');

    .stApp {{
        --orn: url("data:image/png;base64,{img}");
        background-image:
            var(--orn), var(--orn), var(--orn), var(--orn),
            var(--orn), var(--orn), var(--orn), var(--orn),
            linear-gradient(135deg, {bg_colour1}, {bg_colour2});
        background-position:
            left 3% top 6%, left 6% top 42%, left 2% top 76%,
            right 3% top 14%, right 6% top 52%, right 2% top 84%,
            left 36% top 1%, right 34% top 2%,
            center;
        background-size: 130px, 130px, 130px, 130px, 130px, 130px, 130px, 130px, cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    @media (max-width: 800px) {{
        .stApp {{
            background-image: var(--orn), linear-gradient(135deg, {bg_colour1}, {bg_colour2});
            background-position: right 4% top 1%, center;
            background-size: 70px, cover;
        }}
    }}

    [data-testid="stHeadingWithActionElements"],
    div:has(> h1) {{
        display: flex;
        justify-content: center;
    }}

    .stApp h1 {{
        font-family: 'Mountains of Christmas', cursive !important;
        font-weight: 700 !important;
        font-size: 4rem !important;
        padding: 0.2em 0;
        background: linear-gradient(90deg, #000000, #4A4A4A);
        -webkit-background-clip: text;
        background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    [data-testid="stHeaderActionElements"] {{display: none;}}

    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p {{
        text-align: center;
        font-size: 0.95rem;
        letter-spacing: 3px;
        text-transform: uppercase;
        color: #2E7D32;
    }}

    header {{visibility: hidden;}}
    [data-testid="stToolbar"] {{display: none;}}

    [data-testid="stMainBlockContainer"],
    .block-container {{
        padding-top: 1.5rem !important;
    }}

    .st-key-timer_box {{
        position: fixed;
        top: 35px;
        right: 14px;
        width: 110px;
        z-index: 1000;
    }}
    .timer-label {{font-size: 0.85rem; font-weight: 700; text-align: right; color: #333;}}
    .timer-track {{height: 5px; background: rgba(0,0,0,0.15); border-radius: 3px; margin-top: 3px;}}
    .timer-fill {{height: 100%; background: #2E7D32; border-radius: 3px;}}

    @media (max-width: 1000px) {{
        .st-key-timer_box {{
            position: static;
            width: 140px;
            margin: 0 auto;
        }}
        .timer-label {{text-align: center;}}
        .stApp h1 {{font-size: 3rem !important;}}
    }}
    </style>""",
    unsafe_allow_html=True)

#--------------------------------------------------------------------------------------------------------

st.title('Wordigo')
st.caption("Christmas and New Year edition")

#--------------------------------------------------------------------------------------------------------

if "rule_seen" not in st.session_state:
    st.session_state["rule_seen"] = False
    
if "player_guess_word_list" not in st.session_state :
    st.session_state ['player_guess_word_list']= []
    
if "secret_word" not in st.session_state :
    #st.session_state ['secret_word']=   "APPLE"
    st.session_state ['secret_word']=   random.choice(words).upper()
    
if "end_time" not in st.session_state:
    st.session_state.end_time = None
    
if "running" not in st.session_state:
    st.session_state.running = False

#--------------------------------------------------------------------------------------------------------
    
def time_is_up():
    end = st.session_state.end_time
    return end is not None and time.time() >= end
  
#--------------------------------------------------------------------------------------------------------

# 3. Auto-updating timer fragment (runs every 1 second when active)
@st.fragment(run_every=1)
def display_timer():
    saved = st.session_state["player_guess_word_list"]
    finished = st.session_state["secret_word"] in saved or len(saved) >= 5

    # situation 1: game finished (word guessed or 5 tries used) -> show "Done", stop the clock
    if finished:
        st.session_state.running = False
        label, percent = "🏁 Done", 0

    # situation 2: time over -> show 00:00; if it was running, set running False and st.rerun()
    elif time_is_up():
        if st.session_state.running :
            st.session_state.running = False
            st.rerun()
        label, percent = "🏁 Done", 0
    
    # situation 3: running -> work out minutes and seconds left
    elif st.session_state.running and st.session_state.end_time:   # situation 3
        remaining = int(st.session_state.end_time - time.time())
        mins, secs = divmod(remaining, 60)
        label = f"⏱ {mins:02d}:{secs:02d}"
        percent = remaining / DURATION * 100
    else:                                          # situation 4
        label, percent = "⏱ 03:00", 100

    st.markdown(
        f"""<div class="timer-label">{label}</div>
        <div class="timer-track"><div class="timer-fill" style="width:{percent:.0f}%"></div></div>""",
        unsafe_allow_html=True)

with st.container(key="timer_box"):
    display_timer()
    
#--------------------------------------------------------------------------------------------------------


@st.dialog("Welcome ✨")
def show_rules():
    st.markdown(
        f"""<h3 style='text-align: center;'>Hi🫶🏻</h3>
        <div style="text-align: center;">
        <p>I am <b>Wordigo</b>, a word guessing game</p>
        <p>Get ready for Christmas cheer, New Year magic and festive fun!</p>        """,
        unsafe_allow_html=True
    )
    st.markdown(
        "<h3 style='text-align: left;'>How to play <b>Wordigo</b></h3>", 
        unsafe_allow_html=True
    )
    #st.write("Guess the secret 5-letter word in 5 tries.")
    #st.write(" The theme of all words is around ***Christmas***, ***New Year*** and ***festivities***.")
    st.markdown(
        f"""
        <div style="text-align: left;">
        <p>1. Guess the secret 5-letter word in 5 tries.</p>

        """,

        unsafe_allow_html=True)
    st.markdown(
        f"""
        <div style="text-align: left;">
        <p>2. You will get 3 minutes to guess the correct word.</p>
        <p>3. Every game has a new secret word.</p>
        <p>4. After each guess, the colour of each letter tells you how your guess performed:</p>

        """,

        unsafe_allow_html=True)
    st.markdown(
        f"""
        <div style="text-align: center;">

        <p><b style="color:{COLOUR_HEX['green']}">Green</b>: Right Letter, Right Place</p>
        <p><b style="color:{COLOUR_HEX['yellow']}">Yellow</b>: Right Letter, Wrong Place</p>
        <p><b style="color:{COLOUR_HEX['red']}">Red</b>: letter is not in the word</p>
        """,

        unsafe_allow_html=True)

    st.markdown(
        f"""
        <div style="text-align: left;">
        <p><b>Your goal:</b></p>
        <p>Find the secret word in as few guesses as you can, before the timer runs out or you lose.</p>
        <p><b>Between you and me... 🤫</b></p>
        <p>Think Christmas, New Year and all things festive!</p>

        """,

        unsafe_allow_html=True)
    #st.write("Your goal:")
    #st.write("Find the correct word in minimum guesses.")
    #st.write("Type exactly 5 letters. A mistake in typing does not cost an attempt.")
    with st.container(horizontal_alignment="center"):
        if st.button("OK, let's play"):
            st.session_state["rule_seen"] = True
            st.session_state["running"] = True
            st.session_state["end_time"] = time.time() + DURATION
            st.rerun()
            
#--------------------------------------------------------------------------------------------------------


with st.form("guess_form",  clear_on_submit=True):
    player_guess = st.text_input("Enter a 5-letter word", max_chars=5)
    submitted = st.form_submit_button("Submit your guess")

player_guess_word_list = st.session_state["player_guess_word_list"]

#--------------------------------------------------------------------------------------------------------

if submitted:
    
    if st.session_state["secret_word"] in player_guess_word_list or len(player_guess_word_list) >= 5:
        st.warning("No attempts left") # secure no extra attempt if the word has been guessed. 
        
    elif len(player_guess) == 5 and player_guess.isalpha():
        st.session_state ['player_guess_word_list'].append(player_guess.upper())
        if player_guess.upper() ==  st.session_state ['secret_word'] :
            #st.balloons()
            st.snow()
        
    else:
        st.error("Enter a 5 letter word")
        


#--------------------------------------------------------------------------------------------------------

# ---- Board: 5 rows, 5 slots each ----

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

st.markdown(
   "<p style='text-align:center; margin-top:80px; font-size:0.9rem; color:#333;'>"
    "Made with ❤️ by Yamini</p>",
    unsafe_allow_html=True)

#--------------------------------------------------------------------------------------------------------

secret_word = st.session_state["secret_word"]
game_won = secret_word in player_guess_word_list
game_over = game_won or len(player_guess_word_list)>=5 or time_is_up()

#--------------------------------------------------------------------------------------------------------

def new_game():
    st.session_state["player_guess_word_list"] = []
    #st.session_state ['secret_word']=   "APPLE"
    st.session_state["secret_word"] = random.choice(words).upper()
    
    st.session_state["bg_pairs"] = random.choice(BG_PAIRS)

    st.session_state.end_time = time.time() + DURATION

    st.session_state["running"] = True


#--------------------------------------------------------------------------------------------------------

# Define the dialog using the @st.dialog decorator
@st.dialog("Game Over")

def show_result():
    
    if game_won:
        st.write(f"🎊Hurray!! ")
        st.write(f"Yes, the correct word was {secret_word}.")
        
    elif game_over:
        st.write(f"😔Sadly, you could not guess the word.")
        st.write(f"The correct word is {secret_word}")

    #st.button("New game", on_click=new_game)
    # Use an if-statement instead of on_click so st.rerun() closes the dialog cleanly
    if st.button("New game"):
        new_game()
        st.rerun()

#--------------------------------------------------------------------------------------------------------

if not st.session_state["rule_seen"]:
    show_rules()
elif game_over:
    show_result()


    











