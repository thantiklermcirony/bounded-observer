"""Forecast an unmeasured shift. Only seven training rows and a gap bound."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

here = Path(__file__).resolve().parent
interior = run_path(str(here.parent/'Interior'/'check.py'))
p = run_path(str(here/'check.py'))
pi, beta, b, D, L, cot, pm, I = (p[k] for k in ('pi','beta','b','D','L','cot','pm','I'))

# Fixed rounded data in units of 10^-15, no input row for the fourth setting.
record = {1:47078482,2:94156963,3:141235445,5:235392408,
          6:282470890,7:329549372,8:376627853,9:423706335}
def position(i):
    return (I(Q(record[i],10**15)) + pm(Q(1,2*10**15)))*L

def response(x,r):
    return beta*cot(pi*r-x*b*beta/L+pm(4*D))

def train(i):
    x = position(i)
    m = response(x,Q(i,10))
    return x.l-2,x.h-2,m.l,m.h

def bracket(ids,width):
    data = [train(i) for i in ids]
    gap = -1/(position(9).l-2),Q(1,2)
    assert interior['whole_rectangle'](data,*gap)
    mid = (position(3).l+position(5).h)/2
    lo,hi = mid-width,mid+width
    assert position(3).h < lo < hi < position(5).l
    def difference(x):
        a,b_ = interior['rectangle_forecast'](data,(x-2,x-2),*gap)
        return I(a,b_)-response(I(x),Q(2,5))
    left,right = difference(lo),difference(hi)
    print(len(ids),'training rows. Left and right residuals',left,right)
    print('Energy shift interval',interior['display']((lo/L,hi/L),17))
    assert left.l > 0 and right.h < 0
    return lo,hi

if __name__=='__main__':
    out = [bracket(indices,width) for indices,width in
           [((2,3,5),Q(1,10)),((1,2,3,5,6),Q(1,100)),
            ((1,2,3,5,6,7,8),Q(1,20000))]]
    # Now generate the withheld row and check the published training table.
    x4,_ = p['measure'](4,15,0)
    for i in record:
        x,_ = p['measure'](i,15,0)
        assert x.l==position(i).l and x.h==position(i).h
    assert all(lo < x4.l <= x4.h < hi for lo,hi in out)
    print('Withheld energy shift',interior['display']((x4.l/L,x4.h/L),17))
    print('All brackets contain the withheld bin.')
