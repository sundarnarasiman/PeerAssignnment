from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from typing import List
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config
import shutil

class ChromaDBManager:
    """Manage Chroma vector database for code embeddings"""
    
    def __init__(self):
        self.config = Config()
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=2000,
            chunk_overlap=200,
            length_function=len
        )
        self.vectorstore = None
    
    def initialize_db(self, reset: bool = False):
        """Initialize or reset the vector database"""
        if reset and os.path.exists(self.config.CHROMA_DB_PATH):
            shutil.rmtree(self.config.CHROMA_DB_PATH)
        
        self.vectorstore = Chroma(
            persist_directory=self.config.CHROMA_DB_PATH,
            embedding_function=self.embeddings
        )
    
    def add_documents(self, documents: List[Document]):
        """Add documents to vector store"""
        if not self.vectorstore:
            self.initialize_db()
        
        # Split documents into chunks
        split_docs = self.text_splitter.split_documents(documents)
        
        # Add to vectorstore
        self.vectorstore.add_documents(split_docs)
        self.vectorstore.persist()
    
    def similarity_search(self, query: str, k: int = 5) -> List[Document]:
        """Search for similar documents"""
        if not self.vectorstore:
            return []
        
        return self.vectorstore.similarity_search(query, k=k)
    
    def get_retriever(self, k: int = 5):
        """Get retriever for chain"""
        if not self.vectorstore:
            self.initialize_db()
        
        return self.vectorstore.as_retriever(search_kwargs={"k": k})
