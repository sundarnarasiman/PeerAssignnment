import os
from pathlib import Path
from typing import List, Dict
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

class FileHandler:
    """Handles file operations for code analysis"""
    
    def __init__(self, base_path: str):
        self.base_path = Path(base_path)
        self.config = Config()
    
    def scan_project(self) -> Dict[str, List[Path]]:
        """Scan project directory and categorize files"""
        categorized_files = {
            'java_files': [],
            'config_files': [],
            'frontend_files': [],
            'sql_files': [],
            'other_files': []
        }
        
        for root, dirs, files in os.walk(self.base_path):
            # Remove excluded directories
            dirs[:] = [d for d in dirs if d not in self.config.EXCLUDE_DIRS]
            
            for file in files:
                file_path = Path(root) / file
                extension = file_path.suffix.lower()
                
                if extension in self.config.JAVA_EXTENSIONS:
                    categorized_files['java_files'].append(file_path)
                elif extension in self.config.CONFIG_EXTENSIONS:
                    categorized_files['config_files'].append(file_path)
                elif extension in self.config.FRONTEND_EXTENSIONS:
                    categorized_files['frontend_files'].append(file_path)
                elif extension in self.config.SQL_EXTENSIONS:
                    categorized_files['sql_files'].append(file_path)
                elif file in ['README.md', 'pom.xml', 'mvnw']:
                    categorized_files['other_files'].append(file_path)
        
        return categorized_files
    
    def read_file_content(self, file_path: Path) -> str:
        """Read and return file content"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {str(e)}"
    
    def get_relative_path(self, file_path: Path) -> str:
        """Get relative path from base path"""
        try:
            return str(file_path.relative_to(self.base_path))
        except ValueError:
            return str(file_path)
