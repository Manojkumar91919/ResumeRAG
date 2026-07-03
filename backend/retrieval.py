from backend.embeddings import load_vectorstore
from backend.utils import setup_logger

logger = setup_logger(__name__)

def retrieve_context(query: str, k: int = 4) -> str:
    """
    Retrieves the most relevant chunks for the given query.
    """
    logger.info(f"Retrieving Context for query: {query}")
    vectorstore = load_vectorstore()
    
    if not vectorstore:
        logger.error("Vector store is not initialized.")
        return ""
        
    try:
        retriever = vectorstore.as_retriever(search_kwargs={"k": k})
        docs = retriever.invoke(query)
        logger.info(f"Retrieved {len(docs)} relevant chunks.")
        
        context = "\n\n".join([doc.page_content for doc in docs])
        return context
    except Exception as e:
        logger.error(f"Error retrieving context: {e}")
        raise e
