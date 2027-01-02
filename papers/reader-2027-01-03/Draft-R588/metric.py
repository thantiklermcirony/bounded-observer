"""R588. Direct record probabilities from matrix powers, no device or network.
Exact Gaussian integer tests below use complex128 as an integer pair. An explicit
magnitude bound keeps the arithmetic in the exact binary64 integer range.
"""
from fractions import Fraction as F
from math import factorial, comb, pi, sqrt
from itertools import product
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1]).astype(complex)
root = (0,0)
right = (1,0)
diag = (1,1)


def size2(a):
    s = np.trace(a.conj().T @ a)
    assert s.imag == 0 and s.real.is_integer() and s.real < 2**52
    return F(int(s.real), len(a))


def source(C, M, side=10, defect=''):
    """Periodic two-dimensional model, positive hoppings 1 and 2."""
    xs = list(product(range(side), repeat=2))
    cols = {x:{} for x in xs}
    for i,j in xs:
        x = i,j
        cols[x][x] = C + (-1)**(i+j)*M
        for u, a in enumerate([1,2]):
            y = ((i+(u==0))%side, (j+(u==1))%side)
            T = 1j*a*(-1)**(i*u)*I
            if defect=='unequal' and x==root and u==0:
                T = 1j*np.diag([1,2])
            if defect=='corner' and x==root and u==0:
                T = -T
            if defect=='straight' and i==1 and u==0:
                T = 2*T
            cols[x][y] = T
            cols[y][x] = T.conj().T
    if defect=='onsite':
        cols[right][right] = cols[right][right] + X
    return cols


def powers(H,x,n):
    """Return the blocks (H^k)[y,x], k=0..n."""
    rows = [{x:I}]
    for _ in range(n):
        col = {}
        for y,v in rows[-1].items():
            for z,T in H[y].items():
                col[z] = col.get(z,0) + T@v
        rows.append(col)
    return rows


def blocks(rows,y):
    return [(-1j)**k*v.get(y, 0*I) for k,v in enumerate(rows)]


def multiply(a,b):
    return [sum(comb(k,i)*a[i]@b[k-i] for i in range(k+1))
            for k in range(min(len(a),len(b)))]


def probability(a):
    p = multiply([v.conj().T for v in a], a)
    out=[]
    for k,v in enumerate(p):
        r=np.trace(v)
        assert r.imag==0 and r.real.is_integer() and abs(r.real)<2**52
        out.append(F(int(r.real), len(v)*factorial(k)))
    return out


def read(H,y=right,x=root):
    """Start mixed at x, measure y after t. Also keep joint return via y."""
    forward = blocks(powers(H,x,8),y)
    backward = blocks(powers(H,y,8),x)
    return probability(forward),probability(multiply(backward,forward))


def infer(p,b,weights,i):
    r=weights[i]
    lam=2*sum(weights)+r
    mu=lam*lam+2*sum(q*q for q in weights)-r*r
    assert p[2]==r and b[4]==r*r
    M2=-3*p[4]/r-lam
    U=b[8]/r**2-2*p[6]/r
    M4=9*U-lam*lam-2*lam*M2
    obstruction=90*(p[6]/r-F(2,5)*U-F(mu-lam*lam,60))
    return M2,M4,obstruction


def exact():
    # Complex integer entry l1 row sums <= 18 in all tests. The coefficient of
    # |U_xy(t) U_yx(t)|^2 at order k times k! is bounded by 2*(4*18)^k.
    assert 2*72**8 < 2**52
    def check(H):
        for col in H.values():
            norm=sum(np.max(np.sum(abs(T.real)+abs(T.imag),axis=0)) for T in col.values())
            assert norm<=18
    first=source(0*X,I-Z)
    second=source(X-Y,X+Y)
    check(first)
    check(second)
    f=powers(first,root,6)
    s=powers(second,root,6)
    for y in first:
        assert probability(blocks(f,y))==probability(blocks(s,y))
    print('100 final positions agree through degree 6')
    for name,H in [('commuting',first),('changing',second)]:
        p,b=read(H)
        print(name,'p2 p4 p6 b4 b8',p[2],p[4],p[6],b[4],b[8],
              '| M2 M4 defect',*infer(p,b,[1,4],0))
    a=read(first)
    b=read(second)
    assert a[1][8]-b[1][8]==F(4,9)
    assert infer(*a,[1,4],0)==(2,8,0)
    assert infer(*b,[1,4],0)==(2,4,16)
    tests=0
    for u,v,w in product([-1,0,1],repeat=3):
        C=I+u*X-v*Y+w*Z
        M=v*I+w*X+u*Y+Z
        H=source(C,M)
        check(H)
        truth=(size2(M),size2(M@M),size2(C@M-M@C))
        for j,y in enumerate([right,(0,1)]):
            assert infer(*read(H,y),[1,4],j)==truth
            tests+=1
    print('exact directed edge reconstructions',tests)
    ds=[]
    for fault in ['unequal','corner','straight','onsite']:
        H=source(0*X,Z,defect=fault)
        check(H)
        p,b=read(H)
        d,_=read(H,diag)
        t,_=read(H,(2,0))
        r={'unequal':b[4]-p[2]**2, 'corner':d[4],
           'straight':4*t[4]-p[2]**2,'onsite':d[6]}[fault]
        assert r>0
        ds.append(r)
    print('failures return, corner, straight, intermediate potential',*ds)


