"""Two sampling intervals. Construct a three-field chain whose modes
overlap on both grids. The decoder sees integrated endpoint readings."""
from functools import lru_cache
from mpmath import mp
mp.dps=70
pi=mp.pi
h,l=2*pi,2*pi/mp.sqrt(2)
tol=mp.mpf('1e-40')

def make_chain(freq):
    # Orthonormalize 1,x,x^2 on the three eigenvalues to obtain a physical
    # tridiagonal matrix with equal spectral probabilities at the first site.
    D=mp.diag([w*w for w in freq])
    cols=[]
    q=mp.matrix([1]*len(freq))
    for _ in freq:
        for z in cols:q-=z*(z.T*q)[0]
        q/=mp.norm(q)
        cols.append(q)
        q=D*q
    U=mp.matrix([list(z) for z in cols])
    M=U*D*U.T
    assert M[0,1]>0 and M[1,2]>0 and abs(M[0,2])<tol
    M[0,2]=M[2,0]=0
    return M

def bench(M):
    C=mp.matrix(7)
    C[:3,3:6]=mp.eye(3)
    C[3:6,:3]=-M
    C[6,0]=1
    e=mp.matrix(7,1)
    e[3]=1
    @lru_cache(None)
    def integral(j,k):
        # This zero spatial mode is real. J(-t)=J(t).
        return (mp.expm(C*abs(h*j+l*k))*e)[6]
    def m(j,k):
        return (integral(j+1,k)+integral(j-1,k)+integral(j,k+1)
                +integral(j,k-1)-4*integral(j,k))/2
    return m

def grid(f):
    r=0
    while True:
        r+=1
        T=mp.matrix([[f(j-i) for j in range(r)] for i in range(r)])
        rhs=mp.matrix([f(r-i) for i in range(r)])
        a=mp.lu_solve(T,-rhs)
        if abs(f(0)+(rhs.H*a)[0])<tol:break
        assert r<15
    C=mp.matrix(r)
    for j in range(r):
        if j+1<r:C[j,j+1]=1
        C[r-1,j]=-a[j]
    points=mp.eig(C,left=False,right=False)
    return points,mp.matrix([[z**j for z in points] for j in range(r)])

def decode(m):
    x,U=grid(lambda j:m(j,0))
    y,V=grid(lambda k:m(0,k))
    H=mp.matrix([[m(j,k) for k in range(len(y))] for j in range(len(x))])
    W=U**-1*H*(V.T)**-1
    print('Distinct phases on each grid',len(x),len(y))
    found=[]
    for i,z in enumerate(x):
        for j,w in enumerate(y):
            wt=W[i,j]
            if abs(wt)<tol:continue
            assert mp.re(wt)>0 and abs(mp.im(wt))<tol
            def candidates():
                yield 0
                r=1
                while True:
                    yield r
                    yield -r
                    r+=1
            for k in candidates():
                omega=(mp.arg(z)+2*pi*k)/h
                if abs(mp.exp(mp.j*l*omega)-w)<tol:break
                assert abs(k)<100  # test guard for this example only
            R=omega*wt/(2-mp.re(z)-mp.re(w))
            found.append((omega,R))
    return sorted(found,key=lambda p:p[0])

if __name__=='__main__':
    freq=[mp.mpf(1),mp.sqrt(2),1+mp.sqrt(2)]
    M=make_chain(freq)
    modes=decode(bench(M))
    target=sorted(freq+[-w for w in freq])
    assert len(modes)==6
    for (w,R),exact in zip(modes,target):
        assert abs(w-exact)<tol and abs(6*exact*R-1)<tol
    print('Paired frequencies',' '.join('%.8f'%float(w) for w,R in modes))
    print('Six poles, phase pairs distinct. Frequencies and residues within 1e-40.')
    print('No uniform stability. For m=1 high frequency L, |y| <= 1/L and |J| <= 2/L^2.')
