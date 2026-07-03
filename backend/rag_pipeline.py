from backend.graph import app_graph
from backend.utils import setup_logger

logger = setup_logger(__name__)

def process_resume_pipeline(file_path: str):
    """
    Runs the document processing part of the LangGraph workflow.
    """
    logger.info("Starting process_resume_pipeline")
    initial_state = {"file_path": file_path, "question": None}
    result = app_graph.invoke(initial_state)
    
    if result.get("error"):
        logger.error(f"Pipeline failed: {result['error']}")
        raise Exception(result["error"])
        
    return True

def ask_question_pipeline(question: str) -> str:
    """
    Runs the Q&A part of the LangGraph workflow.
    """
    logger.info("Starting ask_question_pipeline")
    initial_state = {"file_path": None, "question": question}
    result = app_graph.invoke(initial_state)
    
    if result.get("error"):
        logger.error(f"Pipeline failed: {result['error']}")
        return "An error occurred while answering your question."
        
    return result.get("answer", "No answer generated.")
