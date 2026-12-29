"""Read-only static checks for the starter kit. Requires Python 3 and Node.js."""
import ast
import json
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []
checked = {"links": 0, "json": 0, "python": 0, "javascript": 0}

def fail(path, detail):
    errors.append(f"{path.relative_to(ROOT)}: {detail}")

def check_link(source, link):
    parsed = urlsplit(link)
    if parsed.scheme or parsed.netloc or not parsed.path or link.startswith("/"):
        return
    target = (source.parent / unquote(parsed.path)).resolve()
    checked["links"] += 1
    if not target.is_relative_to(ROOT) or not target.exists():
        fail(source, f"missing or non-repository link: {link}")

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.script = None
        self.data = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("a", "link", "img", "script"):
            for key in ("href", "src"):
                if key in attrs:
                    check_link(self.path, attrs[key])
        if tag == "script":
            self.script = attrs.get("type", "javascript")
            self.data = []
    def handle_data(self, data):
        if self.script is not None:
            self.data.append(data)
    def handle_endtag(self, tag):
        if tag != "script" or self.script is None:
            return
        script = "".join(self.data)
        if self.script == "application/json":
            try:
                json.loads(script)
                checked["json"] += 1
            except ValueError as exc:
                fail(self.path, f"invalid embedded JSON: {exc}")
        elif self.script in ("javascript", "text/javascript", "module"):
            try:
                with tempfile.TemporaryDirectory() as temp:
                    js = Path(temp) / ("test.mjs" if self.script == "module" else "test.js")
                    js.write_text(script, encoding="utf-8")
                    result = subprocess.run(["node", "--check", str(js)], capture_output=True, text=True, check=False)
                    checked["javascript"] += 1
                    if result.returncode:
                        fail(self.path, result.stderr.strip())
            except FileNotFoundError:
                fail(self.path, "Node.js is required for embedded JavaScript syntax checks")
        self.script = None

docs = list(ROOT.glob("*.md"))
for folder in ("setups", "templates"):
    docs.extend((ROOT / folder).glob("*.md"))
for path in docs:
    source = path.read_text(encoding="utf-8")
    for match in re.finditer(r"\[[^\]\n]*\]\(([^)\s]+)\)", source):
        check_link(path, match.group(1))
for path in [ROOT / "index.html", *sorted((ROOT / "templates").glob("*.html"))]:
    if path.exists():
        page = Page(path)
        page.feed(path.read_text(encoding="utf-8"))
        page.close()

for path in (ROOT / "templates").glob("*.json"):
    try:
        json.loads(path.read_text(encoding="utf-8"))
        checked["json"] += 1
    except ValueError as exc:
        fail(path, str(exc))
for path in (ROOT / "scripts").rglob("*.py"):
    try:
        ast.parse(path.read_text(encoding="utf-8"))
        checked["python"] += 1
    except SyntaxError as exc:
        fail(path, str(exc))
print("Static checks:", checked)
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print("Passed. No installation or runtime checks were performed.")

