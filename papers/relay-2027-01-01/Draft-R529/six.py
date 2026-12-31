"""Six-lab pilot. Synthetic tests, no physical trial. NumPy and SciPy."""
from itertools import permutations,product
from math import sqrt
import numpy as np
from scipy.stats import binom
rng=np.random.default_rng(529)
r=sqrt(3)
J=(4+3*r)/2
u=3/(.5+sqrt(.25+18))
K=4*sqrt(1-u*u)*(1.5*u+.5)
ceiling=(2*J+K)/3
cycle=[(0,1),(1,2),(2,0)]
def y(C):
    return sum(C[k,i]-C[k,j] for k,(i,j) in enumerate(cycle))
def check_attainment():
    x,z=np.array([[0.,1.],[1.,0.]]),np.diag([1.,-1.])
    m=1-2*u*u
    s=2*u*sqrt(1-u*u)
    blind=[m*x+s*z,m*x-s*z,-x]
    others=[z/2+r*x/2,z/2-r*x/2,-z]
    first=np.zeros((3,3))
    for sign in [-1,1]:
        answers=sign*np.array([1,-1,-1])
        for a in range(3):
            for b in range(3):
                B=sign*(np.array([s,-s,0]) if not b else np.array([1,-1,1]))
                first[a,b]+=.5*y(np.outer(answers,B))
    bell=[]
    for M in [blind,others,others]:
        A=[(M[i]-M[j])/np.linalg.norm(M[i]-M[j],2) for i,j in cycle]
        bell.append(y(np.array([[np.trace(a.T@b)/2 for b in M] for a in A])))
    scores=(first.mean(axis=0)+bell)/2
    assert np.allclose(scores,[K,J,J])
    assert abs(scores.mean()-ceiling)<1e-12
    print('One blind station, right scores',' '.join(f'{x:.10f}' for x in scores))
    print(f'One-blind ceiling {ceiling:.10f} win {0.5+ceiling/12:.10f}. Full score {J:.10f}')
    print(f'Three noisy pairs, cross-score {(4/3+3*r)/2:.10f}')
    for n in (200000,205000):
        null=.5+ceiling/12
        alt=.5+J/12
        k=int(binom.ppf(.99,n,null))+1
        print('Prospective rounds, threshold, size, power',n,k,
            f'{binom.sf(k-1,n,null):.9f}',f'{binom.sf(k-1,n,alt):.9f}')
def apply(X,M,i):
    return np.moveaxis(np.tensordot(M,X,axes=(1,i)),0,i)
def reduced(X,j):
    v=np.moveaxis(X,j,0).reshape(2,-1)
    return v@v.conj().T
def permutation():
    # Distinct local binary questions at all six sites. No symmetry assumption.
    W=rng.normal(size=[2]*6)+1j*rng.normal(size=[2]*6)
    W/=np.linalg.norm(W)
    def projector():
        x=rng.normal(size=2)+1j*rng.normal(size=2)
        x/=np.linalg.norm(x)
        return np.outer(x,x.conj())
    P=[[projector() for i in range(3)] for s in range(6)]
    for other,side in [([0,1,2],[3,4,5]),([3,4,5],[0,1,2])]:
        for target in side:
            states=np.zeros((3,2,2,2),complex)
            for sites in permutations(other):
                for bits in product([0,1],repeat=3):
                    x=W
                    for q,(site,bit) in enumerate(zip(sites,bits)):
                        m=P[site][q]
                        x=apply(x,m if bit else np.eye(2)-m,site)
                    rho=reduced(x,target)/6
                    for q,bit in enumerate(bits): states[q,bit]+=rho
            vals=[]
            for q in range(3):
                direct=sum(reduced(apply(W,P[s][q],s),target)/3 for s in other)
                assert np.max(abs(states[q,1]-direct))<1e-12
                assert np.max(abs(states[q].sum(axis=0)-reduced(W,target)))<1e-12
                vals.append([np.trace((states[q,1]-states[q,0])@(2*m-np.eye(2))).real
                             for m in P[target]])
            assert y(np.array(vals))<=4+1e-12
if __name__=='__main__':
    check_attainment()
    for j in range(50):
        permutation()
    print('50 entangled six-qubit preparations. 300 site checks, 900 averaged conditional matrices.')
    # Model the direct sums by their orthogonal word blocks. Nonzero blocks
    # carry three Bell pairs. Joint state pure in every block.
    for n in range(1,17):
        words=np.arange(2**n)
        ranks=1+(words!=0).astype(int)
        dim=ranks.sum()
        assert dim==2**(n+1)-1
        marginal=np.repeat(2.**(-n)/ranks,ranks)
        local=-sum(marginal*np.log2(marginal))
        total=6*local-n
        assert abs(total-(5*n+6*(1-2.**(-n))))<1.e-9
        for j in range(n):
            active=((words>>j)&1)==1
            assert np.all(ranks[active]==2)
            assert abs(np.mean(np.where(active,3*r,4.))-J)<1e-12
        if n in [1,2,4,8,16]:
            print(f'{n:2d} bits, {dim:6d} local dimensions, {total:.10f} bits of total correlation')
