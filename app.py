import streamlit as st
import requests
import os
from frontend.components import load_css, render_chat_message

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Resume Q&A Chatbot",
    page_icon="📄",
    layout="wide"
)

# Load custom CSS
css_path = os.path.join(os.path.dirname(__file__), "frontend", "styles.css")
load_css(css_path)

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []
if "system_ready" not in st.session_state:
    st.session_state.system_ready = False

# Sidebar
with st.sidebar:
    st.header("Configuration")
    
    # In a real-world app, you might input keys here and send them to backend.
    # For this project, we are using the .env file.
    st.info("API Keys are securely loaded from the environment variables.")
    
    st.divider()
    
    st.header("Upload Resume")
    uploaded_file = st.file_uploader("Drag & Drop PDF", type=["pdf"])
    
    if uploaded_file is not None:
        if st.button("Process Resume"):
            with st.spinner("Uploading and processing..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                    response = requests.post(f"{API_URL}/upload", files=files)
                    
                    if response.status_code == 200:
                        st.session_state.system_ready = True
                        st.success("✔ Resume Uploaded")
                        st.success("✔ Embeddings Created")
                        st.success("✔ Vector Store Ready")
                        st.session_state.messages = [{"role": "ai", "content": "Hello! I have processed the resume. Ask me anything about the candidate."}]
                    else:
                        st.error(f"Error: {response.json().get('detail', 'Unknown error')}")
                except Exception as e:
                    st.error(f"Failed to connect to backend: {e}")
                    
    st.divider()
    
    if st.button("Clear Vector Database & Chat"):
        try:
            response = requests.post(f"{API_URL}/reset")
            if response.status_code == 200:
                st.session_state.system_ready = False
                st.session_state.messages = []
                st.success("System reset successfully.")
            else:
                st.error("Failed to reset system.")
        except Exception as e:
            st.error(f"Failed to connect to backend: {e}")
            
    st.divider()
    st.header("Dashboard Info")
    st.markdown("- **Engine**: LangGraph & OpenAI\n- **Vector Store**: FAISS\n- **Tracing**: LangSmith")

# Main Interface
st.title("Resume Q&A Chatbot")
st.markdown("Upload a candidate's resume and ask natural language questions about their experience, skills, and projects.")

# Chat Container
chat_container = st.container()

with chat_container:
    for msg in st.session_state.messages:
        render_chat_message(msg["role"], msg["content"])

# User Input
if st.session_state.system_ready:
    with st.form("chat_form", clear_on_submit=True):
        col1, col2 = st.columns([5, 1])
        with col1:
            user_input = st.text_input("Ask a question:", placeholder="e.g. What are the candidate's technical skills?", label_visibility="collapsed")
        with col2:
            submit_button = st.form_submit_button("Send")
            
        if submit_button and user_input:
            # Display user message
            st.session_state.messages.append({"role": "user", "content": user_input})
            
            # Fetch AI response
            with st.spinner("AI is thinking..."):
                try:
                    response = requests.post(f"{API_URL}/ask", json={"question": user_input})
                    if response.status_code == 200:
                        answer = response.json().get("answer")
                        st.session_state.messages.append({"role": "ai", "content": answer})
                        st.rerun()
                    else:
                        st.error(f"Error: {response.json().get('detail', 'Unknown error')}")
                except Exception as e:
                    st.error(f"Failed to connect to backend: {e}")
else:
    st.info("Please upload and process a resume from the sidebar to start chatting.")
