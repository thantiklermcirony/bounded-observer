"""One real scalar. Exact integer mode choices, transverse stress and temporal
isolation, followed by a numerical rest-clock reconstruction. Python + NumPy.
"""
from itertools import product, combinations_with_replacement
from math import gcd
from fractions import Fraction
import numpy as np

directions=[
    (1,0,-3,-3),(2,-1,0,2),(3,-3,-1,-1),(2,3,-3,2),(2,-2,-1,3),
    (3,0,-1,-3),(1,0,3,2),(2,3,-1,0),(1,-2,3,-3),(2,1,-2,2)]
G=(1,-1,-1,-1)

def dot(x,y):
    return sum(s*a*b for s,a,b in zip(G,x,y))

def times(t,x):
    return tuple(t*a for a in x)

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def twice(p,q):
    """Twice the cosine coefficient for plus signs."""
    return [[p[i]*q[j]+q[i]*p[j]-(i==j)*G[i]*dot(p,q)
             for j in range(4)] for i in range(4)]

def flat(t):
    return [t[i][j] for i,j in combinations_with_replacement(range(4),2)]

def trace(t):
    return sum(G[i]*t[i][i] for i in range(4))

def tracefree(t):
    return [[4*t[i][j]-(i==j)*G[i]*trace(t)
             for j in range(4)] for i in range(4)]

def rank(rows):
    pivots={}
    for row in rows:
        w=list(map(Fraction,row))
        for i in sorted(pivots):
            if w[i]:w=[a-w[i]*b for a,b in zip(w,pivots[i])]
        k=next((i for i,a in enumerate(w) if a),None)
        if k is not None:pivots[k]=[a/w[k] for a in w]
    return len(pivots)

