"""Integer rank and exact helicity tests. Constructed models only."""
from fractions import Fraction as F
from itertools import combinations,permutations
from math import comb

def sign(seq):return (-1)**sum(i>j for i,j in combinations(seq,2))
def determinant(M):
    return sum(sign(p)*prod(M[i][j] for i,j in enumerate(p)) for p in permutations(range(len(M))))
def prod(xs):
    y=1
    for a in xs:y*=a
    return y

def samples(r):
    # For a fixed field pair and mu, all alternating derivatives in 3 remaining
    # spacetime columns and 3 remaining field directions. 20 independent coefficients.
    slots=[(i,j) for k in range(r+1) for i in combinations(range(3),k)
                      for j in combinations(range(3),k)]
    # Each sample assigns distinct unit vectors to the selected columns.
    M=[]
    for aa,bb in slots:
        X=[[int((i,j) in list(zip(aa,bb))) for j in range(3)] for i in range(3)]
        M.append([determinant([[X[i][j] for j in cols] for i in rows]) for rows,cols in slots])
        assert determinant(X)==int(len(aa)==3)
    assert len(M)==sum(comb(3,j)**2 for j in range(r+1))
    assert all(row[i]==1 and not any(row[i+1:]) for i,row in enumerate(M))
    return M

def run():
    print("Five fields, one fixed pair and one fixed derivative direction.")
    for r in range(4):
        print("Rank at most",r,"independent coefficient readings",len(samples(r)))
    # Triangular inversion, columns ordered by degree. A coefficient contaminates
    # later probes, but cannot hide if the earlier responses have vanished.
    for r in [0,1,2,3]:
        mat=samples(r)
        coefs=[(-1)**i*(3*i+1) for i in range(len(mat))]
        obs=[sum(x*y for x,y in zip(row,coefs)) for row in mat]
        recovered=[]
        for i,row in enumerate(mat):
            recovered.append(obs[i]-sum(x*y for x,y in zip(row,recovered)))
        assert recovered==coefs
    # Unit mass and kappa=1/5. Difference of four times mean moving cost
    # between phase orientations = 4*r*kappa at the positive edge.
    k=F(1,5)
    for r in [4,5,6,10]:
        low=2-2*r*k
        high=2+2*r*k
        assert low<0 if r>5 else low>=0
        print("wavenumber",r,"costs times four",str(low),str(high))
    # Full dispersion has the same slope one at infinity, but lower branch
    # omega_-(r)=sqrt(r^2+1+k^2/4)-k/2 falls below r iff r>5.
    for r in range(1,1001):
        assert ((r*r+1+k*k/4)<(r+k/2)**2)==(r>5)
    # Compare to a bounded velocity family. For u<=0.99 all wavenumbers
    # are passive here by completing the square.
    u=F(99,100)
    assert 4*(1-u*u)>u*u*k*k
    print('Testing both signed boundaries matters. Restricting velocity to 0.99 hides the coupling.')
    print('PASS. Algebraic examples. No apparatus or field data.')
if __name__=='__main__':run()
