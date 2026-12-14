from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
seed=[json.loads(line) for line in (root/'data/seed.jsonl').read_text().splitlines()]
path=root/'data/adapted.jsonl'
adapted=[json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []
html=(root/'demo.html').read_text()
html=re.sub(r'<script id="embedded-data">.*?</script>\n','',html,flags=re.S)
# Escape a literal script terminator if it appears in untrusted data.
embedded=json.dumps({'seed':seed,'adapted':adapted},ensure_ascii=False).replace('</','<\\/')
html=html.replace('<script>','<script id="embedded-data">window.TABY_DATA='+embedded+';</script>\n<script>',1)
html=html.replace('let seed=[],adapted=[],swapped=false;','let seed=window.TABY_DATA.seed,adapted=window.TABY_DATA.adapted,swapped=false;')
init="\nif(seed.length){el('cases').replaceChildren(...seed.map((r,i)=>{let o=document.createElement('option');o.value=i;o.textContent=(r.id||i+1)+' '+(r.category||'scenario');return o;}));render();}\n"
if init not in html:html=html.replace('</script></html>',init+'</script></html>')
(root/'demo.html').write_text(html)
print(f'Embedded {len(seed)} original and {len(adapted)} actual adapted records')