def candidates(d):
    D2=-dot(d,d)
    C=set()
    for a in range(1,7):
        for x in product(range(-a,a+1),repeat=3):
            r=(a,)+x
            if dot(r,r) or gcd(*r)!=1 or dot(r,d)<=0:continue
            w=2*dot(r,d)
            b=gcd(w,D2)
            q=times(D2//b,r)
            p=sub(q,times(-w//b,d))
            if p[0] in (2*q[0],3*q[0]) or twice(p,q)[0][0]==0:continue
            assert dot(p,p)==dot(q,q)==0 and p[0]>q[0]>0
            C.add((p,q))
    return sorted(C,key=lambda pq:(pq[0][0],pq))

def design():
    times_used=set()
    targets=set()
    occupied={0}
    result=[]
    for d in directions:
        rows=[]
        pairs=candidates(d)
        # Smallest available new frequency first. No randomness.
        options=[]
        for p,q in pairs:
            trial=rows+[flat(twice(p,q))]
            if rank(trial)>len(rows):
                options.append((p,q))
                rows=trial
                if len(rows)==6:break
        assert len(options)==6
        for p,q in options:
            for k in range(1,1000000):
                a,b=k*p[0],k*q[0]
                u=a-b
                if u in occupied or a in times_used or b in times_used: continue
                other={a+b,2*a,2*b}
                for c in times_used:other.update([a+c,b+c,abs(a-c),abs(b-c)])
                if u not in other and targets.isdisjoint(other):break
            else:raise AssertionError("frequency search")
            times_used.update([a,b])
            targets.add(u)
            occupied.update(other)
            occupied.add(u)
            result.append((d,times(k,p),times(k,q)))
    assert len(targets)==60 and len(times_used)==120
    return result

def audit(result):
    waves=[u for _,p,q in result for u in (p,q)]
    times=[u[0] for u in waves]
    targets=[p[0]-q[0] for _,p,q in result]
    # Audit every difference, sum and second harmonic before sampling.
    for h,k in enumerate(targets):
        origins=[(i,j) for i,j in combinations_with_replacement(range(len(waves)),2)
                 if times[i]+times[j]==k or abs(times[i]-times[j])==k]
        assert origins==[(2*h,2*h+1)]
    print('60 isolated temporal frequencies from 120 future null modes')
    print('Covector, six positive multipliers, minimal and conformal ranks')
    for z,d in enumerate(directions):
        base=[];minimal=[];improved=[];multipliers=[]
        for e,p,q in result[6*z:6*z+6]:
            v=sub(p,q)
            s=v[0]//d[0]
            assert d==e and s>0 and tuple(s*h for h in d)==v
            multipliers.append(s)
            D2=-dot(v,v)
            T=twice(p,q)
            assert D2>0 and trace(T)==-D2 and T[0][0]>0
            assert dot(p,p)==dot(q,q)==0
            assert all(dot(r,v)==0 for r in T)
            H=[[3*T[i][j]+D2*(i==j)*G[i]+v[i]*v[j]
                for j in range(4)] for i in range(4)]
            assert trace(H)==0 and all(dot(r,v)==0 for r in H)
            base.append(flat(T))
            minimal.append(flat(tracefree(T)))
            improved.append(flat(H))
        assert rank(base)==rank(minimal)==6 and rank(improved)==5
        print(d,multipliers,6,5)
    print('Rest-frame maximum harmonic of field',max(times))
    print('Minimum selected energy cosine amplitude',min(twice(p,q)[0][0] for _,p,q in result)/2)
    return max(times)

def classical(result,kmax):
    """Exact scale factors for the amplitudes. Numerical controls on a clock."""
    import math
    power=[Fraction(2*p[0]*q[0],twice(p,q)[0][0]) for d,p,q in result]
    energy=sum(power)
    print('Classical normalized mean energy %.7f'%float(energy))
    M=1
    while M<=4*kmax:M*=2
    upper=sum(2*(math.isqrt(int(w))+1) for w in power)
    print('Clock samples',M,'normalized derivative ceiling',2*kmax*upper*upper)
    targets=[p[0]-q[0] for d,p,q in result]
    rng=np.random.default_rng(591)
    for it in range(6):
        bit=np.ones(60) if it==0 else rng.choice([-1,1],size=60)
        table=np.zeros((M//2+1,4),complex)
        for (d,p,q),w,b in zip(result,power,bit):
            # Fourier series of the four derivatives at the spatial origin
            for k,sign in [(p,1),(q,b)]:
                table[k[0]]=1j*(M/2)*np.sqrt(float(w))*np.array(k)*sign/k[0]
        grad=np.fft.irfft(table,n=M,axis=0)
        samples=np.sum(grad**2,axis=1)/2
        assert abs(samples.mean()-float(energy))<1e-9
        recovered=(2/M)*np.fft.rfft(samples)[targets]
        assert max(abs(recovered-bit))<1e-10
        noisy=samples+rng.uniform(-.49,.49,M)
        assert np.array_equal(np.sign(np.fft.rfft(noisy)[targets].real),bit)
    print('Six numerical clock reconstructions including bounded additive error passed')

def fieldcheck(modes):
    # Units hbar/(V epsilon). Compute T from normalized one-particle wavefunctions.
    # Compare at both signs and three events without extracting Fourier coefficients.
    count=0
    metric=np.diag(G)
    for j in range(60):
        p,q,r,s=(np.array(k,dtype=float) for k in modes[4*j:4*j+4])
        for y in (np.zeros(4), np.array([.019,-.015,.037,.021]), np.array([.052,.031,-.044,.077])):
            def energy(a,b,z):
                w=-.5j*(a*np.exp(-1j*(a@y))/np.sqrt(a[0])+
                       z*b*np.exp(-1j*(b@y))/np.sqrt(b[0]))
                X=2*np.real(np.outer(w.conj(),w))
                return X-.5*metric*np.trace(metric@X)
            phase=(p-q)@y
            base=sum(np.outer(k,k)/k[0] for k in (p,q,r,s))/2
            for sign in (-1,1):
                stress=energy(p,q,sign)+energy(r,s,1j)
                pred=base+(sign*np.cos(phase)*np.array(twice(p,q))-
                           np.sin(phase)*np.array(twice(r,s)))/(2*np.sqrt(p[0]*q[0]))
                assert np.max(abs(stress-pred))<1e-9*np.max(abs(base))
                count+=1
    print('Field gradient and Fourier stress calculations agree at',count,'pair/event/sign checks')

def quantum(result):
    from math import lcm,comb
    modes=[];den=1
    for e,p,q in result:
        v=sub(p,q)
        def rotate(k):
            z=Fraction(2*sum(x*y for x,y in zip(v[1:],k[1:])),sum(x*x for x in v[1:]))
            return (k[0],)+tuple(z*a-b for a,b in zip(v[1:],k[1:]))
        r,s=rotate(p),rotate(q)
        assert sub(r,s)==v and dot(r,r)==dot(s,s)==0
        assert twice(p,q)[0][0]==twice(r,s)[0][0]
        # Energy and transverse flux give two linearly independent Fourier coefficients.
        assert sub(p,s)!=v and sub(r,q)!=v
        a=twice(p,q)[0]
        b=twice(r,s)[0]
        assert a[0]==b[0]>0 and a[1:]!=b[1:]
        assert all(sub(k,l)!=v for k,l in ((s,p),(q,r),(q,p),(s,r)))
        modes.extend([p,q,r,s])
        den=lcm(den,*(c.denominator for c in r+s))
    assert len(set(modes))==240
    fieldcheck(modes)
    print('240 distinct future null modes. Rational denominator LCM',den)
    print('Energy and flux separate the signal and reference transitions in all 60 occupied blocks')
    print('Mean energy at n=1 in hbar/epsilon units',sum(x[0] for x in modes)//2)
    for n in (1,4,8,16):
        failure=Fraction(0)
        for h in range(2*n+1):
            a=[comb(n,i)*comb(n,h-i) for i in range(max(0,h-n),min(h,n)+1)]
            assert sum(a)==comb(2*n,h)
            overlap=sum((-1)**i*comb(n,i)*comb(n,h-i) for i in range(max(0,h-n),min(h,n)+1))
            assert overlap==(0 if h%2 else (-1)**(h//2)*comb(n,h//2))
            failure+=Fraction(abs(overlap),4**n)
        assert failure==Fraction(1,2**n)
        print('n',n,'quanta',120*n,'one-bit inconclusive',str(failure),'all 60 decoded %.10g'%float((1-failure)**60))
    assert (1-failure)**60>Fraction(999,1000)
    # Independent check on the finite-energy pure-sector USD effects.
    n=16
    for h in range(1,2*n):
        z=np.array([np.sqrt(float(comb(n,i)*comb(n,h-i))) for i in range(max(0,h-n),min(h,n)+1)])
        z/=np.linalg.norm(z)
        v=z*(-1.)**np.arange(len(z))
        c=abs(z@v)
        I=np.eye(len(z))
        plus=(I-np.outer(v,v))/(1+c)
        minus=(I-np.outer(z,z))/(1+c)
        # Compress to the span of the two states
        basis,_=np.linalg.qr(np.stack([z,v],axis=1))
        assert min(np.linalg.eigvalsh(basis.T@(I-plus-minus)@basis))>-1e-12
        assert abs(z@minus@z)+abs(v@plus@v)<1e-12
        assert abs(z@plus@z-(1-c))+abs(v@minus@v-(1-c))<1e-12
    print('n=16 equal-total-momentum two-state measurements checked in every nontrivial sector')

if __name__=='__main__':
    data=design()
    maximal=audit(data)
    classical(data,maximal)
    quantum(data)
