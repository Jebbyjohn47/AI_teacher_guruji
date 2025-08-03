# ------------------------- IMPORTS -------------------------

from fastapi import FastAPI, Request
from fastapi import UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import fitz  # PyMuPDF for PDF parsing
import subprocess

# Internal imports
from agents.orchestrator_agent import orchestrator_agent
from agents.qa_generator_agent import generate_qa_and_store
from utils.loader import list_pdfs
from utils.memory import get_chat_history, add_message, init_session
from utils.vectorstore import create_vectorstore_from_text, load_vectorstore, search_similar_chunks
from agents.guide_agent import guide_agent
from agents.validator_agent import validate_agent
from fastapi import HTTPException

# ------------------------- APP CONFIG -------------------------

app = FastAPI()

# Enable CORS for all origins (for frontend communication)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------- GLOBAL PATHS -------------------------

DATA_DIR = "../data/books"
VECTORSTORE_DIR = "../db/chroma"


# ------------------------- Pydantic MODELS -------------------------

class ChatRequest(BaseModel):
    book_name: str
    question: str
    role: str  # "student" or "guruji"


class ChatHistory(BaseModel):
    book_name: str


class BookSelectRequest(BaseModel):
    book_name: str


# ------------------------- STARTUP HOOK -------------------------

@app.on_event("startup")
async def startup_event():
    """
    FastAPI startup hook (currently unused).
    """
    pass


# ------------------------- GET /books -------------------------

@app.get("/books")
def get_books():
    """
    List all uploaded books.
    """
    return {"books": list_pdfs()}


# ------------------------- POST /select_book -------------------------

@app.post("/select_book")
def select_book(req: BookSelectRequest):
    """
    Initialize session for a selected book.
    """
    book_name = req.book_name
    book_path = os.path.join(DATA_DIR, req.book_name)

    # Check if book exists
    if not os.path.exists(book_path):
        return {"error": "Book not found."}

    if not book_name:
        raise HTTPException(status_code=400, detail="book_name is required")

    # Initialize memory/session
    init_session(book_name)

    return {"message": f"Session initialized for book: {book_name}"}
    # return {"message": f"Book '{req.book_name}' selected."}


# ------------------------- POST /chat -------------------------

@app.post("/chat")
def chat(req: ChatRequest):
    """
    Handles student interaction.
    Orchestrates between guide and validation agents based on user input.
    """
    persist_path = os.path.join(VECTORSTORE_DIR, req.book_name)

    # Ensure vectorstore is available
    if not os.path.exists(persist_path):
        return {"error": "Book vectorstore not found. Please select the book first."}

    # Save student's message to memory
    add_message(req.book_name, req.role, req.question)

    # Load vector DB and search for relevant content
    vectordb = load_vectorstore(persist_path)
    relevant_chunks = search_similar_chunks(vectordb, req.question, k=3)
    context = "\n".join(relevant_chunks)

    # Decide whether to guide or validate
    mode = orchestrator_agent(req.question)

    if mode == "guide":
        response = guide_agent(req.question, context)
    else:  # mode == "validate"
        response = validate_agent(req.question, context)

    # Save Guruji’s response
    add_message(req.book_name, "guruji", response)

    return {
        "response": response,
        "chat_history": get_chat_history(req.book_name)
    }


# ------------------------- POST /chat_history -------------------------

@app.post("/chat_history")
def fetch_chat_history(req: ChatHistory):
    """
    Fetch complete chat history for a book session.
    """
    book_name = req.book_name
    return {"history": get_chat_history(book_name)}


# ------------------------- POST /upload -------------------------

@app.post("/upload")
async def upload_book(file: UploadFile = File(...)):
    """
    Handles PDF upload from the user.
    Saves it locally and triggers background processing (vectorizing + QA).
    """
    # Allow only PDF files
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are supported."}

    save_path = os.path.join("data", "books", file.filename)
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    # Save the uploaded file
    with open(save_path, "wb") as buffer:
        buffer.write(await file.read())

    # Launch background script to vectorize and generate QAs
    subprocess.Popen(["python", "background_tasks.py", save_path])

    return {"message": f"File '{file.filename}' uploaded. Processing in background."}
