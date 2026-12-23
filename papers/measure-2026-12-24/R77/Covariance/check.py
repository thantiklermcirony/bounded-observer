"""Zero-energy elimination, finite calibration and hidden-subspace checks."""
from pathlib import Path
import numpy as np
import sympy as sy

# Coordinates x,y,Re(z),Im(z). Order as in Covariance.eightTests.
seeds = [(2,1,0,1),(2,1,0,-1),(2,2,0,0),(1,2,0,-1),
         (1,2,1,0),(2,1,1,0),(1,2,-1,0),(2,2,1,-1)]
rows = []
for x,y,u,v in seeds:
    c=u*u+v*v
    assert x>0 and x*y>c
    for row in ((y*y,c,-2*y*u,-2*y*v),(c,x*x,-2*x*u,-2*x*v)):
        rows.append([i*j for i in row for j in (x,y,u,v)])
M=sy.Matrix(rows)
assert M.rank()==15
null=sy.zeros(16,1)
null[11]=-1
null[14]=1
assert M.nullspace()==[null]
B=M.extract(range(15),[*range(14),15])
assert B.det()==63700992
S=sy.diag(*[c*(x*y-u*u-v*v) for x,y,u,v in seeds for c in (y,x)][:15])
D=B.inv()*S
assert max(sum(abs(t) for t in D.row(i)) for i in range(15))==12
# Compare the matrix used in the kernel proof to the independently built rows.
proof=Path(__file__).with_name('Covariance.lean').read_text(encoding='utf8')
for i,row in enumerate(rows[:15]):
    f=""
    for j,w in enumerate(row):
        if w:
            f+=(" - " if w<0 else " + " if f else "")
            f+=("" if abs(w)==1 else str(abs(w))+"*")+"d"+str(j)
    assert "(h%d : %s = 0)"%(i,f.strip()) in proof
print("Eight settings, rank 15, retained minor 63700992, inverse row bound 12.")

# An exact deletion-compatible nonlinear family: fail the affine triple test.
I=sy.I
R=sy.Rational
def cubic_response(H,labels):
    H=sy.Matrix(H)
    K=H.inv()
    c=sy.Matrix(len(labels),len(labels),lambda j,k:
                R(labels[j]+labels[k],2)-I*R((labels[k]-labels[j])**3,8))
    return H*c.multiply_elementwise(K)*H
def eliminate(H,T,j):
    keep=[i for i in range(H.rows) if i!=j]
    X=sy.eye(H.rows).extract(range(H.rows),keep)
    K=H.inv()
    Y=(X.H*K*X).inv()
    return Y, Y*X.H*K*T*K*X*Y
labels=[-1,0,1]
for t in (-R(1,2),R(1,2),sy.Integer(0)):
    H=sy.Matrix([[1,t,0],[t,1,t],[0,t,1]])
    T=cubic_response(H,labels)
    assert T[0,2]==(-3*I/8 if t else 0)
    for j in range(3):
        Y,Z=eliminate(H,T,j)
        assert Z==cubic_response(Y,[a for i,a in enumerate(labels) if i!=j])
print("Nonlinear family passes 9 exact deletions. Triple midpoint error -3i/8.")
# The same kernel used linearly instead fails when the middle vertex is hidden.
H=sy.Matrix([[1,R(1,2),0],[R(1,2),1,R(1,2)],[0,R(1,2),1]])
T=H.multiply_elementwise(sy.Matrix(3,3,lambda j,k:
                R(labels[j]+labels[k],2)+I*R((labels[k]-labels[j])**3,8)))
Y,Z=eliminate(H,T,1)
assert (Z-cubic_response(Y,[-1,1]))[0,1]==3*I/16
print("Linear nonadditive kernel, one off-diagonal error +3i/16.")

def schur(H,T,m):
    A,W,C=H[:m,:m],H[m:,:m],H[m:,m:]
    B,X,G=T[:m,:m],T[m:,:m],T[m:,m:]
    J=np.linalg.solve(C,W)
    return A-W.conj().T@J,B-X.conj().T@J-J.conj().T@X+J.conj().T@G@J
