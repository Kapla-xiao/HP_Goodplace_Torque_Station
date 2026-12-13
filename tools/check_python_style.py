"""检查 Python 语法、单文件类数量，并可列出需要人工复核的单引用函数。"""
import argparse
import ast
from collections import Counter
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--audit-functions", action="store_true")
    args = parser.parse_args()
    ignored = {".git", ".venv", "venv", "env", "__pycache__", "build", "dist", "deployment"}
    parsed = []
    references = Counter()
    errors = []
    for path in sorted(args.root.rglob("*.py")):
        relative = path.relative_to(args.root)
        if any(part in ignored for part in relative.parts):
            continue
        try:
            source = path.read_text(encoding="utf-8-sig")
            tree = ast.parse(source, filename=str(relative))
            compile(tree, str(relative), "exec")
        except (SyntaxError, UnicodeError) as exc:
            errors.append(f"{relative}: {exc}")
            continue
        classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
        if len(classes) > 1:
            names = ", ".join(f"{node.name}@{node.lineno}" for node in classes)
            errors.append(f"{relative}: {len(classes)} classes: {names}")
        if relative.parts[0] == "QThread" and relative.name != "__init__.py":
            threads = [
                node for node in tree.body if isinstance(node, ast.ClassDef)
                and any((isinstance(base, ast.Name) and base.id == "QThread")
                        or (isinstance(base, ast.Attribute) and base.attr == "QThread")
                        for base in node.bases)
            ]
            if (len(classes) != 1 or len(threads) != 1
                    or threads[0].name != relative.stem or not relative.stem.endswith("_Thread")):
                errors.append(f"{relative}: QThread must contain one matching XXX_Thread(QThread) class")
        parsed.append((relative, tree))
        if args.audit_functions:
            for node in ast.walk(tree):
                if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                    references[node.id] += 1
                elif isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Load):
                    references[node.attr] += 1
                elif isinstance(node, ast.ImportFrom):
                    # An imported API also has a use outside its defining module.
                    references.update(alias.name for alias in node.names)
    for error in errors:
        print(error)
    print(f"Checked {len(parsed)} Python files; {len(errors)} errors.")
    if args.audit_functions:
        print("Single-reference functions for manual review (callbacks and framework APIs may be required):")
        for relative, tree in parsed:
            if relative.name in {"XXY_UI.py", "resources_rc.py"}:
                continue
            for node in ast.walk(tree):
                if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                if node.name.startswith(("__", "test_")) or node.name in {
                    "main", "run", "setUp", "tearDown", "setUpClass", "tearDownClass", "setupUi", "retranslateUi",
                }:
                    continue
                if references[node.name] == 1:
                    print(f"{relative}:{node.lineno}: {node.name}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
