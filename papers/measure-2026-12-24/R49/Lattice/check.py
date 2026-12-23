"""Two components, two spatial sites. Fixed-N Fock evolution in hbar=g=1.

The common 2N term is omitted. Requires only NumPy and the standard library.
"""
from math import comb, log, pi, sin, cos, sqrt, factorial, isqrt
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


class Dimer:
    def __init__(self, n, eta=1.):
        self.n, self.eta = n, eta
        # tuples in order L0, L1, R0, R1
        states = [(a,b,n-k-a,k-b) for k in range(n+1)
                  for a in range(n-k+1) for b in range(k+1)]
        ix = {row:i for i,row in enumerate(states)}
        self.size = size = len(states)
        assert size==comb(n+3,3)
        self.rows = states
        self.Hop = np.zeros((size,size))
        self.A = np.zeros_like(self.Hop)
        self.f = np.zeros(size)
        self.L = np.zeros(size)
        self.z = np.zeros(size)
        self.qleft = np.zeros(size)
        def potential(a,b):
            q = (b-a)/2
            return (a+b+q)**2+eta*q*q
        for i,row in enumerate(states):
            a,b,c,d = row
            self.z[i] = 2*(b+d)-n
            self.L[i] = (a+b)/n
            self.qleft[i] = (b-a)/2
            self.f[i] = potential(a,b)+potential(c,d)
            for source,target,mat in ((0,2,self.Hop),(1,3,self.Hop),
                                      (0,1,self.A),(2,3,self.A)):
                if row[source]:
                    moved = list(row)
                    moved[source] -= 1
                    moved[target] += 1
                    mat[ix[tuple(moved)],i] = sqrt(row[source]*(row[target]+1))
        self.Hop += self.Hop.T.copy()
        self.blocks = [np.flatnonzero(self.z==2*k-n) for k in range(n+1)]
        # Columns give each k sector's bonding state.
        r = np.zeros((size,n+1))
        for i,(a,b,c,d) in enumerate(states):
            r[i,b+d] = sqrt(comb(a+c,a)*comb(b+d,b)/2**n)
        self.bond = r
        assert np.max(abs(self.Hop@r-n*r)) < 1e-12
        assert np.max(abs(self.Hop*self.z[:,None]-self.Hop*self.z))==0
        assert np.max(abs(r.T@r-np.eye(n+1)))<1e-12
        q = np.arange(n+1)-n/2
        proj = (n*n/2+(5+eta)*n/8)+(n+1)*q+(1+eta)*q*q/2
        assert np.max(abs(r.T@(self.f[:,None]*r)-np.diag(proj)))<1e-10
        self.projected = proj

    def state(self,p):
        # Independent spin + on each particle, probability p at the left site.
        n = self.n
        ans = np.array([sqrt(comb(n,b+d)*comb(a+c,a)*comb(b+d,b)*
                             p**(a+b)*(1-p)**(c+d)/2**n)
                        for a,b,c,d in self.rows])
        assert abs(ans@ans-1)<1e-13
        return ans

    def evolve(self,J,psi,t):
        out = np.zeros(self.size,dtype=complex)
        for ids in self.blocks:
            h = np.diag(self.f[ids])-J*self.Hop[np.ix_(ids,ids)]
            # Moving the zero by JN removes the rapid bonding phase.
            vals,axes = np.linalg.eigh(h+J*self.n*np.eye(len(ids)))
            out[ids] = axes@(np.exp(-1j*vals*t)*(axes.T@psi[ids]))
        self.validate(psi,out,J)
        return out

    def validate(self,psi,out,J):
        def energy(v):
            return np.vdot(v,self.f*v-J*(self.Hop@v))
        assert abs(energy(psi)-energy(out))<1e-9*(1+J)
        assert abs(np.vdot(out,out)-1)<1e-12
        for ids in self.blocks:
            assert abs(np.linalg.norm(out[ids])-np.linalg.norm(psi[ids]))<1e-12

    def measure(self,v,theta,unconditional=True):
        n = self.n
        a = np.exp(-1j*theta)*(self.A@v)
        b = np.exp(1j*theta)*(self.A.T@v)
        x,y,z = a+b,1j*(b-a),self.z*v
        norm2 = lambda u: float(np.vdot(u,u).real)
        C = float(np.vdot(y,z).real/n)
        R = (norm2(x)+.6*(norm2(y)-norm2(z))+1.6*C*n-n*n)/n
        if unconditional:
            assert abs(norm2(z)-n)<1e-10
        return C,R

    def extra(self,v):
        return (float(self.L@abs(v)**2),float(self.qleft@abs(v)**2),
                1-float(np.linalg.norm(self.bond.T@v)**2))

    def projected_state(self,t):
        return self.state(.5)*np.exp(-1j*t*self.projected[((self.z+self.n)/2).astype(int)])


