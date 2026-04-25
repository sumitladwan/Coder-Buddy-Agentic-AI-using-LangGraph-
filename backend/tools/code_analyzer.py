import ast
from typing import List, Dict, Any
import re


class CodeAnalyzer:
    """Analyzes Python code for complexity and correctness"""

    @staticmethod
    def analyze_code(code: str) -> Dict[str, Any]:
        """
        Analyze Python code and return metrics
        
        Args:
            code: Python code to analyze
            
        Returns:
            Dictionary with analysis metrics
        """
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            return {
                "valid": False,
                "error": f"Syntax error: {str(e)}",
                "functions": [],
                "classes": [],
                "complexity_estimate": 0
            }

        analysis = {
            "valid": True,
            "error": None,
            "functions": CodeAnalyzer._extract_functions(tree),
            "classes": CodeAnalyzer._extract_classes(tree),
            "imports": CodeAnalyzer._extract_imports(tree),
            "complexity_estimate": CodeAnalyzer._estimate_complexity(tree),
            "lines_of_code": len(code.split('\n'))
        }

        return analysis

    @staticmethod
    def _extract_functions(tree: ast.AST) -> List[Dict[str, Any]]:
        """Extract function definitions from AST"""
        functions = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append({
                    "name": node.name,
                    "args": [arg.arg for arg in node.args.args],
                    "lineno": node.lineno
                })
        return functions

    @staticmethod
    def _extract_classes(tree: ast.AST) -> List[Dict[str, Any]]:
        """Extract class definitions from AST"""
        classes = []
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                classes.append({
                    "name": node.name,
                    "methods": [m.name for m in node.body if isinstance(m, ast.FunctionDef)],
                    "lineno": node.lineno
                })
        return classes

    @staticmethod
    def _extract_imports(tree: ast.AST) -> List[str]:
        """Extract import statements from AST"""
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                imports.append(f"from {node.module}")
        return imports

    @staticmethod
    def _estimate_complexity(tree: ast.AST) -> int:
        """Estimate cyclomatic complexity"""
        complexity = 1
        for node in ast.walk(tree):
            if isinstance(node, (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.With)):
                complexity += 1
            elif isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1
        return complexity

    @staticmethod
    def suggest_improvements(code: str) -> List[str]:
        """Suggest code improvements"""
        suggestions = []
        
        lines = code.split('\n')
        
        # Check for long lines
        for i, line in enumerate(lines, 1):
            if len(line) > 100:
                suggestions.append(f"Line {i}: Consider breaking long lines (length: {len(line)})")
        
        # Check for multiple blank lines
        blank_count = 0
        for i, line in enumerate(lines, 1):
            if not line.strip():
                blank_count += 1
                if blank_count > 2:
                    suggestions.append(f"Line {i}: Too many consecutive blank lines")
            else:
                blank_count = 0
        
        # Check for missing docstrings
        try:
            tree = ast.parse(code)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                    if not ast.get_docstring(node):
                        suggestions.append(f"Add docstring to {node.name}")
        except:
            pass
        
        return suggestions
