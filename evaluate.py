"""Report descriptive checks, never substitute them for human quality review."""
import argparse,csv,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DASHES=set('-‐‑‒–—―')
JARGON={'persistence','backend','synchronization','authorization','authentication','filesystem','artifact','remediation','unsynchronized','conflate','literal','paraphrase','credentials'}
def read(path):
 path=Path(path)
 if path.suffix=='.csv':
  with path.open() as f:return list(csv.DictReader(f))
 return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
def check(rows,column):
 results=[]
 for i,r in enumerate(rows):
  text=r.get(column)
  if not isinstance(text,str) or not text.strip():raise ValueError(f'Row {i+1}: missing text in {column}')
  words=re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?",text)
  sentences=[s for s in re.split(r'[.!?]+',text) if s.strip()]
  results.append({'id':r.get('id',f'row{i+1}'),'words':len(words),'sentences':len(sentences),'within_90_words':len(words)<=90,'no_dashes':not bool(set(text)&DASHES),'jargon_occurrences':sum(w.lower() in JARGON for w in words)})
 return {'rows':len(results),'within_90_words':sum(r['within_90_words'] for r in results),'no_dashes':sum(r['no_dashes'] for r in results),'jargon_occurrences':sum(r['jargon_occurrences'] for r in results),'mean_words':round(sum(r['words'] for r in results)/max(len(results),1),2),'detail':results}
def main():
 parser=argparse.ArgumentParser();parser.add_argument('adapted',nargs='?');parser.add_argument('--column',default='response');args=parser.parse_args()
 seed=ROOT/'data/seed.jsonl';report={'seed_sha256':hashlib.sha256(seed.read_bytes()).hexdigest(),'method':'Frozen descriptive checks. Shortness and jargon counts are proxies, not proof of correctness, accessibility or model improvement.','before':check(read(seed),'response'),'after':None,'adaption_run_verified':False}
 if args.adapted:
  path=Path(args.adapted);report['after']=check(read(path),args.column);report['adapted_sha256']=hashlib.sha256(path.read_bytes()).hexdigest();report['note']='Candidate output scored. Verify platform run evidence and human review before claiming improvement.'
 evidence_path=ROOT/'evidence/platform_run.json'
 if args.adapted and evidence_path.exists():
  evidence=json.loads(evidence_path.read_text())
  report['adaption_run_verified']=evidence.get('status')=='Success' and evidence.get('output_preserved_from_ui') is True
  report['evidence_method']='Platform success and scores observed in authenticated UI; response transcription checks recorded separately. Not a signed API export.'
 (ROOT/'results/local_checks.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:v for k,v in report.items() if k not in ['before','after']},indent=2));print('Before:',{k:v for k,v in report['before'].items() if k!='detail'});print('After:',None if not report['after'] else {k:v for k,v in report['after'].items() if k!='detail'})
if __name__=='__main__':main()
