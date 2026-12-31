"""Three signed real-swap observables realize Q tensor Q with a seventh mixed carrier."""
from collections import Counter
from itertools import permutations,product
words=['16 23 45 36 25','57 46 12 67 24 27','45 36 12 26 57 46 14 47']
def expand(w):
    v=Counter({tuple(range(7)):1})
    for s in w.split():
        i,j=(int(x)-1 for x in s)
        b=Counter()
        for p,n in v.items():
            t=list(p)
            t[i],t[j]=t[j],t[i]
            b[tuple(t)]+=n
            b[tuple(j if u==i else i if u==j else u for u in p)]+=n
        v=b
    return v
def sign(p):
    return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
def check():
    terms=Counter()
    # Clear the two common factors 36 and 4, and multiply by D^2.
    for j,word in enumerate(words):
        paths=expand(word)
        assert sum(paths.values())==[32,64,256][j]
        for p,n in paths.items():
            loop=int(p[6]==6)
            z=tuple(p[6] if i==6 else i for i in p[:6])
            assert sorted(z)==list(range(6))
            power=loop+int(j!=0)
            for a,b in product(permutations(range(3)),repeat=2):
                g=a+tuple(i+3 for i in b)
                v=tuple(g[z[g.index(i)]] for i in range(6))
                terms[v,power]+=sign(a)*sign(b)*n
    assert terms==Counter({(tuple((i+r)%3 for i in range(3))+tuple(3+(i+s)%3 for i in range(3)),2):144*r*s
                          for r,s in product([1,-1],repeat=2)})
    print('Q tensor Q coefficients / after clearing 144 D^2',[(p,k,v) for (p,k),v in terms.items() if v])
def bend(d):
    import numpy as np
    rng=np.random.default_rng(4851)
    def unitary():
        return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    U,V=unitary(),unitary()
    X,Y=unitary(),unitary()
    adj=lambda x:x.conj().T
    def ex(a,b):return np.kron(a,b)
    S=np.eye(d**2).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
    def inner(a,b):return np.trace(a@b)
    # Backward transmission from B through V then forward through U.
    # A' at A after a separate forward piece can be any X.
    state=ex(V,U)@(S/d**2)@adj(ex(V,U))
    atA=np.einsum('ik,kjil->jl',X,state.reshape(d,d,d,d))
    pred=U@adj(V)@X@V@adj(U)/d**2
    assert np.max(abs(atA-pred))<1e-11
    assert abs(inner(atA,Y)-inner(pred,Y))<1e-11
    print('D',d,'turn identity passed')
if __name__=='__main__':
    check()
    for d in range(2,8):bend(d)
