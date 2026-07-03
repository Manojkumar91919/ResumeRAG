import os
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from backend.config import Config
from backend.rag_pipeline import process_resume_pipeline, ask_question_pipeline
from backend.embeddings import clear_vectorstore
from backend.utils import setup_logger

logger = setup_logger(__name__)

app = FastAPI(title="Resume Q&A API", description="API for Resume Q&A Chatbot")

class QuestionRequest(BaseModel):
    question: str

@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    try:
        file_path = os.path.join(Config.DATA_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        logger.info(f"Resume uploaded: {file.filename}")
        
        # Process the resume
        process_resume_pipeline(file_path)
        
        return {"message": "Resume uploaded and processed successfully."}
    except Exception as e:
        logger.error(f"Error during upload: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ask")
async def ask_question(request: QuestionRequest):
    if not request.question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
        
    try:
        answer = ask_question_pipeline(request.question)
        return {"answer": answer}
    except Exception as e:
        logger.error(f"Error during question answering: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reset")
async def reset_system():
    try:
        clear_vectorstore()
        # Clear data directory
        for filename in os.listdir(Config.DATA_DIR):
            file_path = os.path.join(Config.DATA_DIR, filename)
            if os.path.isfile(file_path):
                os.remove(file_path)
                
        logger.info("System reset successfully.")
        return {"message": "System reset successfully."}
    except Exception as e:
        logger.error(f"Error during reset: {e}")
        raise HTTPException(status_code=500, detail=str(e))
