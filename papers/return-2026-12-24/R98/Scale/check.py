"""Self-calibration using probability tables.
Data are synthetic. infer() sees only probabilities, word indices and the dimension.
"""
import numpy as np
import scipy.linalg as la
from itertools import combinations

if not __debug__:
    raise RuntimeError('Assertions required')
def same(x,y,tol=2e-8):
    np.testing.assert_allclose(x,y,atol=tol,rtol=tol)

def adj(u):
    return u.conj().T

def basis(d):
    I=np.eye(d)
    b=[I/d]
    for i,j in combinations(range(d),2):
        t=np.outer(I[i],I[j])/np.sqrt(2*d)
        b.extend([t+t.T,1j*(t-t.T)])
    for i in range(1,d):
        b.append(np.diag([1]*i+[-i]+[0]*(d-i-1))/np.sqrt(i*(i+1)*d))
    b=np.array(b)
    same(d*b.reshape(len(b),-1).conj()@b.reshape(len(b),-1).T,np.eye(d*d))
    return b

def action(g,b):
    vec=b.reshape(len(b),-1)
    return g.shape[0]*(vec.conj()@(g@b@adj(g)).reshape(len(b),-1).T).real

def gate_set(d):
    I=np.eye(d,dtype=complex)
    D=I.copy()
    D[0,0]=1j
    R=I.copy()
    R[:2,:2]=[[.6,-.8],[.8,.6]]
    return [np.roll(I,1,axis=0),D,R]

def prod_word(gs,w):
    U=np.eye(len(gs[0]))
    for i in w:
        U=gs[i]@U
    return U

def random_gate(rng,d):
    return la.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]

def axes(m):
    return [i*m+j for i,j in [(0,0)]+[(i,0) for i in range(1,m)]
         +[(0,i) for i in range(1,m)]+[(i,j) for i in range(1,m) for j in range(1,m)]]

def gen(d,seed=987):
    rng=np.random.default_rng(seed+d)
    b=basis(d)
    m=d*d
    rho={2:[.72,.28],3:[1-88/181,7/16*88/181,9/16*88/181]}[d]
    e=random_gate(rng,d)
    effect=e@np.diag(np.linspace(.13,.91,d))@adj(e)
    s=d*np.einsum('ijj,j->i',b,rho).real
    t=np.einsum('ijk,kj->i',b,effect).real
    gs=gate_set(d)
    R=[action(g,b) for g in gs]
    def word():
        return tuple(rng.integers(0,len(R),size=26))
    U=[np.eye(m)]+[prod_word(R,word()) for _ in range(160)]
    states=np.array([u@s for u in U]).T
    tests=np.array([t@u for u in U])
    proj=states-s[:,None]*(s@states)/(s@s)
    S=states[:,[0]+list(la.qr(proj,pivoting=True)[2][:m-1])]
    T=tests[la.qr(tests.T,pivoting=True)[2][:m]]
    H=T@S
    Hg=[T@g@S for g in R]
    g=random_gate(rng,d*d)
    bb=np.array([np.kron(x,y) for x in b for y in b])
    G=action(g,bb)
    left=[i*m for i in range(m)]
    right=list(range(m))
    P=np.vstack([T@np.eye(m*m)[ids] for ids in (left,right)])
    one=P@G@np.kron(S,S)
    two=[]
    for j in range(9):
        a,c=word(),word()
        K=np.kron(prod_word(R,a),prod_word(R,c))
        two.append((a,c,P@G@K@G@np.kron(S,S)))
    extra=(word(),word())
    K=np.kron(prod_word(R,extra[0]),prod_word(R,extra[1]))
    hold=P@G@K@G@K@G@np.kron(S,S)
    for p in [H,*Hg,one,*(r[2] for r in two),hold]:
        assert 0<p.min() and p.max()<1
    return (d,H,Hg,one,two,extra),(hold,S,G,rho)

def infer(d,H,Hg,one,two,extra):
    m=d*d
    q=m-1
    I=np.eye(m)
    L=[la.solve(H,h) for h in Hg]
    same(np.ones(m)@np.array(L),np.ones((len(L),m)))
    u=la.null_space(np.vstack([M-I for M in L]),rcond=1.e-9)
    assert u.shape==(m,1)
    u=u/u.sum()
    Z=np.hstack([u,I[:,1:]-I[:,[0]]])
    R=[la.solve(Z,l@Z)[1:,1:] for l in L]
    metric=la.null_space(np.vstack([np.kron(r.T,r.T)-np.eye(q*q) for r in R]),rcond=1.e-9)
    assert metric.shape==(q*q,1)
    M=metric.reshape(q,q)
    M=M/np.trace(M)*q
    V=Z@la.block_diag(1,la.inv(la.cholesky(M)))
    A=[la.solve(V,l@V) for l in L]
    for a in A: same(a.T@a,I)
    idx=axes(m)
    prod=np.kron(V,V)[:,idx]
    HV=H@V
    def row(data):
        x=la.solve(HV,data[:m]@prod)
        y=la.solve(HV,data[m:]@prod)
        same(x[0],y[0])
        return np.vstack([x,y[1:]])
    def middle(a,b):
        return np.kron(prod_word(A,a),prod_word(A,b))[np.ix_(idx,idx)]
    top=row(one)
    n=1+2*q
    h=np.vstack([np.eye(m*m)[:n]]+[top@middle(a,b) for a,b,Y in two])
    rhs=np.vstack([top]+[row(Y) for a,b,Y in two])
    assert np.linalg.matrix_rank(h,tol=1.e-8)==m*m
    W=la.lstsq(h,rhs)[0]
    same(h@W,rhs)
    same(np.abs(la.det(W)),1)
    same(top[0],np.eye(m*m)[0])
    same(top[:,0],np.eye(n)[0])
    block=top[1:,1:n]
    lost=2*q-np.linalg.norm(block)**2
    assert lost>0
    scale=np.linalg.norm(top[1:,n:])**2/lost
    weights=np.array([1]+[scale**.5]*(2*q)+[scale]*(q*q))
    phys=W*weights[:,None]/weights[None,:]
    same(phys.T@phys,np.eye(m*m))
    K=middle(*extra)
    guess=top@K@W@K@W@la.inv(prod)
    predict=np.vstack([HV@guess[:m],HV@guess[[0]+list(range(m,n))]])
    Gram=la.inv(V).T@np.diag([1]+[scale]*q)@la.inv(V)
    print(f'd={d}  ranks single {m}, marginal observation {m*m}; held-out probabilities {predict.size}')
    print(f'  inferred initial purity {Gram[0,0]/d:.9f}, interaction weight {lost:.6f}')
    return predict,Gram,W,prod,A

def run(d):
    data,(hold,S,G,rho)=gen(d)
    predict,gram,W,prod,A=infer(*data)
    same(predict,hold)
    same(gram,S.T@S)
    same(gram[0,0]/d,np.dot(rho,rho))
    P=np.kron(S,S)@prod
    same(P@W,G@P)
    # Non-unitary countercontrol. Depolarize the entire pair.
    m=d*d
    noisy=np.diag([1]+[.98]*(m*m-1))@G
    same(la.det(noisy),.98**(m*m-1))
    print(f'  2% depolarization gives determinant {la.det(noisy):.8f}')
    print('  all pair entries and source overlaps recovered within 2e-8')

if __name__=='__main__':
    run(2)
    run(3)
