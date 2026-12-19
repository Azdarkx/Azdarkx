"""Refresh the marked section, keeping all handwritten text intact."""
import json
import sys
from pathlib import Path

user = json.load(sys.stdin)
path = Path("README.md")
text = path.read_text(encoding="utf-8")
start, end = "<!-- activity -->", "<!-- /activity -->"
if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
    raise ValueError("Check activity markers in README.md")
section = f"""[{int(user['public_repos'])} public repositories](https://github.com/Azdarkx?tab=repositories) · [Followers · {int(user['followers'])}](https://github.com/Azdarkx?tab=followers)

![Snake tracing my GitHub contribution graph](assets/snake.svg)"""
path.write_text(text.split(start)[0] + start + "\n" + section + "\n" + end + text.split(end)[1], encoding="utf-8")
