"""Time-independent exchange primitive on a five-level site and five binary sites."""
from itertools import product
from math import sqrt,pi,sin
import numpy as np

def main():
    levels=(0,1,4,7,8)
    rates=(7,6,7,4,4)
    walk=(0,7,1,8,4,0)
    states=list(product(levels,*([range(2)]*5)))
    pos={x:i for i,x in enumerate(states)}
    energy=np.array([x[0]+sum(a*b for a,b in zip(x[1:],rates)) for x in states])
    H=np.zeros((160,160))
    for j,(s,t) in enumerate(zip(walk,walk[1:])):
        # Each transition acts for all 16 spectator configurations.
        for k,x in enumerate(states):
            if x[0]!=s or x[j+1]!=int(t>s):continue
            y=list(x)
            y[0]=t
            y[j+1]=1-x[j+1]
            l=pos[tuple(y)]
            assert energy[k]==energy[l]
            H[k,l]=H[l,k]=sqrt((j+1)*(5-j))/2
    assert np.count_nonzero(H)==160
    start=(0,1,0,1,0,0)
    end=(0,0,1,0,1,1)
    path=[pos[start]]
    row=list(start)
    for j,e in enumerate(walk[1:]):
        row[0]=e
        row[j+1]=1-row[j+1]
        path.append(pos[tuple(row)])
    assert row==list(end)
    assert not H[np.ix_(path,sorted(set(range(160))-set(path)))].any()
    assert np.allclose(np.linalg.eigvalsh(H[np.ix_(path,path)]),np.arange(-2.5,3))
    ew,U=np.linalg.eigh(H)
    print('Dimension 160. All 80 undirected transitions conserve bare energy.')
    print('Time/pi  complete transfer  helper out of 0')
    for i in range(41):
        t=pi*i/40
        amp=U@(np.exp(-1j*ew*t)*U[pos[start],:])
        p=abs(amp[pos[end]])**2
        leak=sum(abs(amp[k])**2 for k,s in enumerate(states) if s[0])
        assert abs(p-sin(t/2)**10)<1e-12
        if i in (0,10,20,30,40):print('%.2f     %.9f          %.9f'%(i/40,p,abs(leak)))
    assert abs(amp[pos[end]]+1j)<1e-12
    print('41 times matched sin(t/2)^10. Final amplitude -i in the interaction picture.')
    # Out-of-contract preparation. The helper need not return on the whole input space.
    bad=[]
    for start in states:
        if start[0]:continue
        v=U@(np.exp(-1j*ew*pi)*U[pos[start],:])
        bad.append((sum(abs(v[k])**2 for k,s in enumerate(states) if s[0]),start[1:]))
    assert max(bad)[0]>.5
    print('Other basis inputs with helper leakage above 10^-8',sum(x>1e-8 for x,_ in bad),'of 32 inputs tested.')
    print('Maximum leakage on the full input basis %.9f'%max(bad)[0])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
