#!/usr/bin/env python3
"""Builds the Elementals Recycling Blueprint PDF from paper.md + paper.css.
Usage: python3 build_paper.py [output.pdf]"""
import sys, pathlib, json, re, subprocess, markdown
from weasyprint import HTML

HERE = pathlib.Path(__file__).resolve().parent
VERSION = "Version 1.7 draft, December 2026"

subprocess.run([sys.executable, str(HERE.parent / "analysis" / "numbers.py")], check=True, stdout=subprocess.DEVNULL)
NUM = json.loads((HERE.parent / "analysis" / "numbers.json").read_text())
md = re.sub(r"\{\{([A-Za-z0-9_]+)\}\}", lambda m: str(NUM[m.group(1)]), (HERE / "paper.md").read_text())
md = re.sub(r"€([+−])(?=\d)", r"\1€", md)   # sign before the euro
body = markdown.markdown(md, extensions=["tables", "md_in_html", "sane_lists"])
body = re.sub(r"(\d)–(\d)", "\\1\u2060–\u2060\\2", body)   # no line break inside number ranges
# version string goes right after the cover so the cover stays on page 1
body = body.replace('<h2>1. Introduction', '<h2 class="newpage">1. Introduction', 1)
body = body.replace('<h2>References', '<h2 class="newpage">References', 1)
body = body.replace('<div class="abstract">', f'<p class="version">{VERSION}</p><div class="abstract">', 1)
doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Elementals Recycling Blueprint</title>
<link rel="stylesheet" href="paper.css"></head>
<body>{body}</body></html>"""
(HERE / "paper.html").write_text(doc)
out = sys.argv[1] if len(sys.argv) > 1 else str(HERE / "Elementals_Recycling_Blueprint.pdf")
HTML(string=doc, base_url=str(HERE)).write_pdf(out)
print("wrote", out)