def certified_return(H):
    # Exact integer Taylor polynomial at t=5 for exp(-itH) at the launch site.
    # Column sums bound ||H|| since H is Hermitian.
    colnorm=max(sum(np.max(np.sum(abs(T.real)+abs(T.imag),axis=0)) for T in col.values())
                for col in H.values())
    assert colnorm<=10
    n=160
    src=list(H); dim=len(src)*2
    A=np.zeros((dim,dim),complex)
    for i,x in enumerate(src):
        for y,v in H[x].items():
            j=src.index(y)
            A[2*j:2*j+2,2*i:2*i+2]=v
    assert np.array_equal(A,A.conj().T) and src[0]==root
    edges=[]
    for j,k in zip(*np.nonzero(A)):
        q=-1j*A[j,k]
        assert q.real.is_integer() and q.imag.is_integer()
        edges.append((int(j),int(k),int(q.real),int(q.imag)))
    total=0
    for i in range(2):
        x=[0]*dim; y=[0]*dim; x[i]=1
        u=[0,0];v=[0,0]
        weight=factorial(n)
        for k in range(n+1):
            for j in range(2):
                u[j]+=weight*x[j];v[j]+=weight*y[j]
            if k==n:break
            assert (weight*5)%(k+1)==0
            weight=(weight*5)//(k+1)
            a=[0]*dim;b=[0]*dim
            for j,l,c,d in edges:
                a[j]+=c*x[l]-d*y[l];b[j]+=c*y[l]+d*x[l]
            x,y=a,b
        total+=sum(z*z for z in u+v)
    p=F(total,2*factorial(n)**2)
    tail=F(50**(n+1),factorial(n+1))
    err=2*tail+tail**2
    assert err<F(1,10**12)
    e,U=np.linalg.eigh(A)
    prob=np.linalg.norm((U[:2]*np.exp(-5j*e))@U[:2].conj().T)**2/2
    assert abs(float(p)-prob)<1e-11
    return p,err


def decide():
    a,e=certified_return(source(0*X,I-Z))
    b,f=certified_return(source(X-Y,X+Y))
    u=F(6431,100000);v=F(20142,100000)
    assert a+e<u and b-f>v
    print('time 5, exact Taylor comparison checked against direct diagonalization')
    print('return %.9f versus %.9f'%(float(a),float(b)))
    for n,k,eta in [(150,18,F(0)),(225,27,F(1,100))]:
        def tail(p):
            return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
        left=tail(u+eta); right=1-tail(v-eta)
        assert max(left,right)<F(1,100)
        print('trials',n,'threshold',k,'tolerance',eta,
              'risks %.8f %.8f'%(float(left),float(right)))


def thermal():
    # An independent dense-matrix check in an open box. The asymptotic
    # high-temperature proof uses a bound, never cancellation of log determinants.
    rng=np.random.default_rng(588)
    def unit():
        q,r=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))
        return q
    d=3
    nodes=list(product(range(3),repeat=2))
    loc={x:slice(i*d,i*d+d) for i,x in enumerate(nodes)}
    def box(mix_edges, mix_sites):
        E=np.eye(3,dtype=complex)
        A=np.zeros((d*len(nodes),)*2,complex)
        total=0.
        for i,j in nodes:
            x=i,j
            q=unit() if mix_sites else E
            A[loc[x],loc[x]]=(-1)**(i+j)*q@np.diag([1.,0.,-0.5])@q.conj().T
            for u in range(2):
                y=(i+(u==0),j+(u==1))
                if y not in loc:continue
                t=(unit() if mix_edges else E)*1j*(-1)**(i*u)
                A[loc[y],loc[x]]=t;A[loc[x],loc[y]]=t.conj().T
        def get(y,x):return A[loc[y],loc[x]]
        for i,j in nodes:
            x=(i,j);a=(i+1,j);b=(i,j+1);z=(i+1,j+1)
            for y in [a,b]:
                if y in loc:
                    total+=2*np.linalg.norm(get(y,y)@get(y,x)+get(y,x)@get(x,x))**2/d
            if z in loc:
                total+=4*np.linalg.norm(get(z,a)@get(a,x)+get(z,b)@get(b,x))**2/d
        return np.linalg.eigvalsh(A),total
    ref,zero=box(False,False)
    assert zero==0
    for flags in [(False,True),(True,False),(True,True)]:
        e,s=box(*flags)
        assert s>0
        assert abs(sum(e**2)-sum(ref**2))<1e-10
        assert abs((sum(e**4)-sum(ref**4))/d-s)<1e-9
        gain=lambda v:np.logaddexp(.05*v,-.05*v).sum()/d
        assert gain(ref)>gain(e)
    print('3 open-box fourth-moment identities, positive pressure gains at beta 0.1')
    L=5; beta=1e-7
    assert beta*L<=1/8 and 2*6**5*(beta*L)**6<beta**4/96
    print('conservative analytic temperature test passes at beta',beta,'for L=5, a_i=Mmax=1')


