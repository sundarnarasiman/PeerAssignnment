from langchain_ollama import ChatOllama
from langchain_core.documents import Document
from typing import List, Dict
import json
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config
from utils.file_handler import FileHandler
from utils.code_parser import CodeParser
from vectorstore.chroma_db import ChromaDBManager

class CodeAnalyzer:
    """Main agent for analyzing Spring Boot code"""
    
    def __init__(self):
        self.config = Config()
        self.llm = ChatOllama(
            model=self.config.OLLAMA_MODEL,
            base_url=self.config.OLLAMA_BASE_URL,
            num_ctx=4096,
            temperature=0.1
        )
        self.file_handler = FileHandler(self.config.SOURCE_PROJECT_PATH)
        self.code_parser = CodeParser()
        self.vector_db = ChromaDBManager()
        self.analysis_results = {}
    
    def analyze_project(self) -> Dict:
        """Main analysis workflow"""
        print("🔍 Starting project analysis...")
        
        # Step 1: Scan project files
        print("📁 Scanning project files...")
        categorized_files = self.file_handler.scan_project()
        self.analysis_results['file_structure'] = categorized_files
        
        # Step 2: Process and embed code files
        print("📝 Processing code files...")
        documents = self._create_documents(categorized_files)
        
        print("🗄️  Building vector database...")
        self.vector_db.initialize_db(reset=True)
        self.vector_db.add_documents(documents)
        
        # Step 3: Analyze Java files
        print("☕ Analyzing Java code structure...")
        java_analysis = self._analyze_java_files(categorized_files['java_files'])
        self.analysis_results['java_analysis'] = java_analysis
        
        # Step 4: Analyze dependencies
        print("📦 Analyzing dependencies...")
        dependencies = self._analyze_dependencies(categorized_files['config_files'])
        self.analysis_results['dependencies'] = dependencies
        
        # Step 5: Analyze frontend
        print("🎨 Analyzing frontend templates...")
        frontend_analysis = self._analyze_frontend(categorized_files['frontend_files'])
        self.analysis_results['frontend_analysis'] = frontend_analysis
        
        # Step 6: Analyze database schema
        print("🗃️  Analyzing database schema...")
        db_analysis = self._analyze_database(categorized_files['sql_files'])
        self.analysis_results['database_analysis'] = db_analysis
        
        print("✅ Analysis complete!")
        return self.analysis_results
    
    def _create_documents(self, categorized_files: Dict) -> List[Document]:
        """Create Document objects for vector store"""
        documents = []
        
        for category, files in categorized_files.items():
            for file_path in files:
                content = self.file_handler.read_file_content(file_path)
                relative_path = self.file_handler.get_relative_path(file_path)
                
                doc = Document(
                    page_content=content,
                    metadata={
                        'file_path': relative_path,
                        'category': category,
                        'file_name': file_path.name
                    }
                )
                documents.append(doc)
        
        return documents
    
    def _analyze_java_files(self, java_files: List) -> Dict:
        """Analyze Java source files"""
        analysis = {
            'controllers': [],
            'services': [],
            'repositories': [],
            'entities': [],
            'configurations': [],
            'other': []
        }
        
        for file_path in java_files:
            content = self.file_handler.read_file_content(file_path)
            metadata = self.code_parser.extract_java_metadata(content, file_path)
            
            file_info = {
                'path': self.file_handler.get_relative_path(file_path),
                'metadata': metadata
            }
            
            if metadata['is_controller']:
                analysis['controllers'].append(file_info)
            elif metadata['is_service']:
                analysis['services'].append(file_info)
            elif metadata['is_repository']:
                analysis['repositories'].append(file_info)
            elif metadata['is_entity']:
                analysis['entities'].append(file_info)
            elif metadata['is_config']:
                analysis['configurations'].append(file_info)
            else:
                analysis['other'].append(file_info)
        
        return analysis
    
    def _analyze_dependencies(self, config_files: List) -> Dict:
        """Analyze project dependencies"""
        dependencies = {}
        
        for file_path in config_files:
            if file_path.name == 'pom.xml':
                content = self.file_handler.read_file_content(file_path)
                dependencies['maven'] = self.code_parser.extract_dependencies_from_pom(content)
        
        return dependencies
    
    def _analyze_frontend(self, frontend_files: List) -> Dict:
        """Analyze frontend templates"""
        analysis = {
            'template_count': len([f for f in frontend_files if f.suffix == '.html']),
            'templates': []
        }
        
        for file_path in frontend_files:
            if file_path.suffix == '.html':
                content = self.file_handler.read_file_content(file_path)
                template_info = self.code_parser.analyze_html_template(content)
                template_info['path'] = self.file_handler.get_relative_path(file_path)
                analysis['templates'].append(template_info)
        
        return analysis
    
    def _analyze_database(self, sql_files: List) -> Dict:
        """Analyze database schema"""
        analysis = {
            'schema_files': [],
            'has_schema': len(sql_files) > 0
        }
        
        for file_path in sql_files:
            analysis['schema_files'].append(
                self.file_handler.get_relative_path(file_path)
            )
        
        return analysis
    
    def get_analysis_summary(self) -> str:
        """Get a formatted summary of the analysis"""
        if not self.analysis_results:
            return "No analysis results available"
        
        java_analysis = self.analysis_results.get('java_analysis', {})
        dependencies = self.analysis_results.get('dependencies', {})
        frontend = self.analysis_results.get('frontend_analysis', {})
        
        summary = f"""
## Project Analysis Summary

### Java Components
- Controllers: {len(java_analysis.get('controllers', []))}
- Services: {len(java_analysis.get('services', []))}
- Repositories: {len(java_analysis.get('repositories', []))}
- Entities: {len(java_analysis.get('entities', []))}
- Configurations: {len(java_analysis.get('configurations', []))}

### Dependencies
- Total Maven Dependencies: {len(dependencies.get('maven', []))}

### Frontend
- Template Files: {frontend.get('template_count', 0)}
- Thymeleaf Templates: {sum(1 for t in frontend.get('templates', []) if t.get('has_thymeleaf'))}

### Database
- Schema Files: {len(self.analysis_results.get('database_analysis', {}).get('schema_files', []))}
"""
        return summary