def spin_only(n,t,eta=1.):
    phi=(1+eta)*t/2
    yz=sin(phi)*cos(phi)**(n-2)
    yy=(1-cos(2*phi)**(n-2))/2
    return (n-1)*yz,(n-1)*(1.6*yz-.4*yy)


def frozen(n,t,p):
    # eta=1 only. Average the exact spectator phase at J=0.
    u = np.exp(4j*t)-1
    return (n-1)*np.imag(np.exp(-1j*(n-1)*t)*
                sum(r*r*u/2*(1+r*u/2)**(n-2) for r in (p,1-p)))


def gravity(n,lo,order=36):
    # Separate analytic comparator with h^2=1+2z+2 x z^2+2 z^2(x-1/2)^2.
    t,w=np.polynomial.legendre.leggauss(order)
    z=(1+lo+(1-lo)*t)/2
    x=np.arange(n)[:,None]/n
    y=x+1/n
    h=lambda u:np.sqrt(1+2*z+2*u*z**2+2*z**2*(u-.5)**2)
    theta=4*log(2/(1+lo))
    steps=(8*(x+y)/(h(x)+h(y)))@(w*(1-lo)/2)
    a,b=steps[:-1]-theta,steps[1:]-theta
    p=np.array([comb(n-2,j)/2**(n-2) for j in range(n-1)])
    return float((n-1)*p@((np.sin(b)-np.sin(a))/2))


def angle():
    # 4 log(4/3) by atanh(1/7). Tail bounded by a geometric sum.
    a=sum(F(8,(2*j+1)*7**(2*j+1)) for j in range(16))
    assert F(8*49,48*33*7**33)<F(1,10**26)
    return a


