import streamlit as st

def load_css(file_name: str):
    with open(file_name, "r") as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def render_chat_message(sender: str, message: str):
    if sender.lower() == "user" or sender.lower() == "you":
        st.markdown(f'<div class="chat-container"><div class="user-bubble"><strong>You:</strong><br>{message}</div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="chat-container"><div class="ai-bubble"><strong>AI:</strong><br>{message}</div></div>', unsafe_allow_html=True)
