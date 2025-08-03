import os
from utils.vectorstore import load_vectorstore, search_similar_chunks


def get_answer_for_question(book_name: str, question: str) -> str:
    """
    Given a question and book name, returns the most relevant paired answer
    stored during QA generation.
    """
    persist_path = os.path.join("db", "chroma", book_name)

    if not os.path.exists(persist_path):
        return "QA vectorstore not found for this book."

    # Load QA-enriched vectorstore
    vectordb = load_vectorstore(persist_path)

    # Search for the closest QA match
    results = search_similar_chunks(vectordb, question, k=1)
    if not results:
        return "No matching answer found."

    top_result = results[0]

    # Try to extract answer if formatted as: "Q: ... A: ..."
    if "A:" in top_result:
        return top_result.split("A:", 1)[-1].strip()

    return top_result  # fallback
