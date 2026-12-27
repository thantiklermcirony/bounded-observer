"""Build the offline graph directly from the measurement calculations."""
from robust import loss,envelope,exact,length
from bridge import design

def samples():
    widths=[1,2,3,4,5,6,8,10]
    def data(s):
        return [s,length(s),(s+1)**2,4**length(s),*design(s,100)]
    angles=[.001,.003,.01,.03,.1]
    sizes=[round(10**(k/10)) for k in range(61)]
    sizes=sorted(set(sizes))
    return dict(widths=[data(s) for s in widths],angles=angles,
                failures=[loss(4,t) for t in angles],sizes=sizes,
                rows=[[[float(exact(4,n,t)),*envelope(4,n,t)] for n in sizes] for t in angles])
