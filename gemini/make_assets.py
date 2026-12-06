import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
SLIDES = os.path.join(BASE, "slides")
os.makedirs(SLIDES, exist_ok=True)
W, H = 1280, 720
TEAL = (11, 122, 117); INK = (16,35,59); MUTED=(91,107,128); BG=(245,248,251)

def font(sz, bold=False):
    paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if bold else []
    paths += ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

SCENES = [
 ("VaakFlow", ["Vernacular voice-driven agentic workflow automation", "", "Problem: field teams speak Tamil; enterprise tools are English-only.", "Voice notes become manual data entry and delayed decisions.", "", "#BuildWithGemini | Team BOSS AI"]),
 ("Solution", ["", "Speak a business task in Tamil or English.", "Gemini designs trigger, classification, decision, action, escalation.", "Deterministic preview and explicit confirmation before save.", "Local ledger view and clear-demo-data control.", "Human oversight is explicit."]),
 ("Architecture", ["", "Browser: responsive bilingual UI, Web Speech API.", "Google Cloud: Gemini 2.0 Flash via generativelanguage API.", "Structured multi-step workflow output.", "Key stays in the reviewer's browser session.", "Hosted publicly on GitHub Pages."]),
 ("Live Prototype", ["", "https://ytamilboys-code.github.io/vaakflow/gemini/", "Enter a Gemini API key.", "Tap Speak and say the workflow in Tamil.", "Gemini returns the full agentic flow.", "No account required for reviewers."]),
 ("Roadmap", ["", "Gemini Enterprise / Vertex AI orchestration.", "Durable backend and audit trail.", "Robust Tamil speech understanding.", "Role-based access and approvals.", "Real ledger and business-system writes."]),
 ("Submit", ["", "Live: github.io/vaakflow/gemini", "Code: github.com/ytamilboys-code/vaakflow", "Deck: Download/Hack2skill_Prototype_Deck.pdf", "", "#BuildWithGemini #Hack2skill #GoogleCloud"]),
]

for i,(title,lines) in enumerate(SCENES,1):
    img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,110],fill=TEAL)
    d.text((60,30),title,font=font(46,True),fill=(255,255,255))
    d.text((60,150),"VaakFlow | BuildWithGemini",font=font(22),fill=MUTED)
    y=215
    for line in lines:
        d.text((70,y),line,font=font(30 if line else 10),fill=INK if line else BG); y+=58
    d.rectangle([0,H-12,W,H],fill=TEAL)
    img.save(f"{SLIDES}/slide{i}.png")

# PDF deck (standard library only)
OUT="/storage/emulated/0/Download/Hack2skill_Prototype_Deck.pdf"
PW,PH=595,842
PAGES=[
 ("VaakFlow","Vernacular voice-driven agentic workflow automation",["Team BOSS AI | Hack2skill #BuildWithGemini","Live: https://ytamilboys-code.github.io/vaakflow/gemini/","Code: https://github.com/ytamilboys-code/vaakflow","6 December 2026"]),
 ("Problem Statement","",["Field teams speak Tamil; enterprise workflow tools are English-only.","Voice notes become manual data entry and delayed decisions.","No clear confirmation step before business data is written.","Reviewers need a zero-login public prototype."]),
 ("Solution & Innovation","",["Speak a task in Tamil or English using browser speech recognition.","Gemini designs a multi-step agentic workflow.","Deterministic preview and explicit confirmation before save.","Tamil-first UI with English toggle.","Human oversight is explicit at every action."]),
 ("Google Cloud & Gemini Architecture","",["Browser: HTML/CSS/JS, Web Speech API.", "Google Cloud: generativelanguage API, gemini-2.0-flash.","Structured output: Trigger, Classify, Decide, Act, Escalate, Output.","API key in sessionStorage, never committed.","GitHub Pages public hosting."]),
 ("Live Prototype Screenshots","",["01 Hero: Tamil/English title and language toggle.","02 Input: voice capture and editable transcript.","03 Output: Gemini-generated workflow steps.","04 Ledger: saved entries with clear-data control.","Open: https://ytamilboys-code.github.io/vaakflow/gemini/"]),
 ("Future Roadmap","",["Gemini Enterprise / Vertex AI orchestration.","Durable backend and full audit trail.","Robust Tamil speech understanding.","Role-based permissions and approvals.","Real ledger and business-system writes."]),
 ("Submission Checklist","",["Live: https://ytamilboys-code.github.io/vaakflow/gemini/","Repo: https://github.com/ytamilboys-code/vaakflow","Demo: /Download/Hack2skill_Demo.mp4","Deck: /Download/Hack2skill_Prototype_Deck.pdf","#BuildWithGemini #Hack2skill #GoogleCloud"]),
]
def esc(s):
    s=s.replace("\\","\\\\").replace("(","\\(").replace(")","\\)")
    return "".join(c if ord(c)<256 else "-" for c in s)
def stream(t,sub,lines):
    o=[]; y=PH-70
    o.append("0.043 0.478 0.459 rg 0 %d %d %d re f"%(PH-90,PW,90))
    o.append("BT /F1 24 Tf 1 1 1 rg 40 %d Td (%s) Tj ET"%(PH-48,esc(t)))
    if sub: o.append("BT /F1 11 Tf 1 1 1 rg 40 %d Td (%s) Tj ET"%(PH-70,esc(sub)))
    y=PH-130; o.append("0.13 0.22 0.32 rg")
    for line in lines:
        text=line
        while len(text)>88:
            cut=text[:88].rsplit(" ",1)[0]
            o.append("BT /F1 12 Tf 50 %d Td (%s) Tj ET"%(y,esc(cut))); y-=22; text=text[len(cut):].lstrip()
        o.append("BT /F1 12 Tf 50 %d Td (%s) Tj ET"%(y,esc(text))); y-=26
    o.append("BT /F1 9 Tf 0.36 0.42 0.50 rg 40 40 Td (VaakFlow | BuildWithGemini | Hack2skill 2026) Tj ET")
    return "\n".join(o)
objs=["<< /Type /Catalog /Pages 2 0 R >>"]
kids=" ".join("%d 0 R"%(3+i*2) for i in range(len(PAGES)))
objs.append("<< /Type /Pages /Kids [%s] /Count %d >>"%(kids,len(PAGES)))
for i,(t,s,l) in enumerate(PAGES):
    pn=3+i*2; cn=pn+1; st=stream(t,s,l)
    objs.append("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %d %d] /Resources << /Font << /F1 %d 0 R >> >> /Contents %d 0 R >>"%(PW,PH,3+len(PAGES)*2,cn))
    objs.append("<< /Length %d >>\nstream\n%s\nendstream"%(len(st),st))
objs.append("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
pdf=bytearray(b"%PDF-1.4\n"); offs=[0]
for i,obj in enumerate(objs,1):
    offs.append(len(pdf)); pdf.extend(("%d 0 obj\n%s\nendobj\n"%(i,obj)).encode("latin-1"))
x=len(pdf); pdf.extend(("xref\n0 %d\n"%(len(objs)+1)).encode()); pdf.extend(b"0000000000 65535 f \n")
for o in offs[1:]: pdf.extend(("%010d 00000 n \n"%o).encode())
pdf.extend(("trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n"%(len(objs)+1,x)).encode())
os.makedirs(os.path.dirname(OUT),exist_ok=True)
open(OUT,"wb").write(pdf)
print(OUT,len(pdf))
