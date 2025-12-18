from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from typing import List
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

class RAGService:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vector_store = None
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    def create_vector_store(self, chunks: List[str], metadatas: List[dict] = None):
        documents = [Document(page_content=chunk, metadata=meta or {}) for chunk, meta in zip(chunks, metadatas or [{}] * len(chunks))]
        self.vector_store = FAISS.from_documents(documents, self.embeddings)
        return self.vector_store

    def add_documents(self, chunks: List[str], metadatas: List[dict] = None):
        if not self.vector_store:
            return self.create_vector_store(chunks, metadatas)
        
        documents = [Document(page_content=chunk, metadata=meta or {}) for chunk, meta in zip(chunks, metadatas or [{}] * len(chunks))]
        self.vector_store.add_documents(documents)

    def search(self, query: str, k: int = 4) -> List[Document]:
        if not self.vector_store:
            return []
        return self.vector_store.similarity_search(query, k=k)

    def answer_question(self, query: str) -> str:
        docs = self.search(query)
        if not docs:
            return "I don't have enough context to answer that question."
        
        context = "\n\n".join([doc.page_content for doc in docs])
        
        prompt = f"""
        Answer the question based only on the following context:
        
        {context}
        
        Question: {query}
        
        Answer:
        """
        
        response = self.client.models.generate_content(
            model="models/gemini-2.0-flash",
            contents=prompt
        )
        
        return response.text
