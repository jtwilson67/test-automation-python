import ast
import inspect
from pathlib import Path

def scan_file(filepath: Path) -> list[dict]:
    source = filepath.read_text(encoding="utf-8")
    tree = ast.parse(source)
    functions = []
    
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            func_source = ast.get_source_segment(source, node)
            functions.append({
                "name": node.name,
                "lineno": node.lineno,
                "args": [a.arg for a in node.args.args],
                "annotations": {a.arg: ast.unparse(a.annotation) 
                               for a in node.args.args if a.annotation},
                "docstring": ast.get_docstring(node),
                "source": func_source,
            })
    return functions

def scan_project(root: Path) -> dict[str, list]:
    results = {}
    for py_file in root.rglob("*.py"):
        # Skip virtual envs, tests, cache
        if any(p in py_file.parts for p in ("venv", ".venv", "__pycache__", "tests")):
            continue
        results[str(py_file)] = scan_file(py_file)
    return results