import ast
from typing import List, Dict, Any


class ASTCodeAnalyzer:
    """Scans Python code using the built-in AST module to find code smells."""

    def __init__(self, file_path: str):
        """Initialize the analyzer with the target file path."""
        self.file_path = file_path

    def analyze(self) -> List[Dict[str, Any]]:
        """Parses the Python file and returns a list of detected issues."""
        with open(self.file_path, "r", encoding="utf-8") as f:
            code = f.read()

        try:
            tree = ast.parse(code, filename=self.file_path)
        except SyntaxError as e:
            return [{
                "issue_type": "SyntaxError",
                "line_number": e.lineno or 1,
                "message": f"Syntax error: {e.msg}"
            }]

        issues = []

        for node in ast.walk(tree):
            # Check for missing docstrings in functions
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if not ast.get_docstring(node):
                    issues.append({
                        "issue_type": "MissingDocstring",
                        "line_number": node.lineno,
                        "message": f"Function '{node.name}' is missing a docstring."
                    })

            # Check for broad or bare except blocks
            elif isinstance(node, ast.ExceptHandler):
                if node.type is None:
                    issues.append({
                        "issue_type": "BareExcept",
                        "line_number": node.lineno,
                        "message": "Bare 'except:' clause detected."
                    })
                elif isinstance(node.type, ast.Name) and node.type.id in ("Exception", "BaseException"):
                    issues.append({
                        "issue_type": "BroadExcept",
                        "line_number": node.lineno,
                        "message": f"Broad exception catch 'except {node.type.id}:' detected."
                    })

        return issues