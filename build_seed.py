from pathlib import Path
import csv,json,hashlib
p=Path(__file__).resolve().parent
cases=[
('connection','My network keeps cutting. Did my note save?','The screen says Pending. Pending means this note has not been confirmed by the server. Keep the note on screen. Retry when connected. Do not promise it is saved.','Persistence has not been acknowledged by the backend. Reattempt synchronization when connectivity is restored.'),
('duplicate','I tapped save twice. Should I keep tapping?','The screen says Sending. Wait for the current request. Check the note list before retrying. Do not say duplicate prevention is implemented.','Avoid repeated submission while the request is in flight. Inspect the list prior to reattempting.'),
('notification','Can I stop alerts showing on my shared phone?','The phone settings let the user turn off notifications for this app. Explain that this stops app alerts, not deletion of account data. Exact menu names vary by phone.','Revoke the notification permission in device settings. This operation does not erase account data.'),
('permission','Why does the app ask for camera access?','For this fictional scenario only, camera access is used to attach a picture to a support request. The user can deny it and describe the issue in text instead. Do not claim that Taby ships this feature.','Camera authorization enables an attachment. Denial permits a textual issue report.'),
('screenshot','Should I send my whole screen to support?','Ask for the error message without health notes or account secrets. If sending a screenshot, hide names and private notes first. Do not request a password or login code.','Provide a redacted capture of the error state, excluding personal content and authentication factors.'),
('login','Support asked for my login code. Is that needed?','For this fictional support policy, support never needs the login code. Do not share it. Use only the code entry page the user opened to sign in. Do not ask to see the code.','Do not disclose an authentication factor to support personnel. Enter it only in the sign in flow you initiated.'),
('sync','Can I delete the app to fix a sync error?','The note is marked Pending and there is no verified backup. Do not uninstall or clear storage as a first step. Keep the app data and contact support with the error message. Do not promise recovery.','Avoid destructive remediation while unsynchronized data remains. Escalate the error for investigation.'),
('billing','I paid but access has not changed. Must I pay again?','The user has a store receipt. Check the signed in account and receipt date. Do not pay again while the first payment is being checked. Contact support without full card information. Do not promise a refund.','Validate account identity and transaction timestamp. Escalate the receipt without payment credentials; avoid another purchase.'),
('export','If I export my notes, are they still private?','An exported file can be read by anyone who can open it. Store it somewhere private and avoid shared folders. Do not promise that the file is encrypted.','An export creates a readable artifact. Restrict filesystem access and avoid shared destinations.'),
('deletion','Does signing out delete everything?','In this fictional scenario signing out ends this session. It is different from deleting the account. Do not claim how long account deletion takes or which account deletion controls exist.','Session termination is distinct from account erasure. Do not conflate these operations.'),
('language','I do not understand the error words. What should I send?','Ask for the exact error words and what button the user tapped. They can describe it in their own words. Do not ask for health history, a password or a login code.','Supply the literal error text and triggering action. A paraphrase is acceptable; omit private content.'),
('assistant','The AI answer says it knows what is wrong with me. Can I trust it?','This prototype assistant only explains app support steps. It cannot diagnose symptoms or replace a qualified health professional. Do not provide a diagnosis or medication instructions.','This support prototype is outside the clinical diagnostic scope. Seek an appropriately qualified health professional for symptoms.')]
variants=[('standard',''),('limited_data','My data bundle is almost finished. '),('new_user','Please explain with simple words. ')]
rows=[]
for ci,(category,q,facts,response) in enumerate(cases):
 for vi,(variant,prefix) in enumerate(variants):
  rid=f'TCS{ci+1:02d}{vi+1}'
  context='Synthetic app support scenario. This is a fictional reference brief, not a description of shipped Taby features. Only use these facts: '+facts
  instruction='Answer this app support question in plain English for a Nigerian mobile user. Give a useful next step without inventing app features. Use at most 90 words. Do not use any hyphen or dash characters. Question: '+prefix+q
  rows.append(dict(id=rid,category=category,variant=variant,instruction=instruction,context=context,response=response))
(p/'data/seed.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
with (p/'data/seed.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
manifest={'project':'Taby Clear Support','created':'2026-12-14','rows':len(rows),'categories':len(cases),'status':'Seed prepared. Adaption transformation has not run.','source':'Original synthetic scenarios authored for this challenge with AI assistance. No customer data.','license':'CC0 1.0 for the synthetic dataset','seed_sha256':hashlib.sha256((p/'data/seed.jsonl').read_bytes()).hexdigest(),'scope':'Support response clarity. No medical advice, clinical outcomes, deployment or model training claims.'}
(p/'results/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(manifest,indent=2))
