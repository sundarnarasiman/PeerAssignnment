from langchain_ollama import ChatOllama
from typing import Dict
import json
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config
from prompts.analysis_prompts import (
    ARCHITECTURE_ANALYSIS_PROMPT,
    MIGRATION_STRATEGY_PROMPT,
    DATABASE_MIGRATION_PROMPT,
    SECURITY_MIGRATION_PROMPT,
    FINAL_REPORT_PROMPT
)

class ReportGenerator:
    """Generate migration reports using Ollama (Local LLM)"""
    
    def __init__(self, analysis_results: Dict):
        self.config = Config()
        self.llm = ChatOllama(
            model=self.config.OLLAMA_MODEL,
            base_url=self.config.OLLAMA_BASE_URL,
            num_ctx=8192,
            temperature=0.3
        )
        self.analysis_results = analysis_results
        self.report_sections = {}
    
    def generate_full_report(self) -> str:
        """Generate complete migration report"""
        print("📊 Generating architecture analysis...")
        self.report_sections['architecture'] = self._generate_architecture_analysis()
        
        print("🗺️  Generating migration strategy...")
        self.report_sections['migration_strategy'] = self._generate_migration_strategy()
        
        print("🗄️  Generating database migration guide...")
        self.report_sections['database'] = self._generate_database_recommendations()
        
        print("🔒 Generating security migration guide...")
        self.report_sections['security'] = self._generate_security_recommendations()
        
        print("📝 Generating final report...")
        final_report = self._generate_final_report()
        
        return final_report
    
    def _generate_architecture_analysis(self) -> str:
        """Analyze current architecture"""
        java_analysis = self.analysis_results.get('java_analysis', {})
        dependencies = self.analysis_results.get('dependencies', {})
        
        # Prepare structured data
        project_structure = json.dumps({
            'controllers': len(java_analysis.get('controllers', [])),
            'services': len(java_analysis.get('services', [])),
            'repositories': len(java_analysis.get('repositories', [])),
            'entities': len(java_analysis.get('entities', [])),
            'configurations': len(java_analysis.get('configurations', []))
        }, indent=2)
        
        dependencies_str = json.dumps(dependencies.get('maven', [])[:10], indent=2)
        
        java_files_summary = self._summarize_java_files(java_analysis)
        
        chain = ARCHITECTURE_ANALYSIS_PROMPT | self.llm
        result = chain.invoke({
            "project_structure": project_structure,
            "dependencies": dependencies_str,
            "java_files_summary": java_files_summary
        })
        
        return result.content
    
    def _generate_migration_strategy(self) -> str:
        """Generate migration strategy"""
        tech_stack_mapping = """
Spring Boot → Express.js or Nest.js
Spring Data JPA → TypeORM or Sequelize or Prisma
Thymeleaf → EJS, Handlebars, or React/Vue
Spring Security → Passport.js + JWT
Maven → npm/yarn
JUnit → Jest or Mocha
MySQL → MySQL (same) with different driver
"""
        
        chain = MIGRATION_STRATEGY_PROMPT | self.llm
        result = chain.invoke({
            "architecture_analysis": self.report_sections.get('architecture', 'N/A'),
            "tech_stack_mapping": tech_stack_mapping
        })
        
        return result.content
    
    def _generate_database_recommendations(self) -> str:
        """Generate database migration recommendations"""
        java_analysis = self.analysis_results.get('java_analysis', {})
        db_analysis = self.analysis_results.get('database_analysis', {})
        
        entities_info = json.dumps([
            {
                'path': e['path'],
                'class': e['metadata']['class_name']
            }
            for e in java_analysis.get('entities', [])
        ], indent=2)
        
        repositories_info = json.dumps([
            {
                'path': r['path'],
                'class': r['metadata']['class_name']
            }
            for r in java_analysis.get('repositories', [])
        ], indent=2)
        
        schema_info = json.dumps(db_analysis, indent=2)
        
        chain = DATABASE_MIGRATION_PROMPT | self.llm
        result = chain.invoke({
            "schema_info": schema_info,
            "jpa_entities": entities_info,
            "repositories": repositories_info
        })
        
        return result.content
    
    def _generate_security_recommendations(self) -> str:
        """Generate security migration recommendations"""
        java_analysis = self.analysis_results.get('java_analysis', {})
        
        security_configs = [
            c['path'] for c in java_analysis.get('configurations', [])
            if 'security' in c['path'].lower() or 'WebSecurityConfig' in str(c['metadata'].get('class_name', ''))
        ]
        
        spring_security_config = f"Security configuration files found: {json.dumps(security_configs, indent=2)}"
        authentication_code = "Custom UserDetailsService implementation with BCrypt password encoding"
        
        chain = SECURITY_MIGRATION_PROMPT | self.llm
        result = chain.invoke({
            "spring_security_config": spring_security_config,
            "authentication_code": authentication_code
        })
        
        return result.content
    
    def _generate_final_report(self) -> str:
        """Generate final comprehensive report"""
        code_mappings_summary = self._generate_code_mappings_summary()
        
        chain = FINAL_REPORT_PROMPT | self.llm
        result = chain.invoke({
            "architecture_analysis": self.report_sections.get('architecture', 'N/A'),
            "migration_strategy": self.report_sections.get('migration_strategy', 'N/A'),
            "code_mappings_summary": code_mappings_summary,
            "database_recommendations": self.report_sections.get('database', 'N/A'),
            "security_recommendations": self.report_sections.get('security', 'N/A')
        })
        
        return result.content
    
    def _summarize_java_files(self, java_analysis: Dict) -> str:
        """Summarize Java files for analysis"""
        summary_parts = []
        
        for category in ['controllers', 'services', 'repositories', 'entities']:
            files = java_analysis.get(category, [])
            if files:
                summary_parts.append(f"\n{category.upper()}:")
                for file_info in files[:5]:  # Limit to first 5
                    summary_parts.append(f"  - {file_info['metadata']['class_name']} ({file_info['path']})")
        
        return '\n'.join(summary_parts)
    
    def _generate_code_mappings_summary(self) -> str:
        """Generate summary of code mapping recommendations"""
        java_analysis = self.analysis_results.get('java_analysis', {})
        
        summary = f"""
### Controllers ({len(java_analysis.get('controllers', []))})
Migration complexity: Medium
Approach: Convert @Controller/@RestController to Express routes or NestJS controllers

### Services ({len(java_analysis.get('services', []))})
Migration complexity: Low-Medium
Approach: Direct conversion to service classes with dependency injection

### Repositories ({len(java_analysis.get('repositories', []))})
Migration complexity: Medium-High
Approach: Convert JPA repositories to TypeORM/Sequelize repositories

### Entities ({len(java_analysis.get('entities', []))})
Migration complexity: Medium
Approach: Convert JPA entities to ORM models with decorators
"""
        return summary
    
    def save_report(self, report: str, filename: str = None):
        """Save report to file"""
        os.makedirs(self.config.OUTPUT_REPORT_PATH, exist_ok=True)
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"migration_report_{timestamp}.md"
        
        filepath = os.path.join(self.config.OUTPUT_REPORT_PATH, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"📄 Report saved to: {filepath}")
        return filepath
