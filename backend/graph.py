from typing import TypedDict, List, Optional, Any
from langgraph.graph import StateGraph, START, END
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI
from backend.config import Config
from backend.utils import setup_logger
from backend.parser import process_pdf
from backend.embeddings import create_and_store_embeddings
from backend.retrieval import retrieve_context
from backend.prompts import rag_prompt_template

logger = setup_logger(__name__)

class GraphState(TypedDict):
    file_path: Optional[str]
    chunks: Optional[List[Any]]
    question: Optional[str]
    context: Optional[str]
    answer: Optional[str]
    error: Optional[str]

# --- Nodes ---

def extract_and_chunk(state: GraphState):
    logger.info("Node: extract_and_chunk")
    file_path = state.get("file_path")
    try:
        chunks = process_pdf(file_path)
        return {"chunks": chunks, "error": None}
    except Exception as e:
        logger.error(f"Error in extract_and_chunk: {e}")
        return {"error": str(e)}

def generate_and_store_embeddings(state: GraphState):
    logger.info("Node: generate_and_store_embeddings")
    chunks = state.get("chunks")
    if not chunks:
        return {"error": "No chunks available to generate embeddings."}
    
    try:
        create_and_store_embeddings(chunks)
        return {"error": None}
    except Exception as e:
        logger.error(f"Error in generate_and_store_embeddings: {e}")
        return {"error": str(e)}

def retrieve_relevant_chunks(state: GraphState):
    logger.info("Node: retrieve_relevant_chunks")
    question = state.get("question")
    if not question:
        return {"error": "No question provided."}
        
    try:
        context = retrieve_context(question)
        return {"context": context, "error": None}
    except Exception as e:
        logger.error(f"Error in retrieve_relevant_chunks: {e}")
        return {"error": str(e)}

def generate_answer_node(state: GraphState):
    logger.info("Node: generate_answer_node")
    question = state.get("question")
    context = state.get("context")
    
    if not question or not context:
        return {"answer": "The requested information is not available in the uploaded resume."}
        
    try:
        llm = ChatOpenAI(model=Config.LLM_MODEL, temperature=0, api_key=Config.OPENAI_API_KEY)
        chain = rag_prompt_template | llm
        
        logger.info("Calling OpenAI for Response Generation")
        response = chain.invoke({"context": context, "question": question})
        logger.info("Response Generated")
        
        return {"answer": response.content, "error": None}
    except Exception as e:
        logger.error(f"Error in generate_answer_node: {e}")
        return {"error": str(e)}

# --- Graph Definition ---

def build_graph():
    workflow = StateGraph(GraphState)

    # Add nodes
    workflow.add_node("extract_and_chunk", extract_and_chunk)
    workflow.add_node("generate_and_store_embeddings", generate_and_store_embeddings)
    workflow.add_node("retrieve_relevant_chunks", retrieve_relevant_chunks)
    workflow.add_node("generate_answer", generate_answer_node)

    # Conditional routing based on the state
    def route_start(state: GraphState):
        if state.get("file_path"):
            return "extract_and_chunk"
        elif state.get("question"):
            return "retrieve_relevant_chunks"
        else:
            return END

    workflow.add_conditional_edges(START, route_start)
    
    workflow.add_edge("extract_and_chunk", "generate_and_store_embeddings")
    workflow.add_edge("generate_and_store_embeddings", END)
    
    workflow.add_edge("retrieve_relevant_chunks", "generate_answer")
    workflow.add_edge("generate_answer", END)

    return workflow.compile()

app_graph = build_graph()
