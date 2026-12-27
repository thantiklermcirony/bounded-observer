"""R240. Late-choice sign records, finite precision and elapsed proper time."""
from math import comb, exp, ceil, floor, log2, sqrt, cosh, sinh, tanh, pi
from itertools import product
import numpy as np


def integrated(y, dx):
    return np.r_[0., np.cumsum((y[1:]+y[:-1]) * (dx/2))]


def cell_tests():
    # C^5 pulses, smooth enough for this numerical demonstration.
    L = .6
    n, width, amplitude = 5, .6/5, .021
    N = 1024
    t = np.arange(n*N+1) * (width/N)
    x = np.arange(N)/N
    base = amplitude * np.sin(pi*x)**6
    speed = 6*pi*amplitude/width * np.cos(pi*x)*np.sin(pi*x)**5
    common = None
    for signs in product((-1, 1), repeat=n):
        f = np.r_[np.kron(signs, base), 0.]
        df = np.r_[np.kron(signs, speed), 0.]
        G = integrated(df**2/2, width/N)
        elapsed = integrated(np.exp(.75*t+G), width/N)
        if common is None:
            common = G, elapsed
        assert np.array_equal(G,common[0]) and np.array_equal(elapsed,common[1])
        assert tuple(np.sign(f[N//2::N])) == signs
        assert G[-1] >= 2*n*n*amplitude**2/L
    print("Five signs, 32 distinct words. All G and proper time histories matched.")
    print("G %.8f  normalized elapsed %.8f"%(G[-1],elapsed[-1]))


def arcs():
    # Minimize the turn energy between equally spaced zeroes and peaks.
    L = .6
    print("n  normalized turn/flat cost  raw-angle turn/flat  relative quadrature error")
    for n in (1,2,4,8,16):
        d = L/(2*n)
        m = .5
        x = m*d
        u = np.linspace(0,d,8193)
        f = np.sinh(m*u)/sinh(x)
        g = m*np.cosh(m*u)/sinh(x)
        num = n*integrated(g*g+(m*f)**2, d/(len(u)-1))[-1]
        exact = n*m/tanh(x)
        err = abs(num/exact-1)
        assert err < 1e-9
        assert abs(exact/(2*n*n/L)-x/tanh(x)) < 1e-12
        print("%2d    %.9f            %.9f      %.3g"%(n,x/tanh(x),L/(exp(L)-1),err))


def elapsed_cases():
    a = .75
    D = .8
    theta = sqrt(2*a)*D
    sharp = (cosh(theta)-1)/(2*a)
    print("Sharp normalized infimum over terminal rates for total variation .8: %.9f"%sharp)
    print("R    branch     L       G      elapsed      quadrature error")
    for R in (3.,6.,10.):
        U, V = R*exp(theta)-1, R*exp(-theta)-1
        assert V>0
        s = np.linspace(0,1,65537)
        x,y = 1+U*s,1+V*s
        A = np.sqrt(x*y)
        dA = A*(U/x+V/y)/2
        turn = (U/x-V/y)/(2*sqrt(2*a))
        for sign in (1,-1):
            du = (dA-sign*sqrt(U*V))/(2*a*A)
            assert np.min(du)>0
            def integral(fn):return integrated(fn,1/(len(s)-1))[-1]
            L, G = integral(du),integral(turn**2/(2*du))
            P = integral(A*du)
            expected=(R-1-sign*sqrt(U*V))/(2*a)
            assert abs(exp(a*L+G)/R-1) < 2e-8
            assert abs(integral(turn)-D)<2e-8
            assert abs(P-expected)<2e-8 and P>sharp
            print("%2d   %-5s    %.5f %.5f  %.8f   %.2g"%(
                R, 'min' if sign==1 else 'max', L, G, P, abs(P-expected)))


def run_archive(data, true_X, scale):
    # Encode timestamps with one-event delay. All indices in integer ticks.
    K = 1 << ceil(log2(max(2,16*scale)))
    N = K*K
    assert len(data)==N+1
    h = .25 # tolerance is one
    height=0
    stream=[]
    coarse=0
    count=0
    def pack(when,delta,direction):
        nonlocal coarse,count
        b=0
        while 4*(K>>b) > delta:
            b+=1
            assert b<=K.bit_length()-1
        c = when//K
        stream.extend([1]*(c-coarse)+[0])
        stream.extend([1]*b+[0])
        rem = (when%K)//(K>>b)
        stream.extend([(rem >> j)&1 for j in range(b)])
        stream.append(int(direction>0))
        coarse=c
        count+=1
    pending=None
    last=0
    for i,z in enumerate(data[1:],1):
        diff = z-height*h
        if abs(diff)>=h:
            direction=1 if diff>0 else -1
            height += direction
            if pending:
                when,delta,prev=pending
                pack(when,min(delta,i-when),prev)
            pending=(i,i-last,direction)
            last=i
    if pending:pack(*pending)
    assert count<=8*scale
    assert len(stream)<=K+88*scale+1e-8
    # Test decoding using the bit stream alone.
    bits=iter(stream)
    def unary():
        z=0
        while next(bits):z+=1
        return z
    c=0
    rec=np.zeros(N+1)
    for _ in range(count):
        c+=unary()
        b=unary()
        r=sum(next(bits)<<j for j in range(b))
        j=c*K+r*(K>>b)
        rec[j]+=h*(2*next(bits)-1)
    assert not list(bits)
    err=max(abs(np.cumsum(rec)-true_X))
    assert err<=19/32+1e-9
    return count,len(stream)+K.bit_length(),err


def archive_tests():
    rng=np.random.default_rng(8017)
    print("Online archive with input noise 1/32 and tolerance one")
    print("scale  trials  max events   max bits    max sample error")
    for scale in (4,8,16,32):
        K=16*scale
        N=K**2
        u=np.arange(N+1)/N
        trials=[]
        for i in range(24):
            if i==0:
                f = u
            elif i==1:
                f = np.zeros_like(u)
                f[:9] = np.arange(9)
                f[9:] = 8
            else:
                pts=rng.normal(size=i)
                f=np.r_[0.,np.cumsum(np.repeat(pts,ceil(N/i))[:N])]
            f*=scale/sqrt(N*sum(np.diff(f)**2))
            noisy=f+rng.choice([-1.,1.],N+1)/32
            trials.append(run_archive(noisy,f,scale))
        print("%4d    %2d      %4d         %4d        %.5f"%(
            scale,len(trials),*np.max(trials,axis=0)))


def shell():
    # Pure counting on exactly Q excitations, no fresh energy per query.
    print("Exact n-bit archive. Least excitation Q on a fixed number m of equal modes.")
    print("n      m=2       m=4   m=8   m=16")
    for n in (4,8,12,16,20):
        vals=[]
        for m in (2,4,8,16):
            lo=0
            hi=2**n
            while hi-lo>1:
                q=(lo+hi)//2
                if comb(m+q-1,q)>=2**n:hi=q
                else:lo=q
            assert comb(m+lo-1,lo)<2**n<=comb(m+hi-1,hi)
            vals.append(hi)
        print("%2d   %8d   %5d   %4d   %4d"%(n,*vals))


cell_tests()
arcs()
elapsed_cases()
archive_tests()
shell()


def receiver():
    # n commuting y rotations restricted to a degenerate 2**n sector.
    n=4
    j=np.array([[0.,-1.],[1.,0.]])
    def lift(op,k):
        return np.kron(np.eye(2**k),np.kron(op,np.eye(2**(n-k-1))))
    generators=[lift(j,k) for k in range(n)]
    read=[lift(np.array([[0.,1.],[1.,0.]]),k) for k in range(n)]
    states=[]
    for sign in product((-1,1),repeat=n):
        w=np.eye(2**n)[:,0]
        for k,b in enumerate(sign):
            a=b*pi/4
            w=np.cos(a)*w+np.sin(a)*(generators[k]@w)
            assert all(abs(w@g@w)<1e-14 for g in generators)
        states.append(w)
        assert max(abs(w@read[i]@w-sign[i]) for i in range(n))<1e-14
    assert np.max(abs(np.array(states)@np.array(states).T-np.eye(2**n)))<1e-13
    print("Real internal rotations: four-bit words orthogonal, zero mean generators.")
    print("n=8, A=.08, base exponent=1, excitation step=.01")
    print("m   Q     a      normalized elapsed infimum")
    for m,q in ((2,255),(4,10),(8,4),(16,3),(256,1)):
        assert comb(m+q-2,q-1)<256<=comb(m+q-1,q)
        a=1+q/100
        print("%3d %3d   %.2f    %.8f"%(m,q,a,(cosh(2*8*.08*sqrt(2*a))-1)/(2*a)))


receiver()


def shape_contrast():
    print("Three-trace statistic at L=2. Raw sine and minimizing shape.")
    L = 2.
    freq = pi/L
    u = np.linspace(.4, .4+L, 8193)
    t = freq*(u-u[0])
    st, ct = np.sin(t),np.cos(t)
    gap = L**2/(8*pi**2+L**2)
    assert (1.01/.99)**2<1+gap
    for b in (0,1):
        for a in (0.,.3,1.2):
            gain=np.exp(a*(.3*np.cos(4*t)+.1*u))
            logdiff=a*(-1.2*freq*np.sin(4*t)+.1)
            def cost(f,df):
                d=gain*(df+f*logdiff)
                return integrated(np.exp(-b*u)*d*d/2, u[1]-u[0])[-1]
            def contrast(f,df):
                Q=cost(f,df)
                total=cost(f*ct,df*ct-freq*f*st)+cost(f*st,df*st+freq*f*ct)
                expected=integrated(np.exp(-b*u)*(gain*f)**2,u[1]-u[0])[-1]*freq**2/2
                assert abs(total-Q-expected)<1.e-10
                return 2*Q/total-1
            raw=contrast(st,freq*ct)
            inv=np.exp(b*u/2)/gain
            opt=contrast(st*inv,(freq*ct+st*(b/2-logdiff))*inv)
            assert abs(opt-b*gap)<1.e-11 and raw>=opt-1.e-11
            print("b=%d  drift=%.1f  %.8f  %.8f"%(b,a,abs(raw),abs(opt)))
    print("Flat constant-gain sine and turn class separated at 1 percent relative error.")


shape_contrast()