def exact_transport(eta):
    """Integer Taylor calculation in a nonorthonormal creation basis.

    No eigensolver, square roots or floating-point arithmetic in the bounds.
    """
    n,J=6,8
    rows=[(a,b,c,n-a-b-c) for a in range(n+1)
          for b in range(n-a+1) for c in range(n-a-b+1)]
    ix={row:i for i,row in enumerate(rows)}
    metric=[factorial(a)*factorial(b)*factorial(c)*factorial(d) for a,b,c,d in rows]
    initial=[comb(n,b) if c+d==0 else 0 for a,b,c,d in rows]
    size=len(rows)
    def move(pairs):
        entries=[]
        for i,row in enumerate(rows):
            for src,dst in pairs:
                if row[src]:
                    dest=list(row)
                    dest[src]-=1
                    dest[dst]+=1
                    entries.append((ix[tuple(dest)],i,row[src]))
        return entries
    hop=move(((0,2),(2,0),(1,3),(3,1)))
    inc=move(((0,1),(2,3)))
    dec=move(((1,0),(3,2)))
    # The -7k term applies the known rotation on the state.
    assert eta in (1,3)
    diag=[((a+b)**2+(c+d)**2)//2+2*(b*b+d*d)-7*(b+d) if eta==1
          else a*a+c*c+3*(b*b+d*d)-7*(b+d) for a,b,c,d in rows]
    def apply(v):
        y=[u*w for u,w in zip(diag,v)]
        for i,j,r in hop:
            y[i]-=J*r*v[j]
        return y
    p,q=164389755686732,10**15
    assert abs(F(p,q)-angle()/7)<F(1,10**16)
    assert p*6<q and F(33**141,factorial(141))<F(1,10**28)
    total=1
    real=initial.copy()
    imag=[0]*size
    col=initial
    for j in range(1,141):
        col=[p*z for z in apply(col)]
        scale=q*j
        total*=scale
        real=[z*scale for z in real]
        imag=[z*scale for z in imag]
        part=imag if j%2 else real
        sign=(1,-1,-1,1)[j%4]
        for i in range(size):
            part[i]+=sign*col[i]
    # Pairs of integer arrays stand for complex vectors.
    den=total**2*factorial(n)*2**n
    def inner(u,v):
        return F(sum(m*(a*c+b*d) for m,a,b,c,d in
                     zip(metric,u[0],u[1],v[0],v[1])),den)
    def mul(terms,v):
        out=[[0]*size for _ in range(2)]
        for i,j,r in terms:
            for s in (0,1):
                out[s][i]+=r*v[s][j]
        return out
    v=real,imag
    assert abs(inner(v,v)-1)<F(1,10**26)
    r,l=mul(inc,v),mul(dec,v)
    x=[[a+b for a,b in zip(u,w)] for u,w in zip(r,l)]
    y=([a-b for a,b in zip(r[1],l[1])],[b-a for a,b in zip(r[0],l[0])])
    z=[[(b+d-a-c)*s for (a,b,c,d),s in zip(rows,u)] for u in v]
    C=inner(y,z)/n
    R=(5*inner(x,x)+3*(inner(y,y)-inner(z,z))+8*inner(y,z))/(5*n)-n
    def mean(f):
        return F(sum(f(a,b,c,d)*w*(u*u+t*t) for (a,b,c,d),w,u,t in
                     zip(rows,metric,real,imag)),den)
    vals=[mean(lambda a,b,c,d:c+d)/n,mean(lambda a,b,c,d:int(c+d>=4)),
          mean(lambda a,b,c,d:b-a)/2,C,R]
    # Number cuts commute with each global internal rotation.
    for threshold in (4,6):
        keep=[int(c+d>=threshold) for a,b,c,d in rows]
        def keepmean(u,v):
            return inner([[a*b for a,b in zip(keep,s)] for s in u],v)
        mass=keepmean(v,v)
        assert mass>F('.50')
        if threshold==6:
            vals.append(mass)
        vals.extend([keepmean(y,z)/(n*mass),
                     (5*keepmean(x,x)+3*(keepmean(y,y)-keepmean(z,z))+
                      8*keepmean(y,z))/(5*n*mass)-n])
    # The exact dynamics differ by <1e-11 in each entry, see the proof.
    target=[852768420,885738931,207803787,895301391,588484465,
            852601273,769804162,541545942,854027942,978263303]
    if eta==3:
        target=[827278034,857866567,261175420,1146899476,207421171,
                1211197028,713943491,506905408,1270266913,1309976779]
    assert len(vals)==len(target)
    for a,val in zip(target,vals):
        assert F(100*a+1,10**11)<val<F(100*a+99,10**11)
    def show(a):return "%d.%09d"%divmod(a,10**9)
    print("eta=%d. Exact enclosures [a,a+1e-9]. Right fraction, right majority, left q, C, R"%eta)
    print("a ="," ".join(show(a) for a in target[:5]))
    print("C and R given a right majority, all-right probability, C and R given all right")
    print("a ="," ".join(show(a) for a in target[5:]))
    return np.array([float(v) for v in vals])


