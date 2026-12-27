"""R238. Finite checks of Network.md. Standard Python, assertions enabled."""
from itertools import product
from cmath import exp as phase
from math import cos, cosh, exp, fsum, log, pi, sin, sqrt


def sine_resource(length):
    u = [sqrt(2/(length+1))*sin(pi*(j+1)/(length+1)) for j in range(length)]
    q = [x*x for x in u]
    assert abs(fsum(q)-1) < 2e-14
    assert abs(fsum(i*x for i,x in enumerate(q))-(length-1)/2) < 3e-13
    assert abs(fsum(x*y for x,y in zip(u,u[1:]))-cos(pi/(length+1))) < 2e-14
    return q


def reference(mu, length, hidden):
    """Exact stationary optimum for a specified sine reference at all counts.

    Deficits from perfect decisions vanish when total count exceeds the
    reference support. The odd component needs no deficit correction.
    """
    q = sine_resource(length)
    ref_count = (length-1)/2
    prob = [exp(-mu)]
    for n in range(1,length):
        prob.append(prob[-1]*mu/n)
    deficits = []
    for j in range(length):
        b = fsum(prob[n]*q[j-n] for n in range(0,j+1,2 if hidden else 1))
        c0 = prob[0]*q[j]
        assert 0 <= c0 <= b
        # Gram matrix of the two vectors in this total-energy block.
        deficits.append(b-sqrt((b-c0)*(b+c0)))
    P = 1-fsum(deficits)/2
    w = (1+exp(-2*mu))/2 if hidden else 1.
    c = exp(-mu)/w
    ideal = 1-w*(1-sqrt((1-c)*(1+c)))/2
    expected = 1-exp(-2*mu)/2 if hidden else (1+sqrt(1-exp(-2*mu)))/2
    assert abs(ideal-expected) < 1e-13
    count = 1-exp(-mu)/2
    assert count-1e-13 <= P <= ideal+1e-13
    if length == 1:
        assert abs(P-count) < 1e-13
    if hidden and length == 2:
        assert abs(P-count) < 1e-13
    s = 1/(1+ref_count)
    h = cosh(mu*exp(-s))/cosh(mu) if hidden else exp(mu*(exp(-s)-1))
    qlap = fsum(x*exp(-s*j) for j,x in enumerate(q))
    p = h*qlap
    strong = w*c*c*qlap**2*(1-h)**2/(4*p*(1-p))
    lower = w*c*c*exp(-2*s*ref_count)*(1-h)**2
    upper = (sqrt(mu**4+6*mu**3+7*mu**2+mu)+mu**2+mu)*pi**4/(4*(length+1)**2)
    assert lower <= strong+2e-13
    assert strong-2e-13 <= ideal-P <= upper+2e-13
    return P,(ideal-P)*(1+ref_count)**2


print("Mean signal count 1. Optimal stationary scores with sine references.")
print("levels  known      hidden      gaps scaled by (1 + mean reference count)^2")
tests=0
for length in [1,2,4,8,16,32,64,128,256]:
    for mu in [.1,.3,log(2),1.,2.,4.]:
        x,sx=reference(mu,length,False)
        y,sy=reference(mu,length,True)
        assert x+1e-13 >= y
        tests+=2
        if mu==1:
            print("%6d  %.8f %.8f   %.7f %.7f"%(length,x,y,sx,sy))
print(tests,"reference-energy bounds verified.")

def gate(a,b,t):
    return t ^ a ^ b ^ (a & b)


def delivery(data,side):
    records=list(data)
    triples=[]
    def step(x,y):
        z=len(records)
        records.append(gate(records[x],records[y],0))
        triples.append((x,y,z))
        return z
    ends=[]
    for row in range(side):
        k=row*side
        for x in range(1,side):
            k=step(k,row*side+x)
        ends.append(k)
    k=ends[0]
    for y in ends[1:]:
        k=step(k,y)
    assert records[k]==int(any(data))
    assert len(triples)==side**2-1
    for x,y,z in reversed(triples):
        records[z]=gate(records[x],records[y],records[z])
        assert records[z]==0


cases=0
for side in (1,2,3):
    for data in product([0,1],repeat=side*side):
        delivery(data,side)
        cases+=1
print(cases,"OR circuits decoded and uncomputed.")
print("Square arrays with fixed deposited energy per site. hbar=E*=1, N=side^2.")
print("side     bank      hard-core    8 copies    overlap with bank")
for side in [2,4,8,16,32,64]:
    M=side**2
    lam=1/sqrt(1+M*M)
    mu=M*lam
    bank=1-exp(-mu)/2
    hard=1-(1-lam)**M/2
    assert 0 <= hard-bank <= M*lam**2/4+1e-13
    amp=exp(-lam/2)*(sqrt(1-lam)+lam)
    assert 1-lam*lam < amp < 1
    for K in [2,4,8]:
        vectors=[]
        for a in range(K):
            # A rotated into copy a by a quarter turn.
            z=[0.]*K
            z[0]=1.
            if a:
                z[0],z[a]=-z[a],z[0]
            vectors.append(z)
        # Coherent overlaps for the K rotations on a single coherent input.
        q=fsum(exp(-mu*sum((a-b)**2 for a,b in zip(x,y))/2)
               for x in vectors for y in vectors)/K**2
        assert abs(q-(1/K+(1-1/K)*exp(-mu))) < 1e-14
    print("%4d  %.8f %.8f %.8f %.8f"%(side,bank,hard,1-q/2,amp**M))


def vacuum(side,length,mass):
    spectrum = [4*(sin(pi*i/side)**2+sin(pi*j/side)**2)
                for i,j in product(range(side),repeat=2)]
    total = 0.
    for ell in range(length+1):
        h2 = mass**2+ell**2
        rs = [sqrt(1+x/h2) for x in spectrum]
        n = fsum((r-1)**2/(4*r) for r in rs)/len(rs)
        # Independent formula from local coordinate and momentum variances.
        var = fsum(rs)/(4*len(rs))+fsum(1/r for r in rs)/(4*len(rs))-.5
        assert abs(n-var)<5e-15 and n<=4/h2**2+1e-20
        total += n*(2 if ell else 1)
    return total


print("Local bare occupation in the coupled vacuum, one real species, cutoff 256")
for side in (2,4,8,16):
    print("%4d sites    %.9f"%(side*side,vacuum(side,256,1.)))
print("Clipped generator. Factors before constants in duration and norm error")
for M in (1,32,1024,32768,1048576):
    b=M**.4
    for a in range(-128,129):
        clipped=min(b,max(-b,a))
        assert (a-clipped)**2 <= abs(a)**8/b**6+1e-16
    assert abs(M/b**3-M**(-.2))<1e-13
    print("%8d sites   %8.3f   %8.5f"%(M,b,M/b**3))
# Opposite charge eigenstates, two identical real fields, one control.
plus,minus=(phase(-1j*q*pi/2) for q in [1,-1])
assert abs((1+plus.conjugate()*minus)/2)<1e-14
for order in [1,3,5,9,17]:
    # Uniform charge rotation factors through any number of equal-angle sites.
    for word in product([0,1],repeat=order):
        assert abs(phase(-1j*sum(word)*pi/2)-plus**sum(word))<2e-14
print("Charge pointer orthogonality and factored rotations checked.")
print("All checks passed.")