def continuum():
    c=[2,4];m=2.
    for h in [1.,.25,.0625,.015625]:
        axis=sqrt(c[0]**2+h*h*m*m)-h*m
        angle=np.linspace(0,pi/2,100001)
        v=c[0]**2*np.sin(angle)*np.cos(angle)/np.hypot(m*h,c[0]*np.sin(angle))
        assert abs(axis-max(v))<1e-8
        print('spacing %.6f | axis speeds mass 0, 2: %.6f %.6f'%(h,c[0],axis))
    print('diagonal support %.7f | commuting hopping %.7f'%(np.linalg.norm(c),sum(c)))



def allocation():
    N=6
    nu=F(2*(N-1),N); B=F(2,N)*(1-F(2,N))+2*(1-F(2,N))
    A=nu**2+B/2
    assert nu/A==F(15,32)
    def F4(m,r,s):
        return m**4+2*nu*m**2*(r+s)+nu**2*(r+s)**2+B*(r*r+s*s)
    def dense(m,r,s):
        H=np.zeros((N*N,N*N),complex)
        for i,j in product(range(N),repeat=2):
            x=i+N*j
            H[x,x]=(-1)**(i+j)*m
            if i+1<N:
                H[x+1,x]=1j*sqrt(r)
            if j+1<N:
                H[x+N,x]=1j*(-1)**i*sqrt(s)
        H=H+np.tril(H,-1).conj().T
        return np.linalg.eigvalsh(H)
    for m,r,s in [(0,1,2),(2,0,1),(2,4,0),(2,2,3),(0,2,2)]:
        e=dense(m,r,s)
        assert abs(np.mean(e**4)-float(F4(m,r,s)))<1e-10
    # Direct finite-budget tests. The exact minimizer belongs to the grid.
    for R in [F(1,2),F(1),F(4)]:
        rates=[R+min(R,F(15,16)),R-min(R,F(15,16))]
        both=lambda x:F4(0,x/2,x/2)+F4(2,R-x/2,R-x/2)
        assert min((both(F(j,16)),F(j,16)) for j in range(int(32*R)+1))[1]==rates[0]
        print('N=6 | total',R,'| optimal mass 0, 2 budgets',*rates)
    # Finite temperature cross-check on the same 6 x 6 box, scalar pi links.
    # Compare the selected fourth-moment allocation to equal sharing.
    def pressure(z):
        return sum(np.mean(np.logaddexp(.05*e,-.05*e)) for e in
                   [dense(0,z/2,z/2),dense(2,1-z/2,1-z/2)])
    assert pressure(31/16)>pressure(1.)
    print('budget 1 | positive log partition gain at beta 0.1: %.10f'%(pressure(31/16)-pressure(1.)))
    for N in [10,100,1000]:
        h=1/sqrt(N)
        nu=2-2/N
        A=nu**2+(2/N+2)*(1-2/N)/2
        print('fourth-moment optimizers N=%d h=1/sqrt(N) speeds %.7f %.7f'%(
            N,sqrt(2*(1+2*nu/(A*N))),sqrt(2*(1-2*nu/(A*N)))))



def folded():
    # Full position matrix after an independent unitary change of bases at
    # every site. Compare to multiplicities in the reduced momentum zone.
    rng=np.random.default_rng(162)
    H=source(0*X, I-Z)
    dim=2*len(H)
    mat=np.zeros((dim,dim),complex)
    slots={x:slice(2*j,2*j+2) for j,x in enumerate(H)}
    bases={}
    for x in H:
        bases[x]=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    for x in H:
        for y,T in H[x].items():
            mat[slots[y],slots[x]]=bases[y]@T@bases[x].conj().T
    energies=[]
    for m,i,j in product([0,2],range(5),range(5)):
        r=sqrt(m*m+4*np.sin(i*pi/5)**2+16*np.sin(j*pi/5)**2)
        energies.extend([r,r,-r,-r])
    e,v=np.linalg.eigh(mat)
    assert max(abs(e-np.sort(energies)))<1e-11
    for t in [.125,.625,1.375]:
        U=(v*np.exp(-1j*t*e))@v.conj().T
        q=np.linalg.norm(U[slots[root],slots[right]]@U[slots[right],slots[root]])**2/2
        # Independent reduction via spectral sine ratio for each rest label.
        guess=0.
        for m in [0,2]:
            # K multiplies by 2 sin(kx). Right displacement selects e^(ikx).
            amp=0j
            for i,j in product(range(10),repeat=2):
                k=i*pi/5
                w=sqrt(m*m+4*np.sin(k)**2+16*np.sin(j*pi/5)**2)
                amp+=np.exp(1j*k)*(-2j*np.sin(k))*np.sinc(t*w/pi)*t/100
            guess+=abs(amp)**4/2
        assert abs(guess-q)<1e-11
    print('all 200 eigenvalues and 3 joint hop probabilities reproduced after independent local rotations')


if __name__=='__main__':
    exact()
    decide()
    thermal()
    folded()
    continuum()
    allocation()
