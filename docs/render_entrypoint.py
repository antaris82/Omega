#!/usr/bin/env python3
"""Render the canonical GitHub README as a readable, linked PDF view.
Optional editorial dependencies: markdown-it-py, WeasyPrint, pypdf.
The native Lean project does not depend on these packages.
"""
from pathlib import Path
from io import BytesIO
from urllib.parse import urlparse, unquote
from markdown_it import MarkdownIt
from weasyprint import HTML
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject

root = Path(__file__).resolve().parents[1]
md = (root / 'README.md').read_text()
md = md.replace('$P_a$', 'Pₐ').replace('$Q_a=I-P_a$', 'Qₐ = I − Pₐ')
body = MarkdownIt('commonmark', {'html': True}).enable('table').render(md)
for heading, anchor in [('Executable construction and scope', 'execution-scope'), ('Mathematical core', 'mathematical-core'), ('First working prototype: harmonic oscillator', 'oscillator-prototype'), ('Measurement and the middle interface', 'measurement-interface'), ('Schematic construction', 'schematic-construction'), ('Project in figures', 'project-in-figures'), ('Read and verify', 'read-and-verify'), ('Notation', 'notation')]:
    body = body.replace(f'<h2>{heading}</h2>', f'<h2 id="{anchor}">{heading}</h2>')
css = '''
@page {size:A4; margin:18mm 19mm 18mm; @bottom-left {content:"OMEGA-TREE  /  PROVENANCE VERSION 3.0200d"; font:8pt "DejaVu Sans"; color:#526172;} @bottom-right {content:counter(page) " / " counter(pages); font:8pt "DejaVu Sans"; color:#526172;}}
body {font:11.2pt/1.46 "DejaVu Sans", sans-serif; color:#152633;}
h1 {font-size:32pt; line-height:1.16; margin:0 0 4mm; letter-spacing:-.4pt;}
h2 {font-size:15pt; line-height:1.2; margin:5mm 0 2.2mm; color:#245867;break-after:avoid;}
p {margin:2.2mm 0;} img {display:block;width:100%;height:auto;margin:3mm 0 1.5mm;}
a {color:#155a76;text-decoration:underline;} table {width:100%;border-collapse:collapse;font-size:10pt;line-height:1.37;}
th,td {padding:2mm 2mm;text-align:left;border-bottom:.4pt solid #d5dce1;vertical-align:top;}
th {background:#e9f2f5;} th:first-child,td:first-child {width:42%;}
tr {break-inside:avoid;} em {font-size:9.6pt;} strong {font-weight:600;}
h2#execution-scope, h2#mathematical-core, h2#oscillator-prototype, h2#measurement-interface, h2#schematic-construction, h2#project-in-figures, h2#read-and-verify, h2#notation {break-before:page; margin-top:0;}
h2#schematic-construction + p {margin:5mm 0 2mm;}
h2#schematic-construction + p img {width:100%;margin:0;}
'''
raw=HTML(string='<html lang="en"><head><meta charset="utf-8"><title>Omega-Tree</title><style>'+css+'</style></head><body>'+body+'</body></html>',base_url=root.as_uri()+'/').write_pdf()
reader=PdfReader(BytesIO(raw)); writer=PdfWriter();writer.clone_document_from_reader(reader)
for page in writer.pages:
    for ann in page.get('/Annots',[]):
        a=ann.get_object().get('/A')
        if a and a.get('/URI'):
            u=str(a['/URI']); p=urlparse(u)
            if p.scheme=='file':
                f=Path(unquote(p.path)); rel=f.relative_to(root).as_posix()
                if not f.exists():raise FileNotFoundError(f)
                a[NameObject('/URI')]=TextStringObject(rel+('#'+p.fragment if p.fragment else ''))
writer.add_metadata({'/Title':'Omega-Tree','/Subject':'Generated view of the canonical README'})
if len(writer.pages) < 3: raise RuntimeError('Expected a multipage entrypoint')
with (root/'ENTRYPOINT.pdf').open('wb') as f:writer.write(f)
print(f'PASS {len(writer.pages)}-page PDF generated from README, relative local link annotations')
