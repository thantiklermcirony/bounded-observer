"""One unobserved site, n=14, m=8. Grid checks described in Joint.md."""
from game import (np, effects, aggregate, bounds, factors, F, B, Q, N, eye, grid,
                  exact_effects, gram, upper, product, adj, norm)

WEIGHT=[63045,22998,10970,2541,414,32,0,0]
D=1400000


def endpoint(A,t):
    _,U=np.linalg.eigh(A[t-1,0])
    V=U[:,[0,-1]]
    return .999999*V@V.conj().T/2+1.e-6*np.eye(N)/N


def propose(A):
    proposals=[endpoint(A,8)]
    for i,speed in enumerate([2.,1.3,.93,.70,.24],1):
        sel=[8-i,7-i]
        w=np.array([(8-i)*WEIGHT[i-1],(7+i)*WEIGHT[i]],dtype=float)
        w/=w.sum()
        X=np.eye(N)/N
        for j in range(350):
            g=bounds(A[sel],X)[1]
            H=aggregate(w,g)
            W=np.eye(N)-speed*(H-np.eye(N)*np.linalg.eigvalsh(H)[0])
            Z=W@X@W.conj().T
            X=Z*(1-1.e-6)/np.trace(Z)+1.e-6*np.eye(N)/N
        proposals.append(X)
    proposals.extend([.91*endpoint(A,3)+.09*endpoint(A,2),np.eye(N)/N])
    return proposals


def lower(h,k):
    trial=(h.astype(float)+1j*k.astype(float))/float(D*B**2)
    floor=int(np.floor(np.linalg.eigvalsh(trial)[0]*10**8))-1
    target=h-(D*B**2//10**8)*floor*eye
    L=grid(np.linalg.cholesky(trial-np.eye(N)*floor/10**8))
    c,d=product(L,adj(L))
    assert norm((D*c-target,D*d-k))*10**20 < D**2*B**4
    return F(floor,10**8)-F(1,10**10)


def main():
    assert sum(WEIGHT)==100000 and min(WEIGHT)==0
    rows=exact_effects()
    A=factors(effects(8))
    U=[F(0)]*8
    lo=F(0)
    for j,Y in enumerate(propose(A),6):
        J=grid(np.linalg.cholesky(Y))
        X=product(J,adj(J))
        tr=int(X[0].trace())
        assert tr>0
        h,k=np.zeros_like(eye),np.zeros_like(eye)
        for t in range(1,9):
            M=15-t
            c=M if j==M-1 else 14-M if j==M else 0
            if c==0:
                continue
            E=rows[t-1]
            _,_,P,a=bounds(A[t-1:t],Y)
            p=c*WEIGHT[8-t]
            for b,G in enumerate([E,(Q*eye-E[0],-E[1])]):
                T=grid(P[0,b])
                gram(T,G)
                U[t-1]+=F(c,14)*upper(T,X,tr,P[0,b],Y)**2
                r=int(round(a[0,b]*B))
                h+=p*(r*(T[0]+T[0].T)-r*r*eye)
                k+=p*r*(T[1]-T[1].T)
        if j<13:
            lo+=lower(h,k)
    print("Lower %.6f, upper %.6f (before transfer margins)"%(float(lo),float(max(U))))
    assert lo>F('.924502') and max(U)<F('.924998')
    print("Eight count records. Fifteen feasible time-count pairs, 30 Gram checks.")
    print("Reader optimum in (0.9245,0.9250) at 521 packets and in the ideal limit.")


if __name__=='__main__':
    main()
