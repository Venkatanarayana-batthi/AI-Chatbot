import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY") or st.secrets["GROQ_API_KEY"]

client = Groq(api_key=api_key)

st.set_page_config(page_title="Groq AI Chatbot", page_icon="⚡")
st.title("⚡ Groq AI Chatbot")

mode = st.sidebar.selectbox(
    "Choose Assistant Mode",
    ["Tutor", "Friend", "Coding Assistant"]
)

if st.sidebar.button("Reset Chat"):
    prompt = {
        "Tutor": "You are a helpful tutor who explains concepts simply.",
        "Friend": "You are a friendly conversational assistant.",
        "Coding Assistant": "You are an expert coding assistant who helps debug and write code."
    }.get(mode, "You are a helpful assistant.")
    
    st.session_state.messages = [{"role": "system", "content": prompt}]

system_prompts = {
    "Tutor": "You are a helpful tutor who explains concepts simply.",
    "Friend": "You are a friendly conversational assistant.",
    "Coding Assistant": "You are an expert coding assistant who helps debug and write code."
}

if "messages" not in st.session_state:
    prompt = system_prompts.get(mode, "You are a helpful assistant.")
    st.session_state.messages = [{"role": "system", "content": prompt}]

if st.session_state.messages[0]["content"] != system_prompts[mode]:
    prompt = system_prompts.get(mode, "You are a helpful assistant.")
    st.session_state.messages = [{"role": "system", "content": prompt}]

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=st.session_state.messages,
        temperature=0.7
    )

    bot_reply = response.choices[0].message.content

  
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )

    with st.chat_message("assistant"):
        st.write(bot_reply)