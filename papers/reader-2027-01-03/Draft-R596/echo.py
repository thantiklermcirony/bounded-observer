"""Local record and covariance comparison, exact formulas for the quadratic dynamics."""
from tangent import actions,CASES,levels,records,Om,J,L,dim
import numpy as np
def apparatus(rows):
    T=np.stack([r[3] for r in rows])*np.sqrt(Om/4)
    A=T[0];B=T[-1];d=A@J@B
    U=J@B/d;V=A@J/d
    G=np.eye(L)-np.outer(U,A)-np.outer(V,B)
    g=np.r_[np.ones(2),np.ones(12)*100]
    R=abs(d)*(np.outer(U,U)+np.outer(V,V))+(G*np.r_[g,1/g])@G.T
    # R is twice the covariance. R+iJ >= 0 is the physicality condition.
    assert np.linalg.eigvalsh(R+1j*J).min()>-1e-10
    assert abs(G@J@G.T+d*(np.outer(U,V)-np.outer(V,U))-J).max()<1e-10
    assert np.linalg.eigvalsh(R).min()>0
    C=np.sum(T*T,axis=1)
    W=np.sum((T@R)*T,axis=1)
    assert np.max(W[1:-1])<8 and np.max(abs(W[[0,-1]]-abs(d)))<1e-9
    Lam=np.array([-Om*r[1]/2 for r in rows])
    assert np.all(np.diff(Lam)>0)
    return C,W,Lam,abs(d),R
def noise(x,p,C,Lam,N):
    assert N>=1
    z=x[:,None]-x
    # Subtract 1 from the cosine via -2 sin^2 to retain accuracy near large N.
    inv=1/N
    ang=Lam*inv*z[:,:,None]*x
    y=-2*((np.sin(ang)**2)@p)
    ff=np.ones_like(y)
    if N>1:
        mask=y>-.5
        ff[mask]=np.exp((N-1)*np.log1p(y[mask]))
        ff[~mask]=(1+y[~mask])**(N-1)
    return np.exp((-C*z**2+1j*Lam*z*(x[:,None]+x))*inv)*ff
def basis(x,p):
    r=np.sqrt(p[:,None])*np.exp(-1j*Om*x[:,None]*actions())
    u,s,v=np.linalg.svd(r,full_matrices=False)
    Q=u@v
    assert abs(Q-r).max()<2e-10
    return r,Q
def leading(v,C,Lam):
    return 2*v*C+4*v**2*Lam**2
def probability(N,x,p,rr,Q,C,Lam):
    acc=[];waves=[]
    for j,r in enumerate(rr.T):
        rho=noise(x,p,C[j],Lam[j],N)*np.outer(r,r.conj())
        assert np.linalg.eigvalsh(rho).min()>-1e-12
        assert abs(np.trace(rho)-1)<1e-13
        acc.append((Q[:,j].conj()@rho@Q[:,j]).real)
        waves.append((r.conj()@rho@r).real)
    return np.array(acc),np.array(waves)
def main():
    C,W,Lam,d,R=apparatus(records())
    L0=(Lam[-1]+Lam[0])/2
    x,p=levels();rr,Q=basis(x,p);v=p@x**2;u=p@x**4-v*v
    print('v %.13g Var(x^2) %.13g'%(v,u))
    print('lambda0 %.10f abs(symplectic pairing) %.10f'%(L0,d))
    print('Extreme eigenvalues of 2*covariance %.7g %.7g'%tuple(np.linalg.eigvalsh(R)[[0,-1]]))
    modes=[(C,Lam),(C,Lam-L0),(W,Lam-L0)]
    print('Uncorrected / common correction / common correction + covariance')
    print('bias       C   matched C             leading coefficients')
    for i,b in enumerate(CASES):
        print('%5s %12.7f %10.7f    '%(b,C[i],W[i])
          +' '.join('%14.9f'%leading(v,c[i],l[i]) for c,l in modes))
    print('Worst polar decoding success, quadratic dynamics')
    for N in [1,2,3,5,10,13,20,50,61,100,256,1000,10000,100000,1000000,4000000,10**10]:
        row=[]
        for c,l in modes:
            acc,waves=probability(N,x,p,rr,Q,c,l)
            err=2*v*c/N+l*l*(4*v*v*(N-1)+u)/N**2
            assert all(1-waves<=err+5e-14)
            if N==10**10:
                assert abs((1-waves)*N-leading(v,c,l)).max()<.01
            row.append(acc.min())
        print('%11d '%N+' '.join('%14.11f'%t for t in row))
    # Direct partial trace of a two-cell state with inner products of displaced packets.
    for j in (0,3,5):
        r=rr[:,j];tot=x[:,None]+x
        M=np.outer(r,r)*np.exp(1j*Lam[j]*tot**2/2)
        gold=np.exp(-C[j]*(x[:,None]-x)**2/2)*(M@M.conj().T)
        rho=noise(x,p,C[j],Lam[j],2)*np.outer(r,r.conj())
        assert abs(gold-rho).max()<1e-13
    print('Two-cell trace agrees with product characteristic function')
if __name__=='__main__':main()
