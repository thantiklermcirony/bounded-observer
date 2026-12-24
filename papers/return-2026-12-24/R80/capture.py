"""One absorbing transition on the fully assembled autonomous machine."""
from machine import gates,words
from check import np,close,sqrt
from scipy.linalg import expm,solve_continuous_lyapunov
from scipy.sparse import bmat,identity
from scipy.sparse.linalg import expm_multiply
import sympy as sp
if not __debug__:
    raise RuntimeError('Enable assertions')

def coefficient(m):
    # Rational diagonal similarity on the initial m sites.
    H=sp.zeros(m)
    for i in range(1,m):
        H[i,i-1]=i
        H[i-1,i]=m+1-i
    P=H[1:,1:].charpoly()
    U=sp.zeros(m)
    for c in P.all_coeffs():
        U=U*H+c*sp.eye(m)
    return sp.trace(U*U)/(4*sp.factorial(m)**2)

def check(h,v,k):
    # The integrated small endpoint populations can be ill-conditioned in double precision.
    def close(x,y):
        np.testing.assert_allclose(x,y,atol=5e-10,rtol=5e-10)
    n=len(v)
    H=np.diag(h,-1)+np.diag(v)+np.diag(h,1)
    A=-1j*H
    A[-1,-1]-=k/2
    P=np.zeros_like(H)
    P[0,0]=1
    R=solve_continuous_lyapunov(A,-P)
    close(A@R+R@A.conj().T,-P)
    assert np.max(np.linalg.eigvals(A).real)<0
    close(R[:,-1].real,np.eye(n)[:,-1]/k)
    l,Q=np.linalg.eigh(H[:-1,:-1])
    b=Q[0]
    d=h[-1]*Q[-1]
    close((Q.T@R[:-1,-1]).imag,b*b/(2*d))
    close(np.diag(Q.T@R[:-1,:-1]@Q).real,1/k+k*b*b/(4*d*d))
    B=np.sum((b/d)**2)/4
    close(np.trace(R),n/k+k*B)
    return A,B


def exact(m):
    n=m+1
    A=sp.zeros(n)
    for i in range(1,n):
        A[i,i-1]=i
        A[i-1,i]=-(n-i)
    D=sp.zeros(n)
    D[m,m]=1
    P=sp.zeros(n)
    P[0,0]=1
    E=sp.eye(n)
    def solve(k):
        L=sp.kronecker_product(A-k*D/2,E)-sp.kronecker_product(E,(A+k*D/2).T)
        x=L.inv(method='DM')*(-P.reshape(n*n,1))
        return x.reshape(n,n)
    R=solve(1)
    S=solve(2)
    U=S-R+E/2
    V=R-E-U
    # Coefficients of k^2,k,1 in the transformed integrated equation.
    assert D*U+U*D==sp.zeros(n)
    assert A*U-U*A==(D*V+V*D)/2
    assert A*V-V*A==D-P
    assert V.trace()==0 and U.trace()==coefficient(m)
    print('Exact integrated equation passed in all 81 entries for symbolic positive rate.')

exact(8)
rng=np.random.default_rng(8080)
for n in range(2,10):
    for t in range(12):
        h=rng.uniform(.8,1.2,n-1)
        v=rng.uniform(-.15,.15,n)
        k=rng.uniform(.3,12.)
        check((h+h[::-1])/2,(v+v[::-1])/2,k)
print('96 reflected chains with detunings. Mean times and both endpoint identities passed.')
m=8
B=coefficient(m)
assert B==sp.Rational(134,735)
k=sqrt(9/float(B))
print('Exact coefficient',B,'optimal rate %.10f and mean time %.10f in hop units.'%(k,6*sqrt(float(B))))
g=np.sqrt(np.arange(1,m+1)*np.arange(m,0,-1))
for rate in [0.2,1,k,25,100]:
    A,b=check(g,np.zeros(m+1),rate)
    close(b,float(B))
    print('Rate %12.8f mean %12.8f'%(rate,9/rate+rate*b))

# Compare direct nonunitary propagation of all 34,560 coordinates against
# the scalar clock. The absorbed answer is the terminal data vector.
A,_=check(g,np.zeros(m+1),k)
rows=[[None]*9 for i in range(9)]
u=np.zeros(34560,complex)
u[192*words.index((0,0,0,1,1,1))]=1
tape=u[:3840]
for i,V in enumerate(gates()):
    rows[i][i+1]=-1j*g[i]*V.getH()
    rows[i+1][i]=-1j*g[i]*V
    tape=V@tape
rows[8][8]=-k*identity(3840)/2
L=bmat(rows,format='csr')
out=expm_multiply(L,u,start=0,stop=6,num=4,traceA=-k*3840/2)
for t,x in zip([0,2,4,6],out):
    a=expm(t*A)[:,0]
    close(np.vdot(x,x),np.vdot(a,a))
    close(x[-3840:],a[-1]*tape)
    print('Deadline %d, capture probability %.10f'%(t,1-np.vdot(a,a).real))
for t in [12,24,48,96]:
    a=expm(t*A)[:,0]
    print('Deadline %d, capture probability %.10f'%(t,1-np.vdot(a,a).real))
print('The full endpoint amplitude factored into the scalar clock and the finished tape.')
