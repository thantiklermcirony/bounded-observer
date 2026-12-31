"""Synthetic trials and direct motion check for R479. Requires NumPy."""
from joint import spectrum, WIDTH, LAUNCH, choose, TRIALS
from triple import previous
import numpy as np

def run(sig, rng):
    mod=previous("direct")
    a,b,z=spectrum(-1,sig)
    grid=np.arange(2*WIDTH+100,dtype=float)
    F,G=np.zeros_like(grid),np.zeros_like(grid)
    for k in z:
        if k[0]<0:
            continue
        x,y=z[k]
        ang=np.arctan2(y.middle(),x.middle())
        F+=2*a[k].middle()*np.cos(ang*grid)
        G-=2*b[k].middle()*np.sin(ang*grid)
    means=np.array([(c*F+s*G)/r for c,s,r in LAUNCH])
    assert np.max(abs(means))<1
    # Direct comparison in the full R477 basis. The two spin factors are w,|0>.
    W=mod.physical(sig)
    beta=np.sqrt(5/54)
    w=np.array([-np.sqrt((1-beta)/2),np.sqrt((1+beta)/2)])
    plus,minus=(mod.zero+mod.one)/np.sqrt(2),(mod.zero-mod.one)/np.sqrt(2)
    inputs=[(minus+((c-1j*s)/r)*plus)/np.sqrt(2) for c,s,r in LAUNCH]
    psi=np.stack([mod.k(mod.v,w,mod.zero,mod.zero,v,plus) for v in inputs],axis=1)
    for t in range(2049):
        real=(abs(psi.reshape(-1,2,2,3))**2).sum(axis=(0,2))
        assert np.max(abs(real[0]-real[1]-means[:,t]))<1e-9
        psi=W@psi
    print("Source",sig,"full 160-component check at ticks 0..2048, three launches.")
    for total_bank in [-1,0,1,2]:
        total=0
        for start in range(0,TRIALS,100000):
            n=min(100000,TRIALS-start)
            clocks=rng.integers(WIDTH,size=(3,n))+np.array([[17],[13],[39]])
            if total_bank>=0:
                clocks[total_bank]=clocks[(total_bank+1)%3]+clocks[(total_bank+2)%3]
            parity=np.ones(n,dtype=np.int8)
            for j in range(3):
                parity*=np.where(2*rng.random(n)-1<means[j,clocks[j]],1,-1).astype('int8')
            total+=int(parity.sum())
        h=choose(total)
        assert h==(0 if total_bank<0 else 1+total_bank+3*(sig<0))
        print("sum bank",["independent","A","B","C"][1+total_bank],
              "product total",total,"decision",h)

if __name__=="__main__":
    rng=np.random.default_rng(479)
    for s in [1,-1]:
        run(s,rng)
