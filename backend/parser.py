import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from backend.utils import setup_logger

logger = setup_logger(__name__)

def process_pdf(file_path: str):
    """
    Extracts text from a PDF and chunks it.
    """
    try:
        logger.info(f"Extracting Text from {file_path}")
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        
        logger.info(f"Chunking Document. Total pages: {len(documents)}")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            add_start_index=True,
        )
        chunks = text_splitter.split_documents(documents)
        logger.info(f"Generated {len(chunks)} chunks.")
        
        return chunks
    except Exception as e:
        logger.error(f"Error processing PDF {file_path}: {e}")
        raise e
