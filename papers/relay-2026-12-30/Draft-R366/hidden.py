"""R366. Endpoint-equivalent connected networks, then static discrimination."""
from itertools import product
from functools import reduce
from math import sqrt
import numpy as np

I,X,Y,Z=tuple(np.array(a,complex) for a in
    ([[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]))
def kron(*args): return reduce(np.kron,args)
def P(word): return kron(*(dict(I=I,X=X,Y=Y,Z=Z)[k] for k in word))
def derivatives(h,rho,n):
    o=P('IIIIX')
    result=[]
    for _ in range(n+1):
        y=np.trace(o@rho)
        assert abs(y.imag)<1e-7
        result.append(y.real)
        o=1j*(h@o-o@h)
    return np.array(result)
def distance(words):
    D={0:0}
    for _ in range(5):
        for w in words:
            v=[i for i,c in enumerate(w) if c!='I']
            assert len(v)<=2
            if len(v)==2:
                i,j=v
                if i in D:D[j]=min(D.get(j,100),1+D[i])
                if j in D:D[i]=min(D.get(i,100),1+D[j])
    assert len(D)==5
    return D[4]

A=['XZIII','IZIII','IXIII','IZYII','IIXXI','IIIZI','IIIXY']
B=['XZIII','IZIII','IXIXI','IZYII','IIXXI','IZIZI','IIIXY']
h,k=[sum(map(P,words)) for words in (A,B)]
assert [distance(A),distance(B)]==[4,3]
z=(I+Z)/2
w=kron(I,z,I,I,I)+kron(I,I-z,I,X,I)
assert np.array_equal(w@w,np.eye(32)) and np.array_equal(w@h@w,k)
for q in 'XYZ':
    for word in (q+'IIII','IIII'+q):
        assert np.array_equal(w@P(word)@w,P(word))
rho=kron(X,z,z,z,z)
assert np.array_equal(w@rho@w,rho)
a,b=(derivatives(u,rho,8) for u in (h,k))
assert np.array_equal(a,b) and np.array_equal(a,[0]*8+[1024]),a
print('Equal endpoint responses, distances 4 and 3. Hidden conjugation exact.')
print('Derivatives of full endpoint difference through order 8:',a.astype(int).tolist())

# One fixed Hamiltonian per run. Signs are randomized independently of preparation.
L=(X+Z)/sqrt(2)
r=kron(X/2,(I+L)/2,z,(I+Y)/2,z)
F=kron(I,L,I,I,I)
G=kron(I,I,I,Y,I)
def signed(u):
    return sum(s*t*derivatives(u+s*F+t*G,r,5)
               for s,t in product((-1,1),repeat=2))/4
aa,bb=map(signed,(h,k))
assert max(abs(aa))<1e-9 and max(abs(bb[:5]))<1e-9 and abs(abs(bb[5])-16)<1e-9
print('Two field signs, fifth derivative of signed half-difference:',
      round(aa[5]),round(bb[5]))
def exact(u,t):
    lam,v=np.linalg.eigh(u)
    W=(v*np.exp(-1j*t*lam))@v.conj().T
    return np.trace(P('IIIIX')@W@r@W.conj().T).real
def signal(u,t):
    return sum(x*y*exact(u+x*F+y*G,t) for x,y in product((-1,1),repeat=2))/4
for t in [.25,.125,.0625]:
    sa,sb=(signal(u,t) for u in (h,k))
    print('t = %.4f    contrasts %+.9f %+.9f    scaled %+.6f %+.6f'
          %(t,sa,sb,sa/t**5,sb/t**5))
assert abs(sa/t**5)<.005 and abs(sb/t**5-bb[5]/120)<.005
