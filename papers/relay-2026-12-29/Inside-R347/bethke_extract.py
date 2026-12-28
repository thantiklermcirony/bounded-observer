"""Recover three covariance polylines, Bethke et al., arXiv:1906.11264v2, Fig. 2(b).
python -B bethke_extract.py PATH_TO_PDF [--check]
Tested with pypdf 6.10.0. No network or writes. Without --check, prints CSV.
"""
import hashlib, sys
from decimal import Decimal as D
from pathlib import Path
import pypdf

if not __debug__ or len(sys.argv) not in (2,3): raise RuntimeError("Provide the preprint PDF. Enable assertions.")
pdf=Path(sys.argv[1])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=="407960b2affef957705b4d61b5e7c182d446f27dd3e27f392ec1e2e79247b026"
drawing=pypdf.PdfReader(pdf).pages[3]['/Resources']['/XObject']['/Im2']
lines=drawing.get_data().decode('latin1').splitlines()
assert len(lines)==7920 and '(22)' in lines[45] and '(26)' in lines[45]
assert lines[161]=='(0.05)Tj' and lines[169]=='(0.09)Tj'
assert lines[19]=='295 -2175.83 m' and lines[35]=='2390.51 -2175.83 m'
assert lines[154]=='295 -2788.87 m'
x0,x1,y0,y1=map(D,('295','2390.51','2175.83','2788.87'))
def cov(y):return D('.05')+D('.04')*(y-y0)/(y1-y0)
colors={'0.0610046':'singlet','0.755859':'separated','0.479004':'pulse'}
arms={c:{} for c in colors.values()}
for i in range(4938,5584):
    if not lines[i].endswith(' SCN'):continue
    arm=colors[lines[i].split()[0]]
    assert lines[i+1]=='q 1.0006 0 0 -0.999404 0 0 cm'
    for line in lines[i+2:]:
        if line=='S Q':break
        x,y,op=line.split()
        assert op in ('m','l')
        ix=400*(D(x)-x0)/(x1-x0)
        j=round(ix)
        if abs(ix-j)>D('.002') or not y0 < -D(y) < y1:continue
        assert op=='l' and 0<=j<=400 and j not in arms[arm]
        arms[arm][j]=cov(-D(y))
assert [len(g) for g in arms.values()]==[185,191,183]
common=sorted(set.intersection(*(set(v) for v in arms.values())))
assert len(common)==179
out=['delay_us,singlet,separated,pulse']
for j in common:
    out.append('%.2f,'% (22+j/100)+','.join(format(v[j],'.8f') for v in arms.values()))
# Cross-check the three retained peak rows against the separately drawn filled
# polygons. The polygon vertices have a distinct coordinate transformation.
for j in (368,370,372):
    for name,start,end in (('singlet',1755,3350),('separated',3352,4937),('pulse',178,1754)):
        pos=(x0+(x1-x0)*j/400)*D('1.0006')
        band=[cov(D(s.split()[1])/D('.999404')) for s in lines[start:end]
              if s.endswith((' m',' l')) and abs(D(s.split()[0])-pos)<D('.04')]
        assert len(band)==6 and min(band)<arms[name][j]<max(band)
        assert abs((max(band)+min(band))/2-arms[name][j])<D('.000002')
output='\n'.join(out)+'\n'
if len(sys.argv)==3:
    assert sys.argv[2]=='--check'
    assert Path(__file__).with_name('bethke.csv').read_text(encoding='ascii')==output
    print("179 common vertices and nine polygon-center cross-checks matched.")
else:
    sys.stdout.write(output)
