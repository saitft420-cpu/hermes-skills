"""Combine marketing/0*.md plans + the first 0*.csv into one browsable HTML page.
Copy to <project>/marketing/src/ and run from <project>/marketing:
    uv run --with markdown python src/build_viewer.py [marketing_dir] ["Page title"]
Writes marketing-plan.html (sidebar nav, filterable CSV table, print-friendly).
"""
import csv
import html
import pathlib
import re
import sys

import markdown

d = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
title_txt = sys.argv[2] if len(sys.argv) > 2 else "Marketing plan"
nav, body = [], []
for p in sorted(d.glob("0*.md")):
    t = p.read_text()
    m = re.search(r"^#\s+(.+)$", t, re.M)
    title = m.group(1) if m else p.stem
    nav.append(f'<a href="#{p.stem}">{html.escape(title)}</a>')
    body.append(f'<section id="{p.stem}">'
                + markdown.markdown(t, extensions=["tables", "fenced_code", "sane_lists"]) + "</section>")

csvs = sorted(d.glob("0*.csv"))
if csvs:
    rows = list(csv.reader(open(csvs[0])))
    th = "".join(f"<th>{html.escape(c)}</th>" for c in rows[0])
    tr = "".join("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
    nav.append(f'<a href="#kw">{html.escape(csvs[0].name)}</a>')
    body.append('<section id="kw"><h1>' + html.escape(csvs[0].stem) + '</h1>'
                '<input id="q" placeholder="Filter rows..." oninput="f()">'
                f'<div class="wrap"><table id="t"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></section>')

css = """body{margin:0;font:15px/1.6 system-ui,sans-serif;color:#1d1a2b;display:flex}
nav{position:sticky;top:0;height:100vh;width:260px;flex:none;overflow:auto;background:#f4f0ff;padding:20px;box-sizing:border-box;border-right:1px solid #ddd}
nav b{display:block;margin-bottom:12px;color:#3800A6}nav a{display:block;padding:6px 0;color:#3800A6;text-decoration:none}
main{max-width:1000px;padding:24px 40px;min-width:0}section{border-bottom:2px solid #eee;padding-bottom:40px;margin-bottom:40px}
table{border-collapse:collapse;font-size:13px;margin:12px 0;display:block;overflow-x:auto}
th,td{border:1px solid #ddd;padding:5px 8px;vertical-align:top}th{background:#f4f0ff;position:sticky;top:0}
.wrap{max-height:80vh;overflow:auto}#q{padding:8px;width:320px;margin:8px 0}
code{background:#f2f2f2;padding:1px 4px}a{color:#3800A6}img{max-width:100%}
@media print{nav{display:none}body{display:block}}"""
js = ("function f(){const q=document.getElementById('q').value.toLowerCase();"
      "document.querySelectorAll('#t tbody tr').forEach(r=>r.style.display="
      "r.textContent.toLowerCase().includes(q)?'':'none')}")

out = d / "marketing-plan.html"
out.write_text(f"<!doctype html><meta charset=utf-8><title>{html.escape(title_txt)}</title><style>{css}</style>"
               f"<nav><b>{html.escape(title_txt)}</b>{''.join(nav)}</nav><main>{''.join(body)}</main><script>{js}</script>")
print(out)
