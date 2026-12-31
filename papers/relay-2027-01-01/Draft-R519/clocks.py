"""Finite return tests, supertraces in an arbitrary record frame and two rivals."""
from itertools import product
from fractions import Fraction as F
import numpy as np

dag=lambda a:a.T.conj()
eye=lambda d:np.eye(d,dtype=complex)
close=lambda x,y:np.testing.assert_allclose(x,y,rtol=0,atol=1e-10)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
R=(eye(2)-1j*(X+Y+Z))/2
omega=np.exp(2j*np.pi/3)
def spin(a,b,c):
    V=np.diag([1]*a+[omega]*b+[omega**2]*c)
    return np.kron(R,V),np.kron(X,eye(len(V)))

def ordinary(m,k):
    d=m+3*k
    x=np.diag([1]*(m+k)+[-1]*(2*k))
    a=eye(d)
    a[m:,m:]=np.roll(a[m:,m:],k,axis=0)
    return a,x

def r(g):
    return abs(np.trace(g)/len(g))**2

def channel(g):
    return np.kron(g,g.conj())

def system(a,x):
    b=dag(a)@x
    y=a@x@dag(a)
    z=a@y@dag(a)
    for g in (a@a@a,b@b@b,x@x):
        close(g,np.trace(g)/len(g)*eye(len(g)))
        close(r(g),1)
    close(channel(y@x),channel(z))
    return a,b,x,y,z

def design(d):
    for v in eye(d):
        yield v,1/(d*(d+1))
    for q in product((1,1j,-1,-1j),repeat=d-1):
        yield np.array((1,)+q)/np.sqrt(d),d/((d+1)*4**(d-1))

def s(g):
    d=len(g)
    val=sum(w*abs(np.vdot(v,g@v))**2 for v,w in design(d))
    close(((d+1)*val-1)/d,r(g))
    return val

def gram(g,P):
    # Only the pair readings enter these two tables.
    Q=g@P@dag(g)
    pair=lambda x,y:np.einsum('aij,bji->ab',x,y).real
    return np.linalg.solve(pair(P,P),pair(P,Q))

def twirl(x,y,z):
    return (np.eye(16)+channel(x)+channel(y)+channel(z))/4

def moments(x,y,z):
    # Haar 4-copy moment via all permutations and cycles of their index contractions.
    # A real comparison signal squared = two independent repeats given the same p.
    from itertools import permutations
    result=0j
    for g,h in product((eye(4),x,y,z),repeat=2):
        seq=[g,dag(g),h,dag(h)]
        for perm in permutations(range(4)):
            todo=set(range(4))
            factor=1
            while todo:
                j=min(todo)
                mat=eye(4)
                while j in todo:
                    todo.remove(j)
                    mat=mat@seq[j]
                    j=perm[j]
                factor*=np.trace(mat)
            result+=factor
    close(result.imag,0)
    return result.real/(16*4*5*6*7)

def basis(d):
    for i in range(d):
        yield eye(d)[i]
        for j in range(i):
            for p in (1,1j):
                yield (eye(d)[i]+p*eye(d)[j])/np.sqrt(2)

def jordan(a,b):
    return (a@b+b@a)/2

def main():
    close(R@X@dag(R),Y)
    close(R@Y@dag(R),Z)
    close(R@Z@dag(R),X)
    ens=list(design(4))
    assert len(ens)==68
    close(sum(w for _,w in ens),1)
    rng=np.random.default_rng(519)
    vs=np.array(list(basis(4)))
    W=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
    P=np.array([np.outer(v,v.conj()) for v in vs])
    reports=[]
    cases=[('ordinary',ordinary(1,1),F(6,35)),('spin+motion',spin(1,1,0),F(23,140)),('spin+rest',spin(2,0,0),F(23,140))]
    for name,(a,x),target in cases:
        a,b,x,y,z=system(W@a@dag(W),W@x@dag(W))
        words=[h@np.linalg.matrix_power(a,k) for k in range(3) for h in (eye(4),x,y,z)]
        scores=[s(g) for g in words]
        reports.append(scores)
        for g in words:
            close(np.trace(gram(g,P))/16,r(g))
            for op in (a,b):
                assert any(abs(r(op@g@dag(h))-1)<1.e-10 for h in words)
        E=twirl(x,y,z)
        close(E@E,E)
        close(np.trace(E),4)
        close(moments(x,y,z),float(target))
        H=np.array([(E@p.ravel()).reshape(4,4) for p in P])
        # Gram whitening gives a full orthonormal basis of the range of E.
        G=np.einsum('aij,bji->ab',H,H).real
        lam,M=np.linalg.eigh(G)
        close(lam[:12],0)
        assert lam[12]>1e-4
        L=np.einsum('ai,ajk->ijk',M[:,12:]/np.sqrt(lam[12:]),H)
        close(np.einsum('aij,bji->ab',L,L),np.eye(4))
        witness=sum(np.linalg.norm(jordan(jordan(p,q),h)-jordan(p,jordan(q,h)))**2
                    for p,q,h in product(L,repeat=3))
        close(witness,.75 if name.startswith('spin') else 0)
        print(f'{name:12} s(A)={s(a):.2f} s(C)={s(x):.2f} D={r(a)-r(x):.4f} paired={target} associator={witness:.6f}')
    close(reports[0],reports[1])
    assert len({round(x,8) for x in reports[0]})==3
    print('Identical single means on all 12 words in first two models. Both generators close the word table.')
    count=0
    for m,k in product(range(9),repeat=2):
        if m+3*k<2:continue
        a,b,x,_,_=system(*ordinary(m,k))
        D=r(a)-r(x)
        assert D<=1/7+1.e-12
        if (m,k)==(4,1):close(D,1/7)
        count+=1
    print('Ordinary multiplicities checked',count,'including 1/7 at dimension 7.')
    count=0
    for p,q,t in product(range(6),repeat=3):
        n=p+q+t
        if n==0:continue
        a,b,x,_,_=system(*spin(p,q,t))
        D=r(a)-r(x)
        close(D,.25-.75*(p*q+q*t+t*p)/n**2)
        assert max(p,q,t)/n>=1-8*(.25-D)/3-1e-12
        count+=1
    print('Spin multiplicities checked',count)
if __name__=='__main__':main()
