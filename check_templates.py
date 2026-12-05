import re
from pathlib import Path

root = Path("templates")
missing = []

# 1) Templates referenced inside other templates
for f in root.rglob("*.html"):
    text = f.read_text(encoding="utf-8")
    for m in re.finditer(r"{%\s*(?:include|extends|import|from)\s+['\"]([^'\"]+)['\"]", text):
        if not (root / m.group(1)).is_file():
            missing.append(f"{f.as_posix()} -> {m.group(1)}")

# 2) Templates referenced from Python files
for py in Path(".").glob("*.py"):
    text = py.read_text(encoding="utf-8")
    for m in re.finditer(r"render_template\(\s*['\"]([^'\"]+)['\"]", text):
        if not (root / m.group(1)).is_file():
            missing.append(f"{py.name} -> {m.group(1)}")

print("\n".join(missing) if missing else "All templates found.")