"""Forecast endpoint contrast from exact moment data only. Python standard library."""
from fractions import Fraction as F
from math import lcm
from five import tick, exact

def readout(U, n):
    den=lcm(*(v.denominator for row in U for v in row))
    A=[[int(v*den) for v in row] for row in U]
    m=[[],[]]
    x=[1]+[0]*(len(U)-1)
    y=x[::-1]
    q=1
    for j in range(n+1):
        assert (x[0],x[-1])==(y[-1],y[0])
        for i,sign in enumerate((1,-1)):
            m[i].append(F(x[0]+sign*x[-1],q))
        x=[sum(a*b for a,b in zip(row,x)) for row in A]
        y=[sum(a*b for a,b in zip(row,y)) for row in A]
        q*=den
    return m

def monic(m, k):
    a=[list(m[i:i+k])+[-m[i+k]] for i in range(k)]
    for i in range(k):
        piv=a[i][i]
        if not piv:return None
        assert piv>0
        a[i]=[v/piv for v in a[i]]
        for j in range(k):
            if j!=i:
                a[j]=[x-a[j][i]*v for x,v in zip(a[j],a[i])]
    return [r[-1] for r in a]+[F(1)]

def rank_stop(m):
    for k in range(1,(len(m)-1)//2+1):
        q=monic(m,k)
        s=sum(a*m[k+i] for i,a in enumerate(q))
        assert s>=0
        if not s:return q
    return None

def nodes(m, upper):
    N=len(m)-1
    left=(N%2==1)==upper
    right=upper
    k=(N+1-left-right)//2
    seq=m[1:] if left else m[:]
    if right:seq=[x-y for x,y in zip(seq,seq[1:])]
    q=monic(seq,k)
    if q is None:
        q=rank_stop(seq)
        assert q is not None
    if left:q=[F(0)]+q
    if right:q=[b-a for a,b in zip(q+[0],[0]+q)]
    return q

def predict(m,q,T):
    # Exact integer recurrence in increasing degree, denominator d*L^s.
    assert q[-1]==1 and len(m)>=len(q)-1
    L=lcm(*(a.denominator for a in q))
    k=len(q)-1
    c=[-int(a*L)*L**(k-i-1) for i,a in enumerate(q[:-1])]
    d=lcm(*(x.denominator for x in m[:k]))
    a=[int(x*d)*L**i for i,x in enumerate(m[:k])]
    out={}
    for t in range(max(T)+1):
        if t>=k:a=a[1:]+[sum(u*v for u,v in zip(a,c))]
        if t in T:
            val=a[min(t,k-1)]
            denom=d*L**t
            out[t]=val*10**15//denom
    return out

def bounds(pair,n,T):
    vals=[[predict(m[:n+1],nodes(m[:n+1],b),T) for b in (False,True)] for m in pair]
    p,q=vals
    return {t:(p[0][t]-q[1][t]-1,p[1][t]-q[0][t]+1) for t in T}  # units 1/(2*10^15)

def first_stop(m):
    # A root at one can be forced with just 2k-1 moments.
    for n in range(2,len(m)):
        s=m[:n+1]
        if n%2:
            q=rank_stop([x-y for x,y in zip(s,s[1:])])
            if q:return n,[b-a for a,b in zip(q+[0],[0]+q)]
        else:
            q=rank_stop(s)
            if q:return n,q

def run():
    U=tick()
    D=[r[::6] for r in U[::6]]
    law=[readout(a,16) for a in [U,D]]
    ranks=[[len(rank_stop(m))-1 for m in pair] for pair in law]
    cuts=[[first_stop(m)[0] for m in pair] for pair in law]
    assert ranks==[[8,6],[3,2]] and cuts==[[15,12],[5,4]]
    print('Endpoint ranks (+,-)',ranks,'stops',cuts)
    T=[128,437,438,1024,1400]
    for pair,A in zip(law,(U,D)):
        # Forecast via the early coefficients only. Open the later data afterwards.
        p,q=[predict(m[:c+1],s,T) for m in pair for c,s in [first_stop(m)]]
        assert all(abs((p[t]-q[t])-2*x*10**15)<1 for t,x in zip(T,exact(A,T)))
    print('Early recurrences agree with later propagation at',T)
    print('Through tick, target, interval for retained, interval for erased (contrast).')
    for n,t in [(4,128),(5,128),(12,1024),(13,1024),(14,1024),(15,1024)]:
        a,b=[bounds(pair,n,[t])[t] for pair in law]
        # Integer units of 1/(2*10^15). A true extremum is <2 units from each outward endpoint.
        print(n,t,*[tuple(round(x/2e15,9) for x in r) for r in (a,b)])
        if n in (4,12):
            assert a[0]+4<b[1] and b[0]+4<a[1]
        if n==5:assert a[1]<b[0]
        if n==13:assert a[0]>b[1] and a[0]>2*2194*10**11
        if n==14:assert a[1]-a[0]>4
        if n==15:assert a[1]-a[0]<=2
    print('First forced lead at 128 uses tick 5. First at 1024 uses tick 13.')
    # A finite-precision counterexample within the self-adjoint class.
    rho=F(2999,3000)
    e=F(1,200)
    assert 15*(1-rho)<=e
    assert rho**1024*exact(U,[1024])[0]<exact(D,[1024])[0]
    print('Error 0.005 through 15 permits the opposite answer at 1024.')
    (a,b),(c,d)=exact(U,[256,512],pair=True)
    (w,z)=exact(D,[512],pair=True)[0]
    lower=(3*(c+d)-2*(a+b)-F(27,16)*(c-d)+F(25,32)*(a-b)-F(3,32))/2
    upper=(w+z)/2
    assert lower<=exact(U,[1024])[0] and upper>=exact(D,[1024])[0]
    print('Two widely spaced times, contrast bounds %.9f %.9f margin after 0.005 %.9f'%
          (float(lower),float(upper),float(lower-upper-6*e)))
    assert lower-upper-6*e>F(3,1000)
    print('PASS. Synthetic, rational certificates. Display rounded.')
if __name__=='__main__':run()
