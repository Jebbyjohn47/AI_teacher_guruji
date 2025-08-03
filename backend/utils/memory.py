from typing import List, Dict

# Simple in-memory dictionary to store chat history by book
chat_sessions: Dict[str, List[Dict[str, str]]] = {}

def init_session(book_name: str):
    """
    Initialize chat session memory for a specific book.
    """
    if book_name not in chat_sessions:
        chat_sessions[book_name] = []

def get_chat_history(book_name: str) -> List[Dict[str, str]]:
    """
    Retrieve chat history for a book.
    """
    return chat_sessions.get(book_name, [])

def add_message(book_name: str, role: str, content: str):
    """
    Add a message to the chat history.
    """
    if book_name not in chat_sessions:
        init_session(book_name)
    chat_sessions[book_name].append({
        "role": role,
        "content": content
    })

def clear_chat(book_name: str):
    """
    Clear chat history for a specific book.
    """
    chat_sessions[book_name] = []
