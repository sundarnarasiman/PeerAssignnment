"""
Complexity Analyzer Module
Analyzes Java code complexity to identify low-complexity components suitable for migration
"""

import re
from typing import Dict, List, Tuple
from pathlib import Path


class ComplexityAnalyzer:
    """Analyzes code complexity using various metrics"""
    
    # Complexity scoring weights
    WEIGHTS = {
        'lines_of_code': 0.3,
        'method_count': 0.2,
        'dependency_count': 0.2,
        'cyclomatic_complexity': 0.3
    }
    
    # Thresholds for complexity classification
    LOW_COMPLEXITY_THRESHOLD = 30
    MEDIUM_COMPLEXITY_THRESHOLD = 60
    
    def __init__(self):
        pass
    
    def analyze_file(self, file_path: str) -> Dict:
        """Analyze a single Java file and return complexity metrics"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return {
                'file_path': file_path,
                'file_name': Path(file_path).name,
                'lines_of_code': self._count_lines_of_code(content),
                'method_count': self._count_methods(content),
                'dependency_count': self._count_dependencies(content),
                'cyclomatic_complexity': self._calculate_cyclomatic_complexity(content),
                'complexity_score': self._calculate_overall_complexity(content),
                'component_type': self._detect_component_type(file_path, content),
                'raw_content': content
            }
        except Exception as e:
            print(f"Error analyzing {file_path}: {e}")
            return None
    
    def _count_lines_of_code(self, content: str) -> int:
        """Count non-comment, non-blank lines of code"""
        lines = content.split('\n')
        code_lines = 0
        in_block_comment = False
        
        for line in lines:
            stripped = line.strip()
            
            # Check for block comment start/end
            if '/*' in stripped:
                in_block_comment = True
            if '*/' in stripped:
                in_block_comment = False
                continue
            
            # Skip empty lines, single-line comments, and lines inside block comments
            if not stripped or stripped.startswith('//') or in_block_comment:
                continue
            
            code_lines += 1
        
        return code_lines
    
    def _count_methods(self, content: str) -> int:
        """Count the number of methods in the file"""
        # Match method declarations (public/private/protected ... methodName(...))
        method_pattern = r'(public|private|protected|static|\s)+[\w<>\[\]]+\s+\w+\s*\([^\)]*\)\s*\{'
        methods = re.findall(method_pattern, content)
        return len(methods)
    
    def _count_dependencies(self, content: str) -> int:
        """Count import statements and injected dependencies"""
        import_count = len(re.findall(r'import\s+[\w.]+;', content))
        autowired_count = len(re.findall(r'@Autowired', content, re.IGNORECASE))
        inject_count = len(re.findall(r'@Inject', content, re.IGNORECASE))
        
        return import_count + autowired_count + inject_count
    
    def _calculate_cyclomatic_complexity(self, content: str) -> int:
        """Calculate approximate cyclomatic complexity"""
        # Count decision points: if, for, while, case, catch, &&, ||, ?
        decision_points = 0
        
        decision_points += len(re.findall(r'\bif\s*\(', content))
        decision_points += len(re.findall(r'\bfor\s*\(', content))
        decision_points += len(re.findall(r'\bwhile\s*\(', content))
        decision_points += len(re.findall(r'\bcase\s+', content))
        decision_points += len(re.findall(r'\bcatch\s*\(', content))
        decision_points += len(re.findall(r'&&', content))
        decision_points += len(re.findall(r'\|\|', content))
        decision_points += len(re.findall(r'\?', content))
        
        # Base complexity is 1 per method
        method_count = self._count_methods(content)
        
        return method_count + decision_points
    
    def _calculate_overall_complexity(self, content: str) -> float:
        """Calculate weighted complexity score (0-100)"""
        loc = self._count_lines_of_code(content)
        methods = self._count_methods(content)
        deps = self._count_dependencies(content)
        cyclo = self._calculate_cyclomatic_complexity(content)
        
        # Normalize each metric to 0-100 scale
        loc_score = min((loc / 200) * 100, 100)
        method_score = min((methods / 10) * 100, 100)
        dep_score = min((deps / 20) * 100, 100)
        cyclo_score = min((cyclo / 30) * 100, 100)
        
        # Calculate weighted score
        overall_score = (
            loc_score * self.WEIGHTS['lines_of_code'] +
            method_score * self.WEIGHTS['method_count'] +
            dep_score * self.WEIGHTS['dependency_count'] +
            cyclo_score * self.WEIGHTS['cyclomatic_complexity']
        )
        
        return round(overall_score, 2)
    
    def _detect_component_type(self, file_path: str, content: str) -> str:
        """Detect if file is a Controller, Service, or Repository"""
        if '@Controller' in content or '@RestController' in content:
            return 'controller'
        elif '@Service' in content:
            return 'service'
        elif '@Repository' in content or 'Repository' in file_path:
            return 'repository'
        elif '@Entity' in content:
            return 'entity'
        else:
            return 'unknown'
    
    def classify_complexity(self, complexity_score: float) -> str:
        """Classify complexity as low, medium, or high"""
        if complexity_score < self.LOW_COMPLEXITY_THRESHOLD:
            return 'low'
        elif complexity_score < self.MEDIUM_COMPLEXITY_THRESHOLD:
            return 'medium'
        else:
            return 'high'
    
    def find_low_complexity_components(self, project_path: str) -> List[Dict]:
        """Find all low-complexity components in the project"""
        low_complexity_files = []
        
        # Find all Java files
        java_files = list(Path(project_path).rglob('*.java'))
        
        for java_file in java_files:
            # Skip test files
            if 'test' in str(java_file).lower():
                continue
            
            analysis = self.analyze_file(str(java_file))
            
            if analysis and analysis['component_type'] in ['controller', 'service', 'repository']:
                complexity_class = self.classify_complexity(analysis['complexity_score'])
                analysis['complexity_class'] = complexity_class
                
                if complexity_class == 'low':
                    low_complexity_files.append(analysis)
        
        # Sort by complexity score (lowest first)
        low_complexity_files.sort(key=lambda x: x['complexity_score'])
        
        return low_complexity_files
