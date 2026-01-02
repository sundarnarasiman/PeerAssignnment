import re
from pathlib import Path
from typing import Dict, List

class CodeParser:
    """Parse and extract meaningful information from code files"""
    
    @staticmethod
    def extract_java_metadata(content: str, file_path: Path) -> Dict:
        """Extract metadata from Java files"""
        metadata = {
            'file_name': file_path.name,
            'package': None,
            'imports': [],
            'class_name': None,
            'annotations': [],
            'methods': [],
            'is_controller': False,
            'is_service': False,
            'is_repository': False,
            'is_entity': False,
            'is_config': False
        }
        
        # Extract package
        package_match = re.search(r'package\s+([\w.]+);', content)
        if package_match:
            metadata['package'] = package_match.group(1)
        
        # Extract imports
        imports = re.findall(r'import\s+([\w.]+);', content)
        metadata['imports'] = imports
        
        # Extract class name
        class_match = re.search(r'(?:public\s+)?class\s+(\w+)', content)
        if class_match:
            metadata['class_name'] = class_match.group(1)
        
        # Extract annotations
        annotations = re.findall(r'@(\w+)', content)
        metadata['annotations'] = list(set(annotations))
        
        # Determine type
        metadata['is_controller'] = '@Controller' in content or '@RestController' in content
        metadata['is_service'] = '@Service' in content
        metadata['is_repository'] = '@Repository' in content
        metadata['is_entity'] = '@Entity' in content
        metadata['is_config'] = '@Configuration' in content
        
        # Extract method signatures
        method_matches = re.findall(
            r'(?:public|private|protected)\s+(?:static\s+)?(?:\w+(?:<[\w,\s]+>)?)\s+(\w+)\s*\([^)]*\)',
            content
        )
        metadata['methods'] = method_matches
        
        return metadata
    
    @staticmethod
    def extract_dependencies_from_pom(content: str) -> List[Dict]:
        """Extract dependencies from pom.xml"""
        dependencies = []
        
        # Find all dependency blocks
        dep_pattern = r'<dependency>.*?</dependency>'
        dep_matches = re.findall(dep_pattern, content, re.DOTALL)
        
        for dep in dep_matches:
            group_id = re.search(r'<groupId>(.*?)</groupId>', dep)
            artifact_id = re.search(r'<artifactId>(.*?)</artifactId>', dep)
            version = re.search(r'<version>(.*?)</version>', dep)
            
            if group_id and artifact_id:
                dependencies.append({
                    'groupId': group_id.group(1),
                    'artifactId': artifact_id.group(1),
                    'version': version.group(1) if version else 'managed'
                })
        
        return dependencies
    
    @staticmethod
    def analyze_html_template(content: str) -> Dict:
        """Analyze Thymeleaf template"""
        metadata = {
            'has_thymeleaf': 'th:' in content,
            'forms': len(re.findall(r'<form', content)),
            'thymeleaf_expressions': len(re.findall(r'\$\{.*?\}', content)),
            'fragments': re.findall(r'th:fragment="(.*?)"', content),
            'includes': re.findall(r'th:include="(.*?)"', content)
        }
        return metadata
