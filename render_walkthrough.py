from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,textwrap,subprocess
ROOT=Path(__file__).resolve().parent
out=ROOT/'demo_assets';out.mkdir(exist_ok=True)
seed={r['id']:r for r in map(json.loads,(ROOT/'data/seed.jsonl').read_text().splitlines())}
adapted={r['id']:r for r in map(json.loads,(ROOT/'data/adapted.jsonl').read_text().splitlines())}
font='/System/Library/Fonts/Supplemental/Arial.ttf'
def f(n):return ImageFont.truetype(font,n)
slides=[
('Taby Clear Support','A small Adaption dataset experiment',[
'36 synthetic examples across 12 mobile app support topics.',
'Plain English for users on shared phones and unstable connections.',
'No customer conversations or health records. Fictional app briefs.' ],10),
('1. Inspect the original data','Example TCS011: connection problems',[
'Question: My network keeps cutting. Did my note save?',
'Brief: Pending means the server has not confirmed the note. Keep it on screen and retry when connected.',
'Original answer: '+seed['TCS011']['response'] ],15),
('2. Read the actual Adaption output','Example TCS011: unchanged enhanced completion',[
adapted['TCS011']['response'],
'The exact response was preserved from Adaption and checked against the displayed text.' ],18),
('3. Compare measured results','Platform assessment and transparent local checks',[
'Platform score: 5.0 to 8.4 out of 10. Reported relative change: 68.0%.',
'Fixed jargon occurrences: 42 to 0. Mean words: 14.25 to 68.92.',
'No dash characters: 36 of 36. Word limit met: 35 of 36.',
'These are dataset checks, not evidence of improved deployed model performance.' ],16),
('4. Keep the regressions visible','Example TCS092: an unsupported privacy claim',[
'Raw output: Your notes stay private inside the app.',
'The reference brief gives no guarantee about privacy inside the app.',
'Other issues include a screenshot redaction instruction and one answer over 90 words.',
'The same AI assistant reviewed the data. There was no independent blind reviewer.' ],16),
('5. Reproduce and explore','Files included with the project',[
'Run: python3 evaluate.py data/adapted.jsonl',
'Open demo.html to inspect every paired response and its original brief.',
'Read results/review_notes.json for limitations and evidence/platform_run.json for configuration.',
'github.com/eysiricodes/TabyClearSupport' ],12)
]
for i,(title,subtitle,paras,duration) in enumerate(slides):
 image=Image.new('RGB',(1600,900),'#f2f7f3');d=ImageDraw.Draw(image)
 d.rectangle((0,0,1600,180),fill='#154d40');d.text((70,40),title,font=f(54),fill='white');d.text((72,115),subtitle,font=f(27),fill='#dff0d7')
 y=225
 for para in paras:
  for line in textwrap.wrap(para,width=83):d.text((75,y),line,font=f(31),fill='#183d36');y+=44
  y+=25
 d.text((75,845),f'Data walkthrough | {i+1} of {len(slides)} | 14 December 2026',font=f(22),fill='#48645b')
 assert y<825,(i,y)
 image.save(out/f'slide{i+1}.png')
with (out/'sequence.txt').open('w') as file:
 for i,slide in enumerate(slides):file.write(f"file 'slide{i+1}.png'\nduration {slide[3]}\n")
 file.write(f"file 'slide{len(slides)}.png'\n")
subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(out/'sequence.txt'),'-vf','fps=25,format=yuv420p','-c:v','libx264','-crf','24','-movflags','+faststart',str(ROOT/'TabyClearSupportDemo.mp4')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print('Created data walkthrough video from actual dataset records and measured results.')
