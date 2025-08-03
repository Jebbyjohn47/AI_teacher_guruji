# -------------------------------
# 📄 background_tasks.py
# -------------------------------
# This script is executed as a background process after a PDF is uploaded.
# It performs two key tasks:
#   1. Converts the book into vector embeddings and stores in ChromaDB.
#   2. Generates and stores question-answer pairs using GPT.
# -------------------------------

import sys
import os
import fitz  # PyMuPDF for reading PDFs

# Internal utility functions
from utils.vectorstore import create_vectorstore_from_text
from agents.qa_generator_agent import generate_qa_and_store  # QA agent for extracting QAs


def process_file(file_path):
    """
    Reads the uploaded PDF, extracts its text,
    stores it in vector form (Chroma), and
    triggers the QA generation agent.

    Args:
        file_path (str): Full path to the uploaded PDF file.
    """
    # Open and read the PDF
    doc = fitz.open(file_path)
    full_text = "\n".join(page.get_text() for page in doc)

    # Determine Chroma vector store path (named after file)
    persist_path = os.path.join("db", "chroma", os.path.basename(file_path))

    print(">>>>>>>>>>>>>>>>>>>>>> create_vectorstore_from_text <<<<<<<<<<<<<<<<<<<<<<")
    # Store the PDF content as vector embeddings
    create_vectorstore_from_text([full_text], persist_path)

    print(">>>>>>>>>>>>>>>>>>>>>> generate_qa_and_store <<<<<<<<<<<<<<<<<<<<<<")
    # Generate and store QA pairs from the vectorized content
    generate_qa_and_store(persist_path)


if __name__ == "__main__":
    # When run directly as a script, get file path from CLI
    file_path = sys.argv[1]
    process_file(file_path)
