"""R361. Exact finite arithmetic and normalized two-block checks. NumPy required."""
from fractions import Fraction as F
from itertools import product, combinations
from math import sqrt
import numpy as np


def twirl(p, r):
    px, ry = [p, 1-p], [r, 1-r]
    E = [[F(1,5), F(-3,5)], [F(7,8), F(-4,7)]]
    q = sum(px[x]*ry[y]*(-1)**(x*y)*E[x][y] for x,y in product(range(2),repeat=2))
    for x,y in product(range(2),repeat=2):
        mass = joint = 0
        for u,v in product(range(2),repeat=2):
            i, j = x^u, y^v
            w = px[i]*ry[j]/4
            mass += w
            joint += w*(-1)**(v*x+u*v+u*y)*E[i][j]
        assert mass == F(1,4) and joint/mass == (-1)**(x*y)*q


def one_sided(p,k):
    # Alice uses Z,X. Bob uses unit directions with half lengths p/Q,(1-p)k/Q.
    q2 = p*p+(1-p)**2*k*k
    assert p*p/q2+(1-p)**2*k*k/q2 == 1
    assert p*p+(1-p)*k*((1-p)*k) == q2
    assert q2 >= p*p and q2 <= p*p+(1-p)**2
    # Average-budget chord in squared form.
    b = 2*p-1
    a = (1+k*k)/4
    leftover = q2-b*b-(1-b)**2*a
    assert leftover <= 0 or leftover**2 <= 4*b*b*(1-b)**2*a


def grid():
    for i,j in product(range(21),repeat=2):
        p,r = F(20+i,40), F(20+j,40)
        twirl(p,r)
        one_sided(p,F(j,20))
        # The maximal bias classes are disjoint at the average ceiling.
        used = min(1,2*p-1+2*r-1)
        left = min(used, 2*p-1)
        right = used-left
        assert 0 <= right <= 2*r-1 and left+right <= 1
    for l in (0,1):
        pairs = [(x,y) for x,y in product(range(2),repeat=2) if x^y == l]
        assert all(sum(pair[j] for pair in pairs)==1 for j in range(2))
        assert all((-1)**(x*(x^l))==(-1)**(x*y) for x,y in pairs)
    print('441 exact twirls and one-sided scores. Average budgets and parity checked.')


def biased_example():
    p=r=F(3,5)
    k=F(5,13)
    c2=F(25,26)
    assert 4*c2*(1-c2) == k*k
    assert 4*k*k*p*(1-p)*r*(1-r) < (2*p-1)*(2*r-1)
    qc = 1-2*(1-p)*(1-r)
    qt2 = 2*(p*p+(1-p)**2)*(r*r+(1-r)**2)
    assert qc == F(17,25) and qt2 == 2*F(13,25)**2 and qt2>qc*qc
    # Actual rank-three state and measurements.
    v = float((p*p-(1-p)**2)*(r*r+(1-r)**2)/(2*r*(1-r)*(p*p+(1-p)**2)))
    b = np.array([[1.,0.],[v,sqrt(1-v*v)]])
    rr=float(r)
    a = np.array([rr*b[0]+(1-rr)*b[1],rr*b[0]-(1-rr)*b[1]])
    a /= np.linalg.norm(a,axis=1)[:,None]
    def sign(w):
        z,x=w
        h=np.array([[1.,0.,0.],[0.,z,x],[0.,x,-z]])
        assert np.linalg.norm(h@h-np.eye(3))<1e-12
        return h
    psi=np.diag([sqrt(c2),sqrt(1/52),sqrt(1/52)])
    score=0.
    for i,j in product(range(2),repeat=2):
        weight=float([p,1-p][i]*[r,1-r][j])
        score += weight*(-1)**(i*j)*np.trace(psi@sign(a[i])@psi@sign(b[j]).T)
    assert abs(score-(float(c2*qc)+float(1-c2)*sqrt(qt2)))<1e-13
    print(f'Pure qubit upper {float(qc):.9f}, explicit three-level score {score:.9f}.')


