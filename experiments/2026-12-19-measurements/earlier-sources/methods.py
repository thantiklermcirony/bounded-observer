from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as color
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from pathlib import Path
from pypdf import PdfReader
from reportlab.lib import colors
for label,font in [('R','calibri'),('B','calibrib'),('S','georgia'),('SB','georgiab')]:
    fm.registerFont(TTFont(label,'C:/Windows/Fonts/'+font+'.ttf'))
w,h=A4
f='Does-the-circuit-bit-still-help.pdf'
c=canvas.Canvas(f,pagesize=A4)
c.setTitle('Does the circuit bit still help after measurement?')
c.setAuthor('One-bit reset study | methods note for review')
ink='#132E3D'
dark='#254455'
teal='#006C64'
rust='#98421D'
light='#E9F4F2'
def box(x,t,width,height,shade):
    c.setFillColor(color(shade));c.rect(x,h-t-height,width,height,fill=1,stroke=0)
def txt(x,t,s,face='R',size=12,shade=ink,align='left'):
    c.setFillColor(color(shade));c.setFont(face,size)
    length=fm.stringWidth(s,face,size)
    if align=='right':x-=length
    if align=='center':x-=length/2
    assert 0<=x and x+length<=w,(x,t,s,length)
    c.drawString(x,h-t,s)
def para(x,t,s,width=497,size=12,leading=15,shade=ink,face='R'):
    for line in simpleSplit(s,face,size,width):
        txt(x,t,line,face,size,shade);t+=leading
    return t
def rule(y,shade='#B6CACD'):
    box(48,y,499,.8,shade)
def href(x,y,caption,url):
    txt(x,y,caption,'B',10,teal)
    c.linkURL(url,(x,h-y-2,x+fm.stringWidth(caption,'B',10),h-y+10),relative=0,thickness=0)
box(0,0,w,6,teal)
txt(48,37,'QUANTUM RESET    /    METHODS NOTE  01','B',10,teal)
txt(547,37,'18 DEC 2026    •    SIMULATIONS ONLY','B',10,rust,'right')
rule(48)
txt(48,84,'Does the circuit bit still help','SB',25)
txt(48,114,'after measurement?','SB',25)
y=para(48,140,'A controller knows which circuit it ran. It may also know the first readout. If that readout already explains the next result, storing a circuit label could buy nothing. The same trials can test both forecasts.',size=13,leading=16,shade=dark)
print('intro ends',y)
box(48,192,499,55,light)
txt(61,210,'ONE RANDOMISED TRIAL   /   KEEP BOTH READOUTS','B',9.5,teal)
txt(61,233,'Assign circuit S  →  Record bit H  →  Measure M  →  Reset  →  Probe Y','B',13.4)
txt(48,275,'Two different causes give the same headline result','SB',15.4)
y=para(48,296,'Choose one of 20 circuits equally often. Let x be its ideal probability of measuring 1. H flags the upper ten. In both examples M equals 1 with probability x. The first model gives Y a probability of 0.016 + 0.010 M. The second uses 0.016 + 0.010 x, independently of M given the circuit.',size=11.7,leading=14.4)
print('models end',y)
box(48,348,499,24,ink)
for x,txt1,a in [(59,'What drives Y?', 'left'),(309,'Original test passed','right'),(428,'H alone*','right'),(536,'H added to M*','right')]:
    txt(x,364,txt1,'B',10.6,'#FFFFFF',a)
for k,(label,pct,alone,added) in enumerate([('First readout M','1,981 of 2,000','+7.12','−0.41'),('Assigned circuit via x','1,985 of 2,000','+7.12','+3.69')]):
    if k:box(48,397,499,25,light)
    y=389+25*k
    txt(59,y,label,'B',11.4)
    txt(309,y,pct,'R',11.5,ink,'right')
    txt(428,y,alone,'R',11.5,ink,'right')
    txt(536,y,added,'B',11.5,rust if not k else teal,'right')
rule(422)
y=para(48,438,'* Average held-out Brier score improvement in millionths per trial. H alone uses a constant forecast as its baseline. H added to M uses M alone. A negative value means the extra fitted rates hurt prediction.',size=10.2,leading=12.4,shade=dark)
print('footnote ends',y)
y=para(48,478,'Both models imply the same 0.541 percentage point gap and the same 81.43% retention of the circuit’s predictive gain. Once M is known, the population gain from H is exactly zero in the first model and 4.12 millionths in the second. Fitting extra rates costs precision.',size=11.8,leading=14.8)
print('meaning ends',y)
txt(48,542,'What a lab could do with one run','SB',15.4)
y=para(48,564,'Keep the primary rule in the original manuscript. Separately, fit two rates using M alone and four using M and H. Fit on panel A and score on B, then reverse. Average the paired loss differences by block. Use every trial. Report the sign, magnitude and uncertainty even if the extra bit hurts.',size=11.8,leading=14.7)
print('method ends',y)
y=para(48,619,'First check whether the device can export the actual execution order, both readouts and the reset-to-probe interval. The proposed 20,000-trial rehearsal checks logging only. A hardware experiment still needs a named device, independent panels and a registered plan.',size=11.8,leading=14.7)
print('pilot ends',y)
box(48,670,3,43,teal)
y=para(60,682,'A benefit beyond M would concern prediction. M follows assignment, so conditioning on it cannot identify a direct physical effect. Leakage, readout persistence and drift remain possible.',width=485,size=11.5,leading=14,face='B')
print('limits end',y)
rule(725)
y=para(48,741,'Each synthetic experiment used 30 blocks, two panels per block and 5,000 trials per setting per panel. The original test requires a gap above 0.2 percentage points, positive full gain and retention within 10 percentage points of 81.43%, with uncertainty bounds. See compare.py and synthetic-results.txt in the companion kit.',size=9.9,leading=12,shade=dark)
print('endnotes',y)
href(48,785,'Original archive, v7', 'https://zenodo.org/records/21775462')
href(166,785,'Related IBM feedforward study', 'https://doi.org/10.1103/ght4-yqmb')
href(337,785,'Related study of memory on IBM Fez', 'https://arxiv.org/abs/2611.40724')
txt(48,809,'One-bit reset study    /    AI-assisted working note for scientific review    /    Secondary analysis proposal','R',9.6,dark)
txt(547,809,'1 / 1','B',9.6,dark,'right')
c.showPage();c.save()
doc=PdfReader(f)
assert len(doc.pages)==1
print(len(doc.pages[0].extract_text()),'characters')
