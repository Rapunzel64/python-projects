# Calculator 

import streamlit as st

st.set_page_config(page_title="🔢Simple Calculator", layout="centered")

st.markdown('<div class="stTitle"> 🔢Simple Calculator </div>', unsafe_allow_html=True)

css_style = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Roboto', sans-serif;
    }

    .stApp {
         background: linear-gradient(135deg, #e6ccff 0%, #ffe6f0 50%, #ffe6cc 100%);
         background-position: center;
         background-repeat: no-repeat;
         background-attachment: fixed;
         min-height: 100vh;
         }
    
    .stTitle {
        text-align: center;
        font-size: 3.5em;
        font-weight: 800;
        margin-bottom: 20px;
        color: #003366;
        text-shadow: 2px 2px 4px #cccccc;
    }

    /* Operation-specific result styles */

    .stResult.op-add {
        background: linear-gradient(90deg,#e0fff2,#e6fff8);
        color: #0b6b3a;
        border: 2px solid #0b6b3a;
        padding: 12px;
        border-radius: 10px;
        font-weight: 800;
        transition: box-shadow 200ms ease;
    }
    .stResult.op-sub {
        background: linear-gradient(90deg,#fff4e6,#fff9e6);
        color: #b35900;
        border: 2px solid #b35900;
        padding: 12px;
        border-radius: 10px;
        font-weight: 800;
    }
    .stResult.op-mul {
        background: linear-gradient(90deg,#f0f0ff,#e6e6ff);
        color: #2a2a8f;
        border: 2px solid #2a2a8f;
        padding: 12px;
        border-radius: 10px;
        font-weight: 800;
    }
    .stResult.op-div {
        background: linear-gradient(90deg,#ffe6e6,#fff0f0);
        color: #8b0000;
        border: 2px solid #8b0000;
        padding: 12px;
        border-radius: 10px;
        font-weight: 800;
    }
    .stResult.op-mod {
        background: linear-gradient(90deg,#f9e6ff,#f2e6ff);
        color: #5b2a6f;
        border: 2px solid #5b2a6f;
        padding: 12px;
        border-radius: 10px;
        font-weight: 800;
    }
    .stResult.op-power {
        background: linear-gradient(90deg,#e6f7ff,#e6f7ff);
        color: #004466;
        border: 2px solid #004466;
        padding: 12px;
        border-radius: 10px;
        font-weight: 800;
    }
    .stResult.op-root {
        background: linear-gradient(90deg,#e6ffe6,#f0fff0);
        color: #006600;
        border: 2px solid #006600;
        padding: 12px;
        border-radius: 10px;
        font-weight: 800;
    }
    .stResult.op-exit {
        background: #ffffff;
        color: #666666;
        border: 2px dashed #999999;
        padding: 12px;
        border-radius: 10px;
        font-weight: 700;
    }
    .stResult.op-invalid {
        background: #fff0f5;
        color: #990033;
        border: 2px solid #990033;
        padding: 12px;
        border-radius: 10px;
        font-weight: 800;
    }

    .stNumberInput {
        font-size: 2.8em;
        color: black;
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

    :root {
        --radio-bg: #f7fbff;
        --radio-border: #d6e9ff;
        --radio-accent: #0078d4;
        --radio-width: 260px;
        --radio-padding: 12px;
        --radio-font-size: 1.15rem;
    }

    /* Target Streamlit radio group (role="radiogroup") and labels */

    div[role="radiogroup"] {
        display: flex !important;
        flex-wrap: wrap;
        gap: 10px;
        align-items: center;
    }

    div[role="radiogroup"] > label, div[role="radiogroup"] > div {
        display: flex !important;
        align-items: center;
        gap: 10px;
        background: var(--radio-bg);
        border: 1px solid var(--radio-border);
        padding: var(--radio-padding);
        border-radius: 10px;
        width: var(--radio-width);
        cursor: pointer;
        transition: box-shadow 140ms ease, transform 140ms ease;
        font-size: var(--radio-font-size);
        color: #003366;
        box-sizing: border-box;
    }

    /* Enlarge the visible radio control */

    div[role="radiogroup"] input[type="radio"] {
        transform: scale(1.4);
        margin: 0 6px 0 0;
        accent-color: var(--radio-accent);
    }

    div[role="radiogroup"] > label:hover, div[role="radiogroup"] > div:hover {
        box-shadow: 0 6px 18px rgba(0,0,0,0.08);
        transform: translateY(-2px);
    }

    /* Style the selected option distinctly */

    div[role="radiogroup"] input[type="radio"]:checked + span,
    div[role="radiogroup"] input[type="radio"]:checked ~ span,
    div[role="radiogroup"] input[type="radio"]:checked + div span {
        font-weight: 800;
        color: var(--radio-accent);
    }

    /* Make labels wrap nicely on small screens */

    @media (max-width: 520px) {
        div[role="radiogroup"] > label, div[role="radiogroup"] > div {
            width: 100% !important;
        }
    }
    .stResult {
        font-size: 2em;
        color: #003366;
        display: flex;
        justify-content: center;
        align-items: center;
        border-radius: 15px;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
        border: 5px solid black;
    }

    .stWrite {
        font-size: 2.5em;
        color: black;
        text-align: center;
        font-weight: 700;
        margin-top: 20px;
    }


    /* Alternative: target all buttons in forms */
    .stForm button {
        font-size: 1.8em !important;
        font-weight: 700 !important;
        background: linear-gradient(135deg, #0078d4 0%, #005a9e 100%) !important;
        color: white !important;
        padding: 3px 20px !important;
        border: 2px solid #003d7a !important;
        border-radius: 12px !important;
        cursor: pointer !important;
        width: 100% !important;
        box-shadow: 0 4px 12px rgba(0, 120, 212, 0.3) !important;
        letter-spacing: 0.5px !important;
    }

    .stForm button:hover {
        background: linear-gradient(135deg, #005a9e 0%, #003d7a 100%) !important;
        box-shadow: 0 6px 20px rgba(0, 120, 212, 0.5) !important;
        transform: translateY(-2px) !important;
    }

    .stForm button:active {
        background: linear-gradient(135deg, #003d7a 0%, #002d5c 100%) !important;
        box-shadow: 0 2px 8px rgba(0, 120, 212, 0.3) !important;
        transform: translateY(0) !important;
    }
"""
st.markdown(css_style, unsafe_allow_html=True)

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero..."

def power(a, b):
    return a ** b

def exit():
    return " "


with st.form("Start Calculator"):
    play_choice = st.radio("Select Operation: ", ("➕", "➖", "✖️", "➗","✖️✖️(power)","❌(exit)"), index=0, horizontal=True)
    a = st.number_input("Enter First Number: ",value=0)
    b = st.number_input("Enter Second Number: ",value=0)
    submitted = st.form_submit_button("Calculate")


choice = play_choice
if choice == "➕":
    st.markdown(f"<div class='stResult op-add'>{a} + {b} = {add(a, b)}</div>", unsafe_allow_html=True)
elif choice == "➖":
    st.markdown(f"<div class='stResult op-sub'>{a} - {b} = {sub(a, b)}</div>", unsafe_allow_html=True)
elif choice == "✖️":
    st.markdown(f"<div class='stResult op-mul'>{a} * {b} = {mul(a, b)}</div>", unsafe_allow_html=True)
elif choice == "➗":
    st.markdown(f"<div class='stResult op-div'>{a} / {b} = {div(a, b)}</div>", unsafe_allow_html=True)
elif choice == "✖️✖️(power)":
    st.markdown(f"<div class='stResult op-power'>{a} ** {b} = {power(a, b)}</div>", unsafe_allow_html=True)
elif choice == "❌(exit)":
    st.markdown("<div class='stResult op-exit'>Exiting calculator.</div>", unsafe_allow_html=True)
else:
    st.markdown("<div class='stResult op-invalid'>Invalid input. Please enter a number between 1 and 8.</div>", unsafe_allow_html=True)
