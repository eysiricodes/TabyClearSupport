import csv,json,sys
from pathlib import Path
if len(sys.argv)!=3:raise SystemExit('Usage: python3 csv_to_jsonl.py input.csv output.jsonl')
with open(sys.argv[1],newline='') as f:rows=list(csv.DictReader(f))
Path(sys.argv[2]).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print(f'Converted {len(rows)} rows without rewriting values')
