"""Compile the Designer file without retranslating runtime recipe rows."""
import ast
from operator import attrgetter
from pathlib import Path
import subprocess

import PySide6
from PySide6.scripts.pyside_tool import ui_tool_binary


def main():
    root = Path(__file__).resolve().parent.parent
    executable = Path(PySide6.__file__).resolve().parent / ui_tool_binary("uic")
    result = subprocess.run(
        [str(executable), "-g", "python", str(root / "GUI_Files" / "XXY_UI.ui")],
        check=True, capture_output=True, encoding="utf-8",
    )
    source = result.stdout
    lines = source.splitlines(keepends=True)
    tree = ast.parse(source)
    removed = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef) or node.name != "retranslateUi":
            continue
        row_items = set()
        for statement in node.body:
            if isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Call):
                call = statement.value.func
                if (isinstance(call, ast.Attribute) and call.attr in ("item", "verticalHeaderItem")
                        and isinstance(call.value, ast.Attribute)
                        and call.value.attr.startswith("Recipe_Table_")):
                    row_items.add(statement.targets[0].id)
                    removed.append(statement)
            elif isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call):
                call = statement.value.func
                if (isinstance(call, ast.Attribute) and isinstance(call.value, ast.Name)
                        and call.value.id in row_items):
                    removed.append(statement)
    for statement in sorted(removed, key=attrgetter("lineno"), reverse=True):
        del lines[statement.lineno - 1:statement.end_lineno]
    source = "".join(lines)
    compile(source, "XXY_UI.py", "exec")
    (root / "GUI_Files" / "XXY_UI.py").write_text(source, encoding="utf-8")
    print("Compiled XXY_UI.py; runtime recipe rows are excluded from retranslation.")


if __name__ == "__main__":
    main()
