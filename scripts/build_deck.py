"""Create a dependency-free, 4-page vector PDF project deck."""
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/'artifacts'/'vaakflow-deck.pdf'
W,H=612,792
pages=[
 [('k','BUILD WITH GEMINI  ·  TEAM BOSS AI'),('title','VaakFlow'),('sub','A voice-led field workflow for micro-business'),('body','SHORTLISTED IDEA'),('text','Vernacular voice-driven multi-step workflow automation'),('text','Aligned challenge: PS02 Voice-Driven Agentic Workflow Automation'),('foot','Prototype status: local interaction demo · Gemini not connected')],
 [('k','THE FIELD PROBLEM'),('title','Capture work in motion'),('sub','A quick note should not become a paper trail to reconstruct later.'),('body','TWO SMALL, REAL WORKFLOWS'),('text','01   Record a cash sale'),('text','02   Note a customer or field visit'),('text','DESIGN RULE'),('text','Show the interpreted action first. Save only after explicit confirmation.')],
 [('k','WHAT THE PROTOTYPE DOES'),('title','Speak. Review. Confirm.'),('text','Tamil / English entry with editable transcript'),('text','Browser speech recognition when supported'),('text','Transparent local rules for sale and visit examples'),('text','Confirmed records shown in a browser-local ledger'),('body','DATA BOUNDARY'),('text','No Gemini, Google Cloud, external API or business-system write.'),('text','Local browser storage only; no account sync or production security.')],
 [('k','BUILD JOURNEY & NEXT STEP'),('title','A verified starting point'),('text','Built the bilingual flow, narrow parser and confirmation gate.'),('text','Verified locally; speech support depends on browser and device.'),('text','Google Cloud credits and Gemini Enterprise access were not verifiable here.'),('body','TO COMPLETE THE SHORTLISTED VISION'),('text','Verify free-credit project access → connect Gemini Enterprise →'),('text','add authenticated backend, audit trail and safe real-system actions.'),('foot','Next: validate Tamil speech and intent quality with field users.')]
]
# PDF text positioning through per-line coordinates; Helvetica keeps the file portable.
objs=[]
objs.append('<< /Type /Catalog /Pages 2 0 R >>')
objs.append('<< /Type /Pages /Kids [3 0 R 5 0 R 7 0 R 9 0 R] /Count 4 >>')
for i,lines in enumerate(pages):
    page_obj=3+i*2; cont_obj=page_obj+1
    objs.append(f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 11 0 R /F2 12 0 R >> >> /Contents {cont_obj} 0 R >>')
    ops=['0.055 0.13 0.115 rg 0 0 612 792 re f','0.20 0.78 0.55 rg 48 710 54 5 re f']
    y=665
    for kind,txt in lines:
        if kind=='k': size=10;font='F2';color='0.61 0.86 0.72';y=675
        elif kind=='title': size=38;font='F2';color='0.95 0.97 0.93';y=620
        elif kind=='sub': size=16;font='F1';color='0.76 0.84 0.79';y=570
        elif kind=='body': size=10;font='F2';color='0.36 0.83 0.61';y-=28
        elif kind=='foot': size=10;font='F1';color='0.68 0.77 0.71';y=92
        else: size=15;font='F1';color='0.91 0.95 0.91';y-=34
        safe=txt.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
        ops.append(f'{color} rg BT /{font} {size} Tf 52 {y} Td ({safe}) Tj ET')
        if kind in ('k','title','sub','foot'): y-=0
    ops.append('0.13 0.28 0.22 RG 52 64 m 560 64 l S')
    ops.append(f'0.56 0.68 0.61 rg BT /F1 9 Tf 52 42 Td (VAAKFLOW   /   TEAM BOSS AI                                      {i+1:02d}   —   04) Tj ET')
    stream='\n'.join(ops).encode('latin-1','replace')
    objs.append(f'<< /Length {len(stream)} >>\nstream\n'.encode()+stream+b'\nendstream')
objs.append('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>')
objs.append('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>')
data=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); offsets=[0]
for i,obj in enumerate(objs,1):
    offsets.append(len(data)); data.extend(f'{i} 0 obj\n'.encode()); data.extend(obj if isinstance(obj,bytes) else obj.encode()); data.extend(b'\nendobj\n')
xref=len(data); data.extend(f'xref\n0 {len(offsets)}\n0000000000 65535 f \n'.encode())
for off in offsets[1:]: data.extend(f'{off:010d} 00000 n \n'.encode())
data.extend(f'trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode())
OUT.write_bytes(data)
print(f'{OUT} {len(data)} bytes')
