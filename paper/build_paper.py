#!/usr/bin/env python3
"""Builds the Elementals Recycling Blueprint PDF from paper.md + paper.css.
Usage: python3 build_paper.py [output.pdf]"""
import sys, pathlib, markdown
from weasyprint import HTML

HERE = pathlib.Path(__file__).resolve().parent
VERSION = "Version 1.0 text, working copy (December 2026)"

md = (HERE / "paper.md").read_text()
body = markdown.markdown(md, extensions=["tables", "md_in_html", "sane_lists"])
# version string goes right after the cover so the cover stays on page 1
body = body.replace('<div class="abstract">', f'<p class="version">{VERSION}</p><div class="abstract">', 1)
doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Elementals Recycling Blueprint</title>
<link rel="stylesheet" href="paper.css"></head>
<body>{body}</body></html>"""
(HERE / "paper.html").write_text(doc)
out = sys.argv[1] if len(sys.argv) > 1 else str(HERE / "Elementals_Recycling_Blueprint.pdf")
HTML(string=doc, base_url=str(HERE)).write_pdf(out)
print("wrote", out)
