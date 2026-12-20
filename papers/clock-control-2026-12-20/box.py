"""Open-boundary reconstruction test for the released weak-field operator.
Run python -B box.py. Exact rational arithmetic, standard library only.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

I, S = range(4), range(1,4)
sig = (-1,1,1,1)
memo = lru_cache(maxsize=None)


def add(x,i,amount=1):
    return x[:i]+(x[i]+amount,)+x[i+1:]


def d(f,x,i,*args):
    return f(add(x,i),*args)-f(x,*args)


def primitive(f,x,i):
    # Signed finite sum anchored at coordinate zero, valid on either side.
    n=x[i]
    return (1 if n>=0 else -1)*sum(f(add(x,i,j-n)) for j in range(min(0,n),max(0,n)))


def targets(seed):
    """Independent spatial data and initial time row. Propagate by conservation."""
    @memo
    def T(x,i,j):
        if i>j:
            return T(x,j,i)
        if not seed:
            return (6 if i==0 else 2) if i==j else 0
        if i or x[0]==0:
            # Deterministic bounded integer data for each free entry.
            v=seed
            for n in x+(i,j):
                v=(1103515245*(v+n)+12345) % (1<<31)
            return ((v>>13) % 31)-15
        prev=add(x,0,-1)
        return T(prev,0,j)+sum(d(T,prev,k,k,j) for k in S)
    return T


def reconstruct(T):
    @memo
    def B(x,i,j):
        if i>j:
            return B(x,j,i)
        t=x[0]
        assert t>=0
        if t==0:
            if i==j==1:
                return primitive(lambda y:primitive(lambda z:T(z,0,0),y,1),x,1)
            return 0
        if t==1:
            y=add(x,0,-1)
            return B(y,i,j)+(primitive(lambda z:T(z,0,i),y,i) if i==j else 0)
        y=add(x,0,-2)
        return 2*B(add(y,0),i,j)-B(y,i,j)+T(y,i,j)-P(y,i,j)

    @memo
    def tau(x):
        return -Q(sum(B(x,i,i) for i in S),2)

    @memo
    def A(x,i,j):
        return B(x,i,j)+(tau(x) if i==j else 0)

    @memo
    def v(x,i):
        return sum(d(A,x,k,k,i) for k in S)

    @memo
    def P(x,i,j):
        lap=sum(d(lambda y:d(A,y,k,i,j),x,k) for k in S)
        trace=sum(d(v,x,k,k)-d(lambda y:d(tau,y,k),x,k) for k in S) if i==j else 0
        return d(v,x,i,j)+d(v,x,j,i)-lap-d(lambda y:d(tau,y,j),x,i)-trace
    return A


def released(h):
    """Direct evaluation from Balls.lean with no gauge simplifications."""
    def q(x,a,b,c):
        return h(x,a,c)+h(add(x,a),b,c)-h(add(x,b),a,c)-h(x,b,c)

    @memo
    def u(x,a,c,b):
        return -Q(q(x,a,b,c)-q(x,a,c,b)+q(x,c,b,a),2)

    def face(x,a,b,c,e):
        return u(x,a,c,e)+u(add(x,a),b,c,e)-u(add(x,b),a,c,e)-u(x,b,c,e)

    @memo
    def ric(x,b,e):
        return sum(sig[a]*face(x,a,b,a,e) for a in I)

    def G(x,b,e):
        tr=sum(sig[k]*ric(x,k,k) for k in I)
        return ric(x,b,e)-(sig[b]*Q(tr,2) if b==e else 0)
    return G


def check(seed):
    T=targets(seed)
    A=reconstruct(T)
    box=set(product(range(5),range(-2,2),range(-1,2),range(-1,1)))
    halo=box.copy()
    for _ in range(2):
        halo=halo|{add(x,i) for x in halo for i in I}
    H={(x,i,j):A(x,i,j) for x in halo for i in S for j in S}
    G=released(lambda x,i,j:H.get((x,i,j),0))
    assert all(H[x,i,j]==H[x,j,i] for x in halo for i in S for j in S)
    for x in box:
        for j in I:
            assert sum(sig[i]*d(T,x,i,i,j) for i in I)==0
            for i in I:
                assert G(x,i,j)==T(x,i,j), (seed,x,i,j,G(x,i,j),T(x,i,j))
    print('seed',seed,'sites',len(box),'with halo',len(halo),
          'matching entries',16*len(box),'max absolute step',max(map(abs,H.values())))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    for seed in (0,17,12345):
        check(seed)
