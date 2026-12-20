"""Closed unitary checks for the two dynamics in Clock.md."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.linalg import expm

def entropy(p):
    return -(p*np.log2(p)+(1-p)*np.log2(1-p))

def step(H,v,t):
    p=expm(-1j*t*H)@v
    dens=abs(p)**2
    assert abs(sum(dens)-1.)<1e-13
    basis=np.linalg.eigh(H)[1]
    assert np.max(abs(abs(basis.conj().T@p)**2-abs(basis.conj().T@v)**2))<1e-13
    return list(dens)+[entropy(min(dens[0],dens[2]))]

def run():
    H1=1j*np.array([[0,1,0],[-1,0,1],[0,-1,0]])
    H2=1j*np.array([[0,0,0],[0,0,-1],[0,1,0]])
    first=lambda t:step(H1,np.sqrt([.25,.5,.25]),t)
    second=lambda t:step(H2,np.sqrt([.50,.25,.25]),t)
    rows=[[t,*first(t),*second(t)] for t in [-.20,-.10,-.05,0,.05,.10,.20]]
    for t in np.linspace(-.3,.3,601):
        assert abs(first(t)[-1]-first(-t)[-1])<2e-14
        assert abs(second(t)[0]-.5)<1e-14
    limit=np.log2(3)/np.sqrt(2)
    slopes=[]
    for t in [1e-3,1e-4,1e-5,1e-6]:
        x=first(0)[-1]
        left=(x-first(-t)[-1])/t
        right=(first(t)[-1]-x)/t
        interior=(second(t)[-1]-second(-t)[-1])/(2*t)
        assert max(abs(left-limit),abs(right+limit),abs(interior-np.log2(3)/2))<5*t
        slopes.append([t,left,right,interior])
    return {'comparison_times':601,'row_labels':['time','inside','strip','outside','bits',
       'fixed_inside','changing_strip','changing_outside','new_bits'],
       'rows':np.round(rows,10).tolist(),'slopes_time_left_right_unchanged_inside':np.round(slopes,6).tolist()}

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    p=Path(__file__).with_suffix('.json')
    obj=run()
    if sys.argv[1:]==['--record']:p.write_bytes((json.dumps(obj,indent=2)+'\n').encode())
    else:assert obj==json.loads(p.read_text())
    print(obj)
