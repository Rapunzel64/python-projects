# number guessing game
import random
import streamlit as st 
import base64
import os

st.set_page_config(page_title="Number Guessing Game", layout="centered")

# Load and encode background image
def get_base64_image(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except FileNotFoundError:
        return None

image_base64 = get_base64_image("image guess.webp")

# Custom CSS for styling with background image
css_style = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Roboto', sans-serif;
    }
    
    .stApp {"""

if image_base64:
    css_style += f"""
       background-image: url("data:image/jpeg;base64,{image_base64}");
       background-size: cover;
       background-position: center;
       background-repeat: no-repeat;
       background-attachment: fixed;
    """
else:
    css_style += """
       background: linear-gradient(135deg, #e6ccff 0%, #ffe6f0 50%, #ffe6cc 100%);
       background-size: cover;
       background-position: center;
       background-repeat: no-repeat;
       background-attachment: fixed;
    """

css_style += """
       min-height: 100vh;
       }

    .stTitle {
        text-align: center;
        font-size: 3.5em;
        font-weight: 800;
        margin-bottom: 20px;
        color: white;
        text-shadow: 2px 2px 4px #000000;
    } 

    .stNumberInput label {
        font-size: 2.8em;
        color: black;
    }

    .stSubheader{
        font-size: 1.5em;
        font-weight: 600;
        color: white;
        text-align: center;
        margin-top: 5px;
    }

    .stButton {
        color: black;
        font-color: black;
        text-align: center;
        font-size: 2.5em;
    }

    .stForm{    
        font-size: 1.8em;
        color: black;
        text-align: left;
        font-weight: 700;
        background: linear-gradient(135deg, #e6ccff 0%, #ffe6f0 50%, #ffe6cc 100%);
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
        border: 3px solid black;
    }
    
    .stForm input {
        font-size: 1.3em;
        padding: 12px;
        border-radius: 8px;
        border: 2px solid purple;
    }
    
    .stForm label {
        font-size: 5em;
        font-weight: bold;
        color: darkmagenta;
    }

    .stInfo {
        font-size: 1.5em;
        color: white;
        font-weight: 700;
        background-color: rgba(0, 0, 0, 0.6);
        padding: 15px;
    }
    </style>
    """

st.markdown(css_style, unsafe_allow_html=True)

st.markdown('<div class="stTitle"> 🔢 Number Guessing Game </div>', unsafe_allow_html=True)

# Custom subheader with CSS
st.markdown('<div class="stSubheader">Welcome to the number guessing game!..</div>', unsafe_allow_html=True)
st.markdown('<div class="stSubheader">I have selected a number between 1 to 100..</div>', unsafe_allow_html=True)

# Simple session state for tracking
if "guess_limit" not in st.session_state:
    st.session_state.guess_limit = 7
    st.session_state.number_to_guess = random.randint(1, 100)

# Use form to avoid multiple input issues
with st.form("guessing_form"):
    play_choice = st.radio("Do you want to play?  yes/no: ", ("yes", "no"))
    guess_input = st.number_input("Enter your guess: ")
    submitted = st.form_submit_button("Submit")

if submitted:
    if play_choice == "yes":
        if st.session_state.guess_limit <= 0:
            st.error("Start Guessing Game... you have exhausted all your attempts!")
            st.text(f"the number was: {st.session_state.number_to_guess}")
            if st.button("Restart"):
                st.session_state.guess_limit = 7
                st.session_state.number_to_guess = random.randint(1, 100)
                st.rerun()
        else:
            guess = int(guess_input) if guess_input else 0
            
            if guess < 1 or guess > 100:
                st.markdown('<div class="stInfo">please guess a number within the range between 1 to 100..</div>', unsafe_allow_html=True)
            elif guess < st.session_state.number_to_guess:
                st.session_state.guess_limit -= 1
                st.markdown(f'<div class="stInfo">too low! try again.. ({st.session_state.guess_limit} attempts left)</div>', unsafe_allow_html=True)
            elif guess > st.session_state.number_to_guess:
                st.session_state.guess_limit -= 1
                st.markdown(f'<div class="stInfo">too high! try again.. ({st.session_state.guess_limit} attempts left)</div>', unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='stInfo'>congratulations! you guessed the number {st.session_state.number_to_guess}!</div>", unsafe_allow_html=True)
                if st.button("Restart"):
                    st.session_state.guess_limit = 7
                    st.session_state.number_to_guess = random.randint(1, 100)
                    st.rerun()
    elif play_choice == "no":
        st.markdown("<div class='stInfo'>maybe next time! goodbye..</div>", unsafe_allow_html=True)


