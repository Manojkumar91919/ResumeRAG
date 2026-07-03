import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY")
    LANGCHAIN_TRACING_V2 = os.getenv("LANGCHAIN_TRACING_V2", "true")
    LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT", "Resume_QA_Chatbot")
    
    # Vector store configuration
    VECTOR_STORE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "vectorstore")
    
    # Data directory
    DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

    # Models
    LLM_MODEL = "gpt-4o"
    EMBEDDING_MODEL = "text-embedding-3-small"

# Ensure directories exist
os.makedirs(Config.VECTOR_STORE_DIR, exist_ok=True)
os.makedirs(Config.DATA_DIR, exist_ok=True)
os.makedirs(os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs"), exist_ok=True)
