"""R347. Deterministic sensitivity of plotted covariances. No shot-level inference."""
from decimal import Decimal as D
from pathlib import Path
import csv

if not __debug__:raise RuntimeError("Assertions required.")
rows=list(csv.DictReader(Path(__file__).with_name('bethke.csv').open(encoding='ascii')))
g={D(r['delay_us']):tuple(D(r[k]) for k in ('singlet','separated','pulse')) for r in rows}
assert len(g)==len(rows)==179 and min(g)==22 and max(g)==D('25.86')
assert all(D('.05')<c<D('.09') for v in g.values() for c in v)
peak=max(g,key=lambda t:max(g[t])-min(g[t]))
assert peak==D('25.70')
print('Bethke et al. Fig. 2(b), retained plotted vertices only.')
print('Common times',len(g),'singlet above separated',sum(a>b for a,b,c in g.values()),
      'singlet above pulse above separated',sum(a>c>b for a,b,c in g.values()))
print('Delay us  Singlet    Separated  Mid-pulse  S minus sep  Pulse minus sep')
for t in map(D,('22.30','25.66','25.68','25.70','25.72','25.74')):
    a,b,c=g[t]
    print(t,a,b,c,a-b,c-b)
a,b,c=g[peak]
assert a>c>b and a-b>D('.02756') and c-b>D('.0131')
print('Best common value, three preparations', (a+b)/2, 'minimax absolute error',(a-b)/2)
print('Best common value, two separated preparations',(b+c)/2,'minimax absolute error',(c-b)/2)
# Permit adversarially independent placement at three neighboring plotted times.
near=[g[peak+s] for s in map(D,('-.02','0','.02'))]
margin=min(v[2] for v in near)-max(v[1] for v in near)
assert margin>D('.01131')
print('Minimum pulse-minus-separated margin across these three sampled delays',margin)
print('No confidence interval assigned. No interpolation, causal or statistical inference.')
