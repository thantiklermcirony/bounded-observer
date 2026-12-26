"""Contact eigenvalues and finite response, with direct alternating projector tests."""
import mpmath as mp
import numpy as np
from itertools import combinations, permutations, product
from math import comb, factorial
from fractions import Fraction as F

def contact(n,t):
    # Bipartite chain transformed by site phases so evolution is real orthogonal.
    H=mp.zeros(2*n)
    for k in range(1,2*n):
        H[k,k-1]=1
        H[k-1,k]=-1
    L=(mp.expm(t*H))[n:,:n]
    return list(mp.eigsy(L.T*L,eigvals_only=True))[::-1]

def lead(k):
    return (mp.factorial(k-1)**2/mp.factorial(2*k-2)/mp.factorial(2*k-1))**2

def exact(q,m):
    n=len(q)
    K=mp.eye(n+1)
    for i,x in enumerate(q[::-1]):
        K[i,i]-=x/n
        K[i,i+1]=x/n
    return (K**int(m))[0,n]

def steps(q,m):
    n=len(q)
    u=[F(1)]+[F(0)]*n
    C=[u[-1]]
    for step in range(m):
        for i in reversed(range(n)):
            v=u[i]*q[n-1-i]/n
            u[i+1]+=v
            u[i]-=v
        C.append(u[-1])
    return C

def inverse():
    for q in ([F(1,2),F(1,8),F(1,24)],[F(1),F(1,32),F(1,32),F(1,2048)]):
        n=len(q)
        C=steps(q,2*n-1)
        h=[(C[n+j]-C[n+j-1])/C[n] for j in range(n)]
        d=[F(1)]
        for j in range(1,n):
            d.append(-sum(h[k]*d[j-k] for k in range(1,j+1)))
        d.append(C[n]-sum(d))
        w=[F(1)]
        for x in q:
            w=[a-(1-x/n)*b for a,b in zip(w+[F(0)],[F(0)]+w)]
        assert w==d
        print('Exact inverse, n=%d, first probability %s, polynomial matched.'%(n,C[n]))

def projection(q,m):
    # Independent computation on conditional lost states. Build a sum of
    # alternating outer products. Its support is exactly the certification span.
    n=len(q)
    itot=0.
    for l in range(n,m+1):
        A=np.zeros((n**l,n**l))
        for J in combinations(range(l),n):
            for rest in product(range(n),repeat=l-n):
                v=np.zeros(n**l)
                for u in permutations(range(n)):
                    vals=dict(zip(J,u))
                    other=iter(rest)
                    rid=0
                    for i in range(l):
                        rid=n*rid+(vals[i] if i in vals else next(other))
                    inv=sum(u[i]>u[j] for i in range(n) for j in range(i+1,n))
                    v[rid]=(-1)**inv
                A+=np.outer(v,v)/factorial(n)
        w,V=np.linalg.eigh(A)
        diag=(V[:,w>1e-9]**2).sum(axis=1)
        probs=np.array([1.])
        for k in range(l):probs=np.kron(probs,q/n)
        itot+=comb(m,l)*(1-sum(q)/n)**(m-l)*(diag@probs)
    return itot

def run():
    mp.mp.dps=90
    inverse()
    for q in ([.82,.34],[.84,.47,.24],[.37,.37,.37],[.84,.47,0]):
        for m in range(len(q),6):
            prob=projection(np.array(q),m)
            assert abs(prob-exact(list(map(mp.mpf,q)),m))<2e-12
    print('13 alternating-range projections matched the finite word law.')
    for n in range(1,5):
        t=mp.mpf('0.001')
        q=contact(n,t)
        for j,x in enumerate(q,1):
            assert abs(x/lead(j)/t**(4*j-2)-1)<2e-6
        for j in range(1,n):
            assert abs(q[j]/(q[j-1]*q[0]**2)*(4*(4*j*j-1))**2-1)<3e-6
        h=contact(n,t/2)
        ratio=q[-1]/h[-1]
        assert abs(ratio/2**(4*n-2)-1)<2e-6
        m=int(mp.ceil(n/q[-1]))
        p=exact(q,m)
        assert abs(p-(1-mp.exp(-1)))<1e-6
        print('n=%d  q_min=%s  half-time ratio %.6f  P[ceil(n/q_min)] %.8f'%
              (n,mp.nstr(q[-1],9),float(ratio),float(p)))
    for t in ('.1','.2','.4','.8'):
        q=contact(3,mp.mpf(t))
        m=int(mp.ceil(-mp.log(.05)*3/q[-1]))
        print('three links t=%s, m=%d, exact-law probability %.8f'%(t,m,float(exact(q,m))))

if __name__=='__main__':run()
