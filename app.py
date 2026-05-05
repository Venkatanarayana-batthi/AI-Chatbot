import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
st.set_page_config(page_title="Groq AI Chatbot",page_icon="⚡")
st.title("⚡Groq AI Chatbot")

mode=st.sidebar.selectbox("Choose Assistant Mode",
                          ["Tutor","Friend","Coding Assistance"])
if st.sidebar.button("Reset chat"):
    st.session_state.messages=[]
    
system_prompts={
    "Tutor": "You are a helpful tutor who explains concepts simply.",
    "Friend": "You are a friendly conversational assistant.",
    "Coding Assistant": "You are an expert coding assistant who helps debug and write code."    
}

if "message" not in st.session_state:
    st.session_state.messages=[{"role": "system", "content": system_prompts[mode]}]
    
if st.session_state.messages[0]["content"]!=system_prompts[mode]:
    st.session_state.messages=[{"role": "system", "content": system_prompts[mode]}]

user_input=st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)
    
    response=client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=st.session_state["messages"],
        temperature=0.7
    )
    bot_reply=response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    
    with st.chat_message("assistant"):
        st.write(bot_reply)
    