"""
Migration Agent Module
Uses Ollama LLM to convert Java code to TypeScript/Node.js
"""

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from config import Config
import json
from typing import Dict, Optional


class MigrationAgent:
    """Agent that converts Java code to TypeScript using LLM"""
    
    def __init__(self):
        self.config = Config()
        self.llm = ChatOllama(
            model="qwen2.5-coder:7b",
            base_url=self.config.OLLAMA_BASE_URL,
            temperature=0.1,  # Low temperature for consistent code generation
        )
    
    def migrate_controller(self, java_code: str, file_name: str) -> Dict:
        """Migrate a Java Spring Boot controller to TypeScript/Node.js"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert Java to TypeScript migration specialist. 
Convert the provided Spring Boot controller to a NestJS controller in TypeScript.

Requirements:
1. Use NestJS decorators (@Controller, @Get, @Post, etc.)
2. Use proper TypeScript types and interfaces
3. Convert Spring annotations to NestJS equivalents:
   - @RestController/@Controller → @Controller()
   - @RequestMapping → @Controller('path')
   - @GetMapping → @Get()
   - @PostMapping → @Post()
   - @PathVariable → @Param()
   - @RequestBody → @Body()
   - @Autowired → constructor injection
4. Maintain the same business logic
5. Add proper error handling with try-catch
6. Include DTOs as TypeScript interfaces

Return ONLY valid TypeScript code, no explanations."""),
            ("user", "File: {file_name}\n\nJava Code:\n{java_code}")
        ])
        
        chain = prompt | self.llm
        response = chain.invoke({
            "file_name": file_name,
            "java_code": java_code
        })
        
        typescript_code = self._extract_code(response.content)
        
        return {
            'original_file': file_name,
            'component_type': 'controller',
            'typescript_code': typescript_code,
            'target_file': self._generate_target_filename(file_name, 'controller')
        }
    
    def migrate_service(self, java_code: str, file_name: str) -> Dict:
        """Migrate a Java Spring service to TypeScript/Node.js service"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert Java to TypeScript migration specialist.
Convert the provided Spring Boot service to a NestJS service in TypeScript.

Requirements:
1. Use @Injectable() decorator
2. Use proper TypeScript types and interfaces
3. Convert Spring annotations:
   - @Service → @Injectable()
   - @Autowired → constructor injection
4. Maintain the same business logic
5. Use async/await for database operations
6. Add proper error handling
7. Include return types for all methods

Return ONLY valid TypeScript code, no explanations."""),
            ("user", "File: {file_name}\n\nJava Code:\n{java_code}")
        ])
        
        chain = prompt | self.llm
        response = chain.invoke({
            "file_name": file_name,
            "java_code": java_code
        })
        
        typescript_code = self._extract_code(response.content)
        
        return {
            'original_file': file_name,
            'component_type': 'service',
            'typescript_code': typescript_code,
            'target_file': self._generate_target_filename(file_name, 'service')
        }
    
    def migrate_repository(self, java_code: str, file_name: str) -> Dict:
        """Migrate a Java Spring repository to Prisma/TypeORM"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert Java to TypeScript migration specialist.
Convert the provided Spring Data JPA repository to a TypeScript repository using TypeORM.

Requirements:
1. Use @Injectable() decorator
2. Use TypeORM Repository pattern
3. Convert JPA methods to TypeORM equivalents:
   - findAll() → find()
   - findById() → findOne()
   - save() → save()
   - deleteById() → delete()
4. Use proper TypeScript types
5. Include entity interfaces
6. Add error handling

Return ONLY valid TypeScript code, no explanations."""),
            ("user", "File: {file_name}\n\nJava Code:\n{java_code}")
        ])
        
        chain = prompt | self.llm
        response = chain.invoke({
            "file_name": file_name,
            "java_code": java_code
        })
        
        typescript_code = self._extract_code(response.content)
        
        return {
            'original_file': file_name,
            'component_type': 'repository',
            'typescript_code': typescript_code,
            'target_file': self._generate_target_filename(file_name, 'repository')
        }
    
    def generate_dto(self, java_code: str, class_name: str) -> Optional[str]:
        """Generate TypeScript DTO from Java entity/DTO"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """Convert the Java class to a TypeScript interface/DTO.

Requirements:
1. Create TypeScript interfaces
2. Convert Java types to TypeScript types:
   - String → string
   - Integer/int → number
   - Long/long → number
   - Boolean/boolean → boolean
   - Date → Date
   - List<T> → T[]
3. Add proper JSDoc comments
4. Include validation decorators if needed (class-validator)

Return ONLY valid TypeScript code, no explanations."""),
            ("user", "Class: {class_name}\n\nJava Code:\n{java_code}")
        ])
        
        chain = prompt | self.llm
        response = chain.invoke({
            "class_name": class_name,
            "java_code": java_code
        })
        
        return self._extract_code(response.content)
    
    def _extract_code(self, response: str) -> str:
        """Extract code from LLM response, removing markdown formatting"""
        # Remove markdown code blocks
        code = response.strip()
        
        # Remove ```typescript or ```ts or ``` from start
        if code.startswith('```'):
            lines = code.split('\n')
            # Remove first line if it's a code fence
            if lines[0].startswith('```'):
                lines = lines[1:]
            # Remove last line if it's a code fence
            if lines and lines[-1].strip() == '```':
                lines = lines[:-1]
            code = '\n'.join(lines)
        
        return code.strip()
    
    def _generate_target_filename(self, java_filename: str, component_type: str) -> str:
        """Generate appropriate TypeScript filename"""
        # Remove .java extension
        base_name = java_filename.replace('.java', '')
        
        # Convert from PascalCase to kebab-case
        import re
        kebab_case = re.sub(r'(?<!^)(?=[A-Z])', '-', base_name).lower()
        
        return f"{kebab_case}.{component_type}.ts"
