"""Check one notebook helper without running the training or inference cells."""
from __future__ import annotations

import ast
import json
from pathlib import Path
import re

notebook = Path(__file__).parent / "notebooks" / 'Scaling_laws_lab.ipynb'
wanted = ['drop_empty']
for cell in json.loads(notebook.read_text(encoding="utf-8"))["cells"]:
    source = "".join(cell["source"])
    if cell["cell_type"] != "code" or not any("def " + n + "(" in source for n in wanted):
        continue
    source = "\n".join(line for line in source.splitlines() if not line.lstrip().startswith(("%", "!")))
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and node.name in wanted:
            exec(compile(ast.Module([node], []), notebook.name, "exec"))
            wanted.remove(node.name)
assert not wanted, wanted

class Rows(list):
    def filter(self, keep):
        return [row for row in self if keep(row)]

assert drop_empty(Rows([{"text": s} for s in (" ", None, "a")])) == [{"text": "a"}]
print("Passed")
