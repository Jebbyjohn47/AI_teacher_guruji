import os
import uuid
from typing import List

from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.docstore.document import Document as LangDocument
from dotenv import load_dotenv

load_dotenv()

# Load from .env
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

embedding_model = OpenAIEmbeddings(model="text-embedding-ada-002", openai_api_key=OPENAI_API_KEY)
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

def create_vectorstore_from_text(text: list, persist_dir: str) -> Chroma:
    """
    Splits text and creates a persistent vectorstore using Chroma.
    """
    # Split the text into chunks
    docs: List[LangDocument] = text_splitter.create_documents(text)
    # print(f" Docs>>>>>>{docs}")
    # Generate vector store
    vectordb = Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        persist_directory=persist_dir
    )
    vectordb.persist()
    return vectordb

def create_vectorstore_from_documents(docs: list, persist_dir: str) -> Chroma:
    vectordb = Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        persist_directory=persist_dir
    )
    vectordb.persist()
    return vectordb

def load_vectorstore(persist_dir: str) -> Chroma:
    """
    Load existing Chroma vectorstore.
    """
    vectordb = Chroma(
        embedding_function=embedding_model,
        persist_directory=persist_dir
    )
    return vectordb

def search_similar_chunks(vectordb: Chroma, query: str, k: int = 3) -> List[str]:
    """
    Perform similarity search for the top-k chunks from vectorstore.
    """
    results = vectordb.similarity_search(query, k=k)
    return [doc.page_content for doc in results]
