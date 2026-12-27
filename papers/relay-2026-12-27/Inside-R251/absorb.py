"""Two distinguishable particles on an interacting ring. Passive spectral response."""
import numpy as np
from kicks import energy
from math import pi
def ring(L,phase):
    # First charge +1 and second -2. Complex hop breaks time reversal.
    x,y=np.indices((L,L)).reshape(2,-1)
    q=(1,-2)
    V=.8*np.cos(2*pi*(x-y)/L)+.12*np.sin(2*pi*x/L)
    H=np.diag(V.astype(complex))
    hops=[]
    for j,(s,t) in enumerate([(1,-1.),(2,.36),(1,-.74),(2,-.28)]):
        w=j//2
        u,v=((x+s)%L,y) if w==0 else (x,(y+s)%L)
        A=np.zeros_like(H)
        A[u*L+v,x*L+y]=t*np.exp(1j*(j+1)*phase)
        H+=A+A.conj().T
        hops.append((s,q[w],A))
    return H,hops,x,y
def test(H,hops,x,y,L,m,beta):
    E,Z=np.linalg.eigh(H)
    k=2*pi*m/L
    p=np.zeros(len(E))
    if beta is None:p[0]=1
    else:
        p=np.exp(-beta*(E-E[0]));p/=p.sum()
    rho=(Z*p)@Z.conj().T
    a=np.exp(1j*k*x)-2*np.exp(1j*k*y)
    A=np.diag(a)
    B=Z.conj().T@(a[:,None]*Z)
    j,i=np.tril_indices(len(E),-1)
    gaps=E[j]-E[i]
    w=p[i]-p[j]
    right=w*abs(B[j,i])**2
    left=w*abs(B[i,j])**2
    tot=right+left
    delta=right-left
    F=gaps@tot
    comm=H@A-A@H
    direct=energy(rho,A.conj().T@comm-comm@A.conj().T)
    # Real-space sum with different couplings and different charges.
    lattice=-sum((2-2*np.cos(k*s))*q*q*2*energy(rho,T).real for s,q,T in hops)
    assert abs(delta.sum())<1e-11 and abs(F-direct)<1e-10 and abs(F-lattice)<1e-10
    assert F<=sum((k*s*q)**2*2*abs(energy(rho,T)) for s,q,T in hops)+1e-10
    if m==1:
        for unit in [False,True]:
            Q=x+(-1 if unit else -2)*y
            u=np.exp(1j*k*Q)
            A1=np.diag(u)
            AA=np.diag(np.exp(1j*k*x)+(-1 if unit else -2)*np.exp(1j*k*y))
            G=H@AA-AA@H
            budget=energy(rho,AA.conj().T@G-G@AA.conj().T).real
            pair=energy(rho,A1.conj().T@H@A1+A1@H@A1.conj().T-2*H).real
            if unit:assert abs(pair-budget)<1e-10
            else:assert abs(pair-budget)>1e-5
            # Mean energy curvatures of two infinitesimal site patterns.
            curvature=0.
            for R in [AA.real,AA.imag]:
                G=H@R-R@H
                curvature+=energy(rho,R@G-G@R).real
            assert abs(curvature-budget)<1e-10
    # All possible frequency cuts, test the energy left above each cut.
    order=np.argsort(gaps)
    cum=np.cumsum(delta[order])
    rem=F-np.cumsum((tot*gaps)[order])
    assert np.max(abs(cum)*gaps[order]-rem)<1e-10
    for T in [.2,2.,5.]:
        z=np.sinc(gaps*T/(2*pi))**2
        assert abs(z@delta)<=T*F/(2*np.sqrt(3))+1e-11
    # Degenerate transitions at numerical zero are carried in Z0.
    ok=gaps>1e-11
    Z0=delta[~ok].sum()
    v=gaps[ok]/k
    S=tot[ok].sum();M=tot[ok]@v;X=tot[ok]@(1/v)
    assert S*S<=M*X+1e-10
    c=S/X
    assert abs((tot[ok]/v)@((v-c)**2)-(M-S*c))<1e-10
    for l,h in [(.12,6),(.4,5),(1.,2.)]:
        window=(l<=v)&(v<=h)
        diff=abs(delta[ok][window].sum())
        assert diff<=abs(Z0)+l*X+M/h+1e-10
    return F,max(abs(cum)),1-S*S/(M*X),len(gaps)
if __name__=='__main__':
    total=cases=0;best=0
    for L in [7,9,11]:
        for phi in [.131,.493]:
            H,hops,x,y=ring(L,phi)
            for beta in [None,.8,3.]:
                for m in [1,2]:
                    f,b,d,t=test(H,hops,x,y,L,m,beta)
                    total+=t;cases+=1;best=max(best,b)
                    if L==11 and phi==.131 and m==1:
                        print(f'beta={str(beta):4s}, first moment={f:.7f}, peak cut imbalance={b:.7f}, spread={d:.7f}')
    print(cases,'passive interacting cases,',total,'prefix checks. Largest absolute prefix imbalance',round(best,6))
    assert best>.1
    print('18 unit-charge kick identities, 18 unequal-charge mismatches and 36 curvature identities verified.')
