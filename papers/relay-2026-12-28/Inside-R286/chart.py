"""Regenerate every number in the display, excluding text literals."""
from echo import least,dark
from trial import posterior,phase_scan,same_emitter
from guard import minimum
def samples():
    rows=[]
    for n in range(51):
        b=posterior(n)[0]
        assert abs(1-4*(1-b)/3-phase_scan(n))<1e-12
        rows.append([b,dark(4,n),same_emitter(n)])
    return dict(rows=rows,cost=[[s,*least(s)] for s in (1,2,3,4,6,8,10,12,16,24,32,48,64)],
                finite=[[s,*minimum(s,2*s)] for s in range(1,13)])
