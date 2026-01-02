import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "./chroma_db")
    SOURCE_PROJECT_PATH = os.getenv("SOURCE_PROJECT_PATH", "../")
    OUTPUT_REPORT_PATH = os.getenv("OUTPUT_REPORT_PATH", "./reports")
    OLLAMA_MODEL = "qwen2.5-coder:7b"
    
    # File extensions to analyze
    JAVA_EXTENSIONS = [".java"]
    CONFIG_EXTENSIONS = [".xml", ".properties", ".yml", ".yaml"]
    FRONTEND_EXTENSIONS = [".html", ".css", ".js"]
    SQL_EXTENSIONS = [".sql"]
    
    # Directories to exclude
    EXCLUDE_DIRS = ["target", "node_modules", ".git", ".idea", "__pycache__", "ai-code-analyzer"]
