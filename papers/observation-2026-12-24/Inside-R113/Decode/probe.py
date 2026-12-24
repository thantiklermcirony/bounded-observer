"""Independent uses of the validated field solver. Real clock-fraction mismatch and finite inversion."""
import sys
from pathlib import Path
from fractions import Fraction as F
from solve import calibration,solve,fmt
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'Trigger'))
from model import enclose,unit,B,bounded
import importlib.util
spec=importlib.util.spec_from_file_location("packets",src/'Read'/'check.py')
packets=importlib.util.module_from_spec(spec)
spec.loader.exec_module(packets)
D=2**40
def three():
    design=D,2**35,1+F(1,2**73),F('7.5e-11')/16,F('2.30e-10')/16
    e=packets.bound(*design)
    packets.state_test(*design[:3])
    assert 3*e/2<F('2.2e-11')
    assert design[-2]+F('2.5e-11')/16==F('6.25e-12')
def forward(e,x,L):
    g=enclose(e,e,degree=0,order=11,xi=(x,x),load=B*L)
    return [v[0] for v in g]
def collision():
    a,b,c,d=[forward(F(e),F(x),F(h)) for e,x,h in
        [('.035','0',1),('.040','0',1),('0','-5.30e-8','.5'),('0','-5.10e-8','.5')]]
    for z in [a,b,c,d]:print(*[t.show(14) for t in z])
    assert d[0].hi<b[0].lo<a[0].hi<c[0].lo
    assert b[1].hi<d[1].lo<c[1].hi<a[1].lo
    assert (d[2].lo-a[2].hi)*10**11>70*unit
    print("Full and half fractions. Two-label bracket passed. Third integral gap > 7e-10")
def replay(table,e,x,h):
    # Round each true phase to its nearest Fourier grid value.
    # This is one simulated outcome. The tail proof treats other outcomes.
    truth=[F(e),F(x),F(h)]
    a,b,c=forward(truth[0],truth[1]/10**6,truth[2])
    physical=[c/4,a-c/4,b]
    marks=[]
    for v in physical:
        mark=F(round(F(v.lo+v.hi,2*unit)*D),D)
        assert bounded(v,mark-F('6.25e-12'),mark+F('6.25e-12'))
        marks.append(mark)
    estimate=solve(table,marks)
    assert max(abs(x-y)/w for x,y,w in zip(estimate,truth,[1,1,10]))<F('.0038')
    print('True',fmt(truth),'clock labels',*[int(m*D) for m in marks],'recovery',fmt(estimate))
if __name__=='__main__':
    three()
    collision()
    table=calibration()
    for z in [('.03795',0,1),(0,'-.05187','.5'),('6.275','27.6','.75'),('11.49','-44.73','.18')]:
        replay(table,*z)
    print('PASS')
