#!/usr/bin/env python3
"""Map where a symbol is defined and referenced across a Python repo."""
import ast
import sys
from pathlib import Path


def scan_repo(root: Path, symbol: str):
    hits = []
    for path in root.rglob("*.py"):
        if any(part.startswith(".") or part == "__pycache__" for part in path.parts):
            continue
        try:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=str(path))
        except Exception:
            continue

        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.name == symbol:
                hits.append(("DEF", str(path), node.lineno))
            elif isinstance(node, ast.Name) and node.id == symbol:
                hits.append(("REF", str(path), node.lineno))
            elif isinstance(node, ast.Attribute) and node.attr == symbol:
                hits.append(("ATTR", str(path), node.lineno))
            elif isinstance(node, ast.ImportFrom):
                for alias in node.names:
                    if alias.name == symbol or alias.asname == symbol:
                        hits.append(("IMPORT", str(path), node.lineno))
    return sorted(set(hits), key=lambda x: (x[1], x[2], x[0]))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: blast_radius.py <repo_path> <symbol_name>")
        sys.exit(1)
    results = scan_repo(Path(sys.argv[1]), sys.argv[2])
    if not results:
        print(f"No references found for '{sys.argv[2]}'.")
    for kind, file_path, line in results:
        print(f"{kind:<6} {file_path}:{line}")
