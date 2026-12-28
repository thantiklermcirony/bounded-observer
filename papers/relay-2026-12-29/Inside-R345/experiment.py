"""R345. One and two-excitation observations. Decimal arithmetic on plotted points."""
from csv import DictReader
from decimal import Decimal as D
from pathlib import Path
if not __debug__:raise RuntimeError("Assertions required.")
src=Path(__file__).with_name("marks.csv")
with src.open(encoding="ascii") as f: rows=list(DictReader(f))
assert len(rows)==282
traces={}
for label in ('pi','zero'):
    g=[r for r in rows if r['flux']==label]
    assert [int(r['sample']) for r in g]==list(range(141))
    z=[]
    for i,r in enumerate(g):
        t,l,p,y=[D(r[n]) for n in ('t_ns','L','R','LR')]
        assert abs(t-D("2.325146")*i)<D(".002")
        assert all(0<=q<=1 for q in (l,p,y))
        z.append((t,l,p,y,y-l-p,min(1-l-p,y)))
    traces[label]=z
    print(label,'sample, ns, L, R, LR, W, minimum floor')
    for i in [18,19,20]:
        print(i,*z[i])
    print('max W',*max((r[4],i) for i,r in enumerate(z)),'positive W count',sum(r[4]>0 for r in z))
    print('max minimum floor and index',*max((r[5],i) for i,r in enumerate(z)))
    print('floor >=0.80 at indices',[i for i,r in enumerate(z) if r[5]>=D(".80")])
assert max(abs(a[0]-b[0]) for a,b in zip(*traces.values()))<D('.002')
t,l,r,y,w,v=traces['pi'][19]
assert (t,l,r,y)==tuple(map(D,['44.17775','0.0494151','0.0293224','0.9515543']))
assert y>=D('.9515') and l<=D('.0495') and r<=D('.0294')
assert w>=D('.8726') and w>3*D('.2909') and v>=D('.9211')
assert min(a[4] for a in traces['pi'][18:20])>D('.8199')
assert min(a[5] for a in traces['pi'][18:20])>D('.8626')
assert traces['zero'][19][4]<D('-.75')
print("Figures 2 and 4. Retrospective labels. No simultaneous confidence level assigned.")
