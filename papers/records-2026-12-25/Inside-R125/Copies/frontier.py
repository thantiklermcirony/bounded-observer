"""Sharp five-report audit and an explicit finite unitary sign copy."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod
from edge import law, data
from numpy import array,eye,kron,diag,trace,zeros,linalg,allclose

def f(a):
    return lambda x:prod(x-j for j in (9,12,13,a,a+1))

def project(P,t):
    n=len(P)-1
    return [sum(q*F(comb(h,j)*comb(n-h,t-j),comb(n,t)) for h,q in enumerate(P))
            for j in range(t+1)]

def tv(P,Q):
    return sum(abs(a-b) for a,b in zip(P,Q))/2

def dev(P):
    H5=project(P,5)
    d=H5[-1]-F(3,4)**5
    fail=sum(P[:9])
    assert project(P,4)==[F(x,256) for x in data(4,3,4)]
    assert tv(H5,[F(x,1024) for x in data(5,3,4)])==16*abs(d)
    L=[]
    for a,offset in [(14,F(63,2)),(15,F(135,4))]:
        g=f(a)
        assert all(g(h)>=g(0)*(h<=8) for h in range(17))
        assert sum(q*g(h) for h,q in enumerate(P))==524160*d-offset
        L.append((offset-524160*d)/(-g(0)))
    assert fail==max(*L,0)
    return d,fail

def tiers():
    vertices=[]
    for terms,delta,b in [
        ((0,9,12,13,14,15),0,F(1,9360)),
        ((0,9,12,13,15),F(1,33280),F(1,18720)),
        ((9,12,13,15,16),F(3,46592),0)]:
        P=law(16,len(terms)-1,3,4,terms)
        d,fail=dev(P)
        assert d==delta and fail==b
        print("Five-reader TV",16*d,"  lost majority",fail)
        print("Shell masses",*(str(i)+':'+str(q) for i,q in enumerate(P) if q))
        vertices.append(P)
    for P,Q in zip(vertices,vertices[1:]):
        for j in range(101):dev([(x*j+y*(100-j))/100 for x,y in zip(P,Q)])
    print("202 exact mixtures checked against both dual bounds")
    P=vertices[-1]
    print("At zero failure, fifth audit correct-count deviations",
          *[x-F(y,1024) for x,y in zip(project(P,5),data(5,3,4))])
    prod_fail=F(sum(data(16,3,4)[:9]),4**16)
    print("Independent loss or tie",prod_fail,"%.8f"%float(prod_fail))

def device():
    # Eight bits. All pairs are exactly product but majority always correct.
    n=8;D=2**n
    P=[F(0)]*9
    P[5]=F(1,2);P[6]=P[8]=F(1,4)
    r=[P[n-i.bit_count()]/comb(n,i.bit_count()) for i in range(D)]
    assert sum(r)==1
    for i,j in combinations(range(n),2):
        for a in range(2):
            for b in range(2):
                assert sum(v for w,v in enumerate(r) if w>>i&1==a and w>>j&1==b)==F(3**(2-a-b),16)
    # CNOTs are controlled by the logical phase eigenstate. Physical
    # source |01>, |10> has exactly one excitation for either eigenstate.
    plus=array([0,1,1,0])/2**.5
    minus=array([0,1,-1,0])/2**.5
    # Input charge Hamiltonian on source. Pointer energies vanish.
    for x in (plus,minus):assert allclose(diag([0,1,1,2])@x,x)
    powers=list(range(D))
    for i in range(n):powers=[w^(1<<i) for w in powers]
    assert powers==list(reversed(range(D)))
    for sign,wave in enumerate([plus,minus]):
        same=array([float(v) for v in (r if sign==0 else r[::-1])])
        assert all(y==0 or (j.bit_count()>n/2)==bool(sign) for j,y in enumerate(same))
        assert abs(sum(y for j,y in enumerate(same) if j&1==sign)-.75)<1e-12
        assert allclose(wave.reshape(2,2)@wave.reshape(2,2).T,eye(2)/2)
    # Partial trace of any strict subset destroys the off-diagonal branch.
    # For full word access the off-diagonal block is diag(r) X^n.
    block=diag([float(v) for v in r])[:,::-1]
    assert allclose(block.reshape(2,D//2,2,D//2).trace(axis1=0,axis2=2),0)
    assert allclose(abs(block).sum(),1)
    print("All 28 two-reader tables, 256 flips, two signs and traced coherence passed")
if __name__=='__main__':
    tiers();device()