def finite_gap():
    """Enclose a second, spatially symmetric comparison at N=32,z_f=1/2."""
    n,M,S=32,16384,10**14
    t=angle()/(n+1)
    assert F(348,10000)<t<F(349,10000)
    # sin(t)>=t-t^3/6, cos(t)>=1-t^2/2.
    a,b=F(348,10000),F(349,10000)
    assert (n-1)*(a-b**3/6)*(1-b*b/2)**(n-2)>F('1.058')
    beta=56
    assert (2*beta)**2>=25*comb(n,2)
    gamma=4*10**5-40
    assert (n+2)**2*F(4*beta**2,gamma**2)*(1+b*b*beta**2)<F('.022')**2
    # Enclose the gravitational integral with right and left rectangles.
    # h(z,k/n)^2=1+2z+(1/2+2k^2/n^2)z^2, z=j/(2M).
    denominator=2*n*n*(2*M)**2
    upper=[0]*n
    lower=[0]*n
    for j in range(M,2*M+1):
        c=denominator+2*n*n*4*M*j
        roots=[isqrt((c+(n*n+4*k*k)*j*j)*S*S//denominator) for k in range(n+1)]
        for k in range(n):
            # Here 8(x+y)=(2k+1)/4. Round each integrand to units 1/S.
            num=(2*k+1)*S*S
            s=roots[k]+roots[k+1]
            if j>M:
                lower[k]+=num//(4*(s+2))
            if j<2*M:
                upper[k]+=num//(4*s)+1
    # sine monotone on the actual residual interval. Use 37th-order expansion.
    def sn(v):
        assert abs(v)<F('1.49')
        return sum((-1)**j*v**(2*j+1)/factorial(2*j+1) for j in range(19))
    err=F(1,10**24)
    assert F(3,2)**38/factorial(38)+F(1,10**26)<err
    lows=[sn(F(x,2*M*S)-angle())-err for x in lower]
    highs=[sn(F(x,2*M*S)-angle())+err for x in upper]
    weights=[F((n-1)*comb(n-2,j),2**(n-1)) for j in range(n-1)]
    lo=sum(w*(a-b) for w,a,b in zip(weights,lows[1:],highs))
    hi=sum(w*(a-b) for w,a,b in zip(weights,highs[1:],lows))
    assert F('.99')<lo<hi<F('1.001')
    print("N=32 bounds, C in (0.990,1.001) for gravitational comparator,")
    print("C > 1.036 for the bonding input at J>=100000.")


def checks():
    exact=exact_transport(1)
    other=exact_transport(3)
    finite_gap()
    for n in range(2,11):
        for eta in (0.,1.,2.):
            dimer=Dimer(n,eta)
            for t in (.031,pi/4,.41):
                proj=dimer.projected_state(t)
                assert max(abs(np.subtract(dimer.measure(proj,(n+1)*t),
                                           spin_only(n,t,eta))))<2e-11
                if eta==1:
                    for p in (.5,.75,1.):
                        v=dimer.evolve(0,dimer.state(p),t)
                        assert abs(dimer.measure(v,(n+1)*t)[0]-frozen(n,t,p))<2e-11
    print("81 projected spin formulas and 81 exact frozen-site formulas passed.")
    n=6
    model=Dimer(n)
    theta=4*log(4/3)
    t=theta/(n+1)
    alt=Dimer(n,3)
    y=alt.evolve(8,alt.state(1.),t)
    filtered=[alt.L<.5,alt.L==0]
    pm,pa=[np.linalg.norm(y[mask])**2 for mask in filtered]
    vals=[1-alt.extra(y)[0],pm,alt.extra(y)[1],*alt.measure(y,theta),
          *alt.measure(y*filtered[0]/sqrt(pm),theta,False),pa,
          *alt.measure(y*filtered[1]/sqrt(pa),theta,False)]
    assert np.max(abs(other-vals))<1e-11
    print("N=6 balanced phase %.10f, time %.10f" % (theta,t))
    print("  p     J   right mean   right majority   left q       C          R        outside bond")
    for p in (1.,.75,.5):
        for J in (0,1,8,32,4096):
            out=model.evolve(J,model.state(p),t)
            C,R=model.measure(out,theta)
            left,ql,leak=model.extra(out)
            majority=float(np.linalg.norm(out[model.L<.5])**2)
            print("%4.2f %5d %12.8f %14.8f %11.7f %10.7f %10.7f %12.8f"%
                  (p,J,1-left,majority,ql,C,R,leak))
            if p==1 and J==8:
                vals=[1-left,majority,ql,C,R]
                for mask in (model.L<.5,model.L==0):
                    mass=np.linalg.norm(out[mask])**2
                    if np.array_equal(mask,model.L==0):
                        vals.append(mass)
                    vals.extend(model.measure(mask*out/sqrt(mass),theta,False))
                assert np.max(abs(exact-vals))<1e-11
    print("Stressed bonding input t=pi/4. C at J=0 and J=4096, projected C")
    vals=[]
    for J in (0,4096):
        out=model.evolve(J,model.state(.5),pi/4)
        vals.append(model.measure(out,7*pi/4)[0])
    print("%.9f %.9f %.9f"%(*vals,spin_only(6,pi/4)[0]))
    assert abs(vals[0]+5*sqrt(2)/64)<1e-12 and vals[1]>.8
    print("Matched phase, symmetric initial orbital, z_f=1/2")
    print("    N    matter projection C     gravitational comparator C")
    for n in (2,4,6,8,10,16,32,64,256,1024):
        alt=gravity(n,.5)
        assert abs(alt-gravity(n,.5,48))<1e-11
        print("%5d        %.10f              %.10f"%
              (n,spin_only(n,theta/(n+1))[0],alt))
    print("limit        %.10f              %.10f"%(theta,4/1.5-1/1.5**2-7/4+theta/2))


if __name__=="__main__":
    checks()
