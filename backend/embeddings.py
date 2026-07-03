import os
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from backend.config import Config
from backend.utils import setup_logger
from langchain_core.documents import Document
from typing import List

logger = setup_logger(__name__)

def get_embeddings_model():
    return OpenAIEmbeddings(model=Config.EMBEDDING_MODEL, api_key=Config.OPENAI_API_KEY)

def create_and_store_embeddings(chunks: List[Document]):
    """
    Generates embeddings for chunks and stores them in a local FAISS index.
    """
    try:
        logger.info("Creating Embeddings and Initializing FAISS")
        embeddings = get_embeddings_model()
        
        # Initialize and save the FAISS vector store
        vectorstore = FAISS.from_documents(chunks, embeddings)
        
        save_path = os.path.join(Config.VECTOR_STORE_DIR, "faiss_index")
        vectorstore.save_local(save_path)
        
        logger.info(f"Vector Store Ready at {save_path}")
        return True
    except Exception as e:
        logger.error(f"Error creating embeddings: {e}")
        raise e

def load_vectorstore():
    """
    Loads the local FAISS index.
    """
    try:
        save_path = os.path.join(Config.VECTOR_STORE_DIR, "faiss_index")
        if not os.path.exists(save_path):
            logger.warning("Vector store not found. Please upload a resume first.")
            return None
            
        embeddings = get_embeddings_model()
        vectorstore = FAISS.load_local(save_path, embeddings, allow_dangerous_deserialization=True)
        return vectorstore
    except Exception as e:
        logger.error(f"Error loading vectorstore: {e}")
        raise e

def clear_vectorstore():
    """
    Deletes the local FAISS index.
    """
    try:
        save_path = os.path.join(Config.VECTOR_STORE_DIR, "faiss_index")
        if os.path.exists(save_path):
            import shutil
            shutil.rmtree(save_path)
            logger.info("Vector store cleared.")
            return True
        return False
    except Exception as e:
        logger.error(f"Error clearing vectorstore: {e}")
        raise e
