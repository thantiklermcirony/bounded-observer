"""Optional reconstruction from the vector plots, using pypdf 6.10.0.
Run python -B extract.py PATH_TO_PDF > reconstructed.csv (or use --check).
No network or PDF modification.
"""
from pathlib import Path
import hashlib,sys
import pypdf
if not __debug__ or len(sys.argv) not in (2,3):raise RuntimeError("Supply PDF path with assertions enabled.")
pdf=Path(sys.argv[1])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=="84ffdb49ea8a06b9e16d595991529a404ae71b7d2d2c00bcc9d7f0320397072e"
D=pypdf.PdfReader(pdf)
def tracks(p):
    groups=[]
    for i,line in enumerate(p):
        if not line.startswith('q 1 0 0 1 ') or p[i+2:i+3]!=['0.133 0 0.26 0.053 0.354 0.146 c']:continue
        color=next(l for l in p[i-1:i-9:-1] if l.endswith(' rg'))
        x,y=map(float,line.split()[5:7])
        if not groups or color!=groups[-1][1] or x<=groups[-1][2][-1][0]:
            groups.append((i,color,[]))
        groups[-1][2].append((x,y+.5))
    return [g for g in groups if len(g[2])>20]

def read(page,im):
    return D.pages[page]['/Resources']['/XObject'][im].get_object().get_data().decode('latin1').splitlines()
p2,p4=read(3,'/Im2'),read(4,'/Im4')
G,H=tracks(p2),tracks(p4)
def time_axis(lines,i,j):
    a,b=[float(lines[z].split()[5]) for z in (i,j)]
    assert a<b and all(lines[z].endswith(" cm") for z in (i,j))
    return lambda x: 300*(x-a)/(b-a)
rows=["flux,sample,t_ns,L,R,LR"]
for flux,j,k,i0,i3,j0,j3 in [('pi',4,6,82524,82569,66678,66706),('zero',0,0,65754,65800,42894,42922)]:
    to2=time_axis(p2,i0,i3)
    to4=time_axis(p4,j0,j3)
    assert G[j][1]=='0.906 0.247 0.455 rg'
    assert G[j+1][1]==H[k][1]=='0.498 0.235 0.553 rg'
    assert G[j][0] in (6989,37376) and G[j+1][0] in (12976,40171) and H[k][0] in (5332,47716)
    for i in range(141):
        xr,yr=G[j][2][i]
        xl,yl=G[j+1][2][i]
        xy,yy=H[k][2][i]
        assert xr==xl and abs(to2(xr)-to4(xy))<0.002
        assert abs(to2(xr)-2.325146*i)<.002
        L,R=[(y-108.1701)/(145.2782-108.1701) for y in (yl,yr)]
        LR=(yy-169.7714)/(210.5903-169.7714)
        assert -.000005<min(L,R,LR) and max(L,R,LR)<1.000005
        rows.append(f'{flux},{i},{to2(xr):.5f},{L:.7f},{R:.7f},{LR:.7f}')
data="\n".join(rows)+"\n"
if len(sys.argv)==3:
    assert sys.argv[2]=="--check"
    assert data==Path(__file__).with_name("marks.csv").read_text(encoding="utf8")
    print("All 846 plotted population values and both time axes matched.")
else:
    sys.stdout.buffer.write(data.encode('ascii'))
