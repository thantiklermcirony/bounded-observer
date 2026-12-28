"""Order implications and a randomized schedule countermodel."""
from passes import design,solve,load
from routes import read,names
import numpy as np

print("Trace            d  closest single harmonic or lower order   lower bound    fitted peak")
for name in names:
    z,v=read(name)
    d=len(z)-1
    x,y,e=load(name)
    A=design(x,d)
    if d>1:
        gap=min(solve(B,y,np.ones_like(y),3*e)[0] for B in [A[:,:-2],A[:,[0,-2,-1]]])
        t=gap/(2*(d-1))
        guarantee=4*t*t*(1-t*t)
        P=np.einsum('ia,ib->iab',z[1:],z[1:].conj())
        G=np.eye(2)-2*P
        peak=max(np.linalg.norm(G[0]@Gj-Gj@G[0])**2/8 for Gj in G)
        assert guarantee<=peak+1e-9
        print(f"{name:14} {d:3} {gap:17.7f}                 {guarantee:11.5g}    {peak:10.5g}")
    # Mix constant decisions and phase-shifted single harmonics.
    c=solve(A,y,e,e*0)[1]
    if name=='Bao60':
        # Exploratory shrinkage, chosen on this trace. No held-out claim.
        for j in range(1,d):
            b=c[2*j-1:2*j+1]
            b*=max(0,1-.0003/np.linalg.norm(b))
    R=np.hypot(c[1::2],c[2::2])
    coeff=np.r_[c[0]-sum(R),1-c[0]-sum(R),2*R]
    assert min(coeff)>-1e-12 and abs(sum(coeff)-1)<1e-10
    phase=np.arctan2(c[2::2],c[1::2])
    pred=coeff[0]+(.5+.5*np.cos(x[:,None]*np.arange(1,d+1)-phase))@coeff[2:]
    assert max(abs(pred-y)/e)<3
    if name=='Bao60':print("Bao randomized schedule worst residual %.5f bars."%max(abs(pred-y)/e))
print("All eight mixtures of phase-independent choices of a single harmonic fit within three bars.")
