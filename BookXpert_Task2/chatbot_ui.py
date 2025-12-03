import streamlit as st
import requests

st.set_page_config(page_title="Recipe Chatbot", page_icon="🍳", layout="wide")

st.markdown("""
    <style>
        .msg-user {
            background-color: #1e1e1e;
            color: white;
            padding: 10px;
            border-radius: 8px;
            margin: 10px 0;
            text-align: right;
        }
        .msg-bot {
            background-color: #262626;
            color: #ddd;
            padding: 10px;
            border-radius: 8px;
            margin: 10px 0;
        }
    </style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🍳 AI Recipe Chatbot")

ingredients = st.text_input("Enter ingredients:")

if st.button("Get Recipe"):
    if not ingredients.strip():
        st.warning("Enter ingredients.")
    else:
        with st.spinner("ChefBot is thinking... 🍳"):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/chat",
                    json={"ingredients": ingredients},
                    timeout=120
                )
                recipe = (
                    response.json().get("recipe", "No recipe found.")
                    if response.status_code == 200
                    else "API Error"
                )
            except Exception as e:
                recipe = f"Error: {e}"

        # store only the latest user + response
        st.session_state.messages = [
            {"role": "user", "content": ingredients},
            {"role": "bot", "content": recipe}
        ]

        st.rerun()

# ---------------- DISPLAY ONLY LATEST ----------------
if st.session_state.messages:
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"<div class='msg-user'>{msg['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='msg-bot'>{msg['content']}</div>", unsafe_allow_html=True)