rng=np.random.default_rng(77171)
def rand(n):
    return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def psd(n):
    R=rand(n)
    return R@R.conj().T/n+np.eye(n)
def common(H,L):
    return L.conj()[:,None]*H+H*L[None,:]
def eq(X,Y,eps=2e-11):
    assert np.max(abs(X-Y))<eps
count=0
for n in (3,5,9):
    for m in range(1,n):
        for _ in range(6):
            a=rng.uniform(-1,1,n)
            phi=rng.normal(size=n)
            L=a/2+1j*phi
            H=psd(n)
            T=common(H,L)
            A,B=schur(H,T,m)
            eq(B,common(A,L[:m]))
            Q=np.exp(.3*L)
            P=Q.conj()[:,None]*H*Q[None,:]
            eq(schur(P,T,m)[0],Q[:m].conj()[:,None]*A*Q[None,:m])
            # A different retained space. K+ and K- have the same compression.
            U=np.linalg.qr(rand(n))[0][:,:m]
            Proj=U@U.conj().T
            V=(np.eye(n)-Proj)@(L.conj()[:,None]*U)
            X=U@V.conj().T+V@U.conj().T
            t=.3/(1+np.linalg.norm(X))
            out=[]
            for k in (-1,1):
                K=np.eye(n)+k*t*X
                W=np.linalg.inv(K)
                eq(U.conj().T@K@U,np.eye(m))
                out.append(U.conj().T@K@common(W,L)@K@U)
            eq(out[1]-out[0],4*t*V.conj().T@V)
            assert np.linalg.norm(out[1]-out[0])>1e-8
            count+=1
print(count,"Hermitian profile tests. Exact congruence and mixed-subspace diagnostics passed.")

for x,y,s in ((1,3,1),(3,1,-1)):
    A=1/(R(1,2*x)+R(1,2*y))
    dA=A**2*(R(1,2*x)-R(1,2*y))
    assert (A,dA)==(R(3,2),s*R(3,4))
print("Mixed projection, effective price 3/2. Exact derivatives +3/4 and -3/4.")

for k in (R(-2),R(-1),R(-1,2),R(0),R(1,2),R(1),R(3,2),R(2)):
    for j in range(1,100):
        e=R(j,100)
        u=sy.sqrt(e*(1-e))
        H=sy.Matrix([[1-e,u],[u,e]])
        assert H*H==H
        T=sy.Matrix([[1-e,-I*k*u],[I*k*u,-e]])
        assert (T-sy.eye(2)).det()==e*(1+e-k*k*(1-e))
        assert (T+sy.eye(2)).det()==(1-e)*(2-e-k*k*e)
    if k*k>1:
        e=(k*k-1)/(2*(k*k+1))
        assert 0<e<1 and (1+e)<k*k*(1-e)
print("792 exact projectors and explicit overload tests at all gains above one.")
eps=R(1,100)
tol=R(1,5000)
lim=(eps+tol)*(1+eps+tol)/(eps*(1-eps))
print("At 1 percent mixing, tolerance 0.0002, two-way gain interval %.8f to %.8f"%
      (float(1/sy.sqrt(lim)),float(sy.sqrt(lim))))

# Test all-profile sufficiency including a nonlinear potential with slope at most 1/2.
for n in (2,4,9):
    for _ in range(40):
        a=rng.uniform(-1,1,n)
        b=a**3/6
        E=psd(n)
        E/=np.linalg.eigvalsh(E)[-1]
        T=common(E,a/2+1j*b)
        s=(max(a)+min(a))/2
        r=(max(a)-min(a))/2
        assert np.linalg.norm(T-s*E,2) <= r+1e-12
        # Unit-sector phase leaves a positive analytic price flow spectrally unchanged.
        D=np.exp(.2*(a/2+1j*b))
        C=np.exp(.2*a/2)
        eq(np.linalg.eigvalsh(D.conj()[:,None]*E*D[None,:]),
           np.linalg.eigvalsh(C[:,None]*E*C[None,:]))
print("120 centered interval tests and phase-blind spectra passed.")