def trim(psi,witness,op,cap):
    # Restrict the first side to two Jordan blocks. The partner factor is fixed.
    n, m = psi.shape
    parts = psi.reshape(n//2,2,m)
    old = np.linalg.norm(psi@witness.conj())**2
    assert old>=cap-1e-12
    norm = np.linalg.norm(parts,axis=(1,2))
    assert min(norm)>1e-12
    parts = parts/norm[:,None,None]
    witness_values = np.linalg.norm(parts@witness.conj(),axis=1)**2
    scores = [np.vdot(vec.ravel(),mat@vec.ravel()).real
              for vec,mat in zip(parts,op)]
    candidates=[]
    for i,t in enumerate(witness_values):
        if t>=cap-1e-12:
            candidates.append((scores[i], [i], [1.]))
    for i,j in combinations(range(n//2),2):
        a,b=witness_values[i],witness_values[j]
        if (a-cap)*(b-cap)<0:
            z=(cap-b)/(a-b)
            candidates.append((z*scores[i]+(1-z)*scores[j],[i,j],[z,1-z]))
    score,ind,weights=max(candidates)
    trimmed=np.concatenate([sqrt(z)*parts[i] for i,z in zip(ind,weights)])
    vec=trimmed@witness.conj()
    assert np.linalg.norm(vec)**2>=cap-1e-11
    return trimmed,vec/np.linalg.norm(vec),[2*i+d for i in ind for d in range(2)],score


def block_test():
    rng=np.random.default_rng(361)
    def rand(n):
        a=rng.normal(size=n)+1j*rng.normal(size=n)
        return a/np.linalg.norm(a)
    def signs(n):
        z=np.kron(np.eye(n//2),np.diag([1.,-1.]))
        b=np.zeros((n,n))
        for i in range(0,n,2):
            t=rng.random()*np.pi
            b[i:i+2,i:i+2]=[[np.cos(t),np.sin(t)],[np.sin(t),-np.cos(t)]]
        return z,b
    for _ in range(50):
        n,m=8,10
        a,b=rand(n),rand(m)
        psi=np.outer(a,b)+.35*rand((n,m))
        psi/=np.linalg.norm(psi)
        cap=abs(a.conj()@psi@b.conj())**2
        assert cap>.5
        A,B=signs(n),signs(m)
        p,r=(1+rng.random(2))/2
        W=sum([p,1-p][i]*[r,1-r][j]*(-1)**(i*j)*np.kron(A[i],B[j])
              for i,j in product(range(2),repeat=2))
        score0=np.vdot(psi.ravel(),W@psi.ravel()).real
        block=[W[i:i+2*m,i:i+2*m] for i in range(0,n*m,2*m)]
        cut,a2,ind,score1=trim(psi,b,block,cap)
        n2=len(ind)
        W2=W.reshape(n,m,n,m)[ind,:,:,:][:,:,ind,:].transpose(1,0,3,2).reshape(m*n2,m*n2)
        block=[W2[i:i+2*n2,i:i+2*n2] for i in range(0,m*n2,2*n2)]
        final,b2,idx,score2=trim(cut.T,a2,block,cap)
        W3=W2.reshape(m,n2,m,n2)[idx,:,:,:][:,:,idx,:].reshape(final.size,final.size)
        actual=np.vdot(final.ravel(),W3@final.ravel()).real
        assert score0<=score1+1e-11 and score1<=score2+1e-11
        assert abs(actual-score2)<1e-11 and max(final.shape)<=4
        assert abs(b2.conj()@final@a2.conj())**2>=cap-1e-11
    print('50 complex input states reduced from 8 by 10 to at most 4 by 4.')
    print('Every product overlap threshold and score preserved or improved.')


if __name__=='__main__':
    grid()
    biased_example()
    block_test()
