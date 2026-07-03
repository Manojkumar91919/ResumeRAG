# Resume Q&A Chatbot

A production-ready, responsive web application for a Resume Q&A Chatbot using Retrieval-Augmented Generation (RAG). The application allows users to upload PDF resumes and ask natural language questions about the candidate's skills, experience, and projects.

## Architecture

- **Frontend**: Streamlit (with custom CSS for modern dashboard design)
- **Backend**: FastAPI
- **Workflow Orchestration**: LangGraph
- **LLM**: OpenAI GPT-4o
- **Embeddings**: OpenAI text-embedding-3-small
- **Vector Database**: FAISS (local)
- **Document Processing**: PyPDFLoader via LangChain Community
- **Observability**: LangSmith

## Project Structure

```text
resume-rag-chatbot/
│
├── app.py                  # Streamlit frontend application
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API keys)
├── .env.example            # Template for environment variables
├── README.md               # Setup instructions
│
├── backend/
│   ├── api.py              # FastAPI application endpoints
│   ├── config.py           # Configuration and environment variables
│   ├── embeddings.py       # FAISS vector store and OpenAI embeddings
│   ├── graph.py            # LangGraph workflow definition
│   ├── parser.py           # PDF parsing and chunking
│   ├── prompts.py          # System prompts for RAG
│   ├── rag_pipeline.py     # Wrapper to invoke LangGraph workflow
│   ├── retrieval.py        # Context retrieval logic
│   └── utils.py            # Logging setup
│
├── frontend/
│   ├── components.py       # Streamlit UI components
│   └── styles.css          # Custom styling
│
├── data/                   # Uploaded PDFs storage
├── logs/                   # Execution logs
└── vectorstore/            # FAISS index storage
```

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables**
   Create a `.env` file from `.env.example` and add your OpenAI and LangSmith API keys:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   LANGCHAIN_API_KEY=your_langsmith_api_key_here
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_PROJECT=Resume_QA_Chatbot
   ```

3. **Start the FastAPI Backend**
   In one terminal, start the backend server:
   ```bash
   uvicorn backend.api:app --reload --port 8000
   ```

4. **Start the Streamlit Frontend**
   In a second terminal, start the frontend interface:
   ```bash
   streamlit run app.py
   ```

5. **Usage**
   - Open your browser to the Streamlit local URL (usually `http://localhost:8501`).
   - Use the sidebar to upload a PDF resume.
   - Wait for the processing to finish (Upload -> Extract -> Chunk -> Embed -> FAISS).
   - Use the chat interface to ask questions about the resume.
