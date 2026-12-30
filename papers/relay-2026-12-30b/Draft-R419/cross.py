"""R419. Static local probes and varying diagonal phases, exact standard-library checks."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial

# Gaussian integers. Matrix products and derivatives never go through floats.
Z, E, I = (0,0), (1,0), (0,1)


def add(a,b):
    return a[0]+b[0], a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def conj(a):
    return a[0], -a[1]


def scale(n,a):
    return n*a[0], n*a[1]


def total(xs):
    x = Z
    for y in xs:
        x = add(x,y)
    return x


def matvec(H,v):
    return [total(mul(a,b) for a,b in zip(row,v)) for row in H]


def unit(n,i):
    return [E if i==j else Z for j in range(n)]


def powers(H,i,length):
    v = unit(len(H), i)
    rows = [v]
    for _ in range(length):
        v = matvec(H,v)
        rows.append(v)
    return rows


def shift(H,diag):
    return [[add(x, (diag[i],0)) if i==j else x for j,x in enumerate(row)]
            for i,row in enumerate(H)]


def gap(moment,r):
    return sum((-1)**j*comb(r,j)*moment[j]*moment[r-j] for j in range(r+1))


def data(H,i,j,g,length):
    # The only input to the decoder consists of signed even probability derivatives.
    H1 = shift(H,[g*int(k==j) for k in range(len(H))])
    M = [v[i][0] for v in powers(H1,i,length)]
    return {r:gap(M,r) for r in range(2,length+1,2)}


def self_moments(base,control,g,length):
    mu = [1,0]+[0]*(length-1)
    for r in range(2,length+1,2):
        mu[r] = Q(base[r]-gap(mu,r), 2)
        if r==2:
            continue
        # Known lower terms in the raw moments after adding g P_i.
        nu = [1]
        for k in range(1,r+1):
            nu.append(mu[k]+g*sum(mu[a]*nu[k-1-a] for a in range(k)))
        mu[r-1] = Q(control[r]-gap(nu,r), -2*g*(r-2))
    return mu


def cross_step(mu,other,up,minus,u,g,r,delta):
    eta = [sum(comb(j,k)*delta**(j-k)*other[k] for k in range(j+1))
           for j in range(r)]
    residual = []
    for h,datum in ((g,up),(-g,minus)):
        v = [1]
        for k in range(1,r+1):
            v.append(h*sum(eta[a]*v[k-1-a] for a in range(k)))
        y = [mu[k]+h*sum(u[l]*v[k-l] for l in range(3,k+1)) for k in range(r+1)]
        residual.append(datum[r]-gap(y,r))
    a,b=residual
    u[r-1] = Q(a+b,4*g*g)
    u[r] = Q(a-b,4*g)


def decode(H,probes,g,m):
    length = 2*m
    local = {}
    signature = []
    for i in probes:
        base = data(H,i,i,0,length)
        biased = data(H,i,i,g,length)
        local[i] = self_moments(base,biased,g,length)
        signature.extend([base,biased])
        direct = powers(shift(H,[-H[i][i][0]]*len(H)),i,length)
        assert local[i] == [v[i][0] for v in direct]
    pairs = remote = absent = 0
    for i,j in combinations(probes,2):
        pairs += 1
        plus = data(H,i,j,g,length), data(H,j,i,g,length)
        minus = data(H,i,j,-g,length), data(H,j,i,-g,length)
        signature.extend(plus+minus)
        u,v = [0]*(length+1), [0]*(length+1)
        delta = None
        for r in range(4,length+1,2):
            cross_step(local[i],local[j],plus[0],minus[0],u,g,r,delta or 0)
            cross_step(local[j],local[i],plus[1],minus[1],v,g,r,-(delta or 0))
            if delta is None and u[r-1]:
                assert v[r-1] == u[r-1] > 0
                delta = Q(u[r]-v[r],r*u[r-1])
                assert delta == H[j][j][0]-H[i][i][0]
                remote += r>4
        absent += delta is None
        # Independent direct series check on both ordered pairs.
        for a,b,s in ((i,j,u),(j,i,v)):
            M = powers(shift(H,[-H[a][a][0]]*len(H)),a,length)
            for k in range(1,length+1):
                want = total(mul(M[l][b],conj(M[k-1-l][b])) for l in range(k))
                assert want == (s[k],0)
    return signature, (pairs,remote,absent)


def graph(diag,edges):
    H = shift([[Z]*len(diag) for _ in diag],diag)
    for i,j,h in edges:
        H[i][j],H[j][i] = h,conj(h)
    return H


def triangles(a,b):
    return graph(range(5),[(0,j,E) for j in range(1,5)]+
                 [(1,2,scale(a,I)),(3,4,scale(b,I))])


def conference():
    edges = [(0,j,E) for j in range(1,6)]
    edges += [(i,j,(1 if j-i in (1,4) else -1,0))
              for i,j in combinations(range(1,6),2)]
    H = graph([0]*6,edges)
    assert all(powers(H,i,2)[2] == [scale(5,z) for z in unit(6,i)] for i in range(6))
    return H


def principal(H):
    def minor(indices):
        d=Z
        for perm in permutations(indices):
            inv=sum(i>j for i,j in combinations(perm,2))
            p=scale((-1)**inv,E)
            for i,j in zip(indices,perm):
                p=mul(p,H[i][j])
            d=add(d,p)
        return d
    return tuple(minor(i) for k in range(len(H)+1)
                 for i in combinations(range(len(H)),k))


def flight(H,source,t,order=84):
    # A vector Taylor approximation with common integer denominator.
    v=source
    a,b=t.numerator,t.denominator
    for k in range(order,0,-1):
        # Backwards Horner with exact integer scales b*k at each step.
        w=matvec(H,v)
        den=b**(order-k+1)*factorial(order)//factorial(k-1)
        v=[add(scale(den,s),scale(a,mul(conj(I),x))) for s,x in zip(source,w)]
    return v,den


def finite_checks(H):
    assert max(sum(abs(a)+abs(b) for a,b in row) for row in H)<=6
    # Unitary Taylor remainder <= (6 t)^85/85! for t<=2.
    err=Q(12**85,factorial(85))
    assert 12*err < Q(1,10**28)
    v=unit(5,1)
    x,dx=flight(H,v,Q(1))
    y,dy=flight(H,v,Q(1,2))
    y[2]=scale(-1,y[2])
    z,dz=flight(H,y,Q(2))
    return Q(mul(x[2],conj(x[2]))[0],dx*dx),Q(mul(z[1],conj(z[1]))[0],(dy*dz)**2)


def two_wait(H,i,j,m):
    # Mixed derivatives (t,s) through m-1 per variable, and phase modulo 5.
    # The amplitude is a sum over all intermediate sites, hidden ones included.
    raw = powers(H,i,m-1)
    amplitudes = {}
    A = {}
    for r,s in product(range(m),repeat=2):
        phase = [E,conj(I),(-1,0),I][(r+s)%4]
        paths = [mul(phase,mul(x,conj(y))) for x,y in zip(raw[r],raw[s])]
        A[r,s] = paths
        for h in (-1,0,1):
            amplitudes[r,s,h] = total(v for l,v in enumerate(paths)
                                      if int(l==j)-int(l==i)==h)
    # Form the full squared signal and recover the two-edge derivative table.
    result = {}
    for r,s in product(range(m),repeat=2):
        coeff = Z
        for a,b in product(range(r+1),range(s+1)):
            terms = total(mul(amplitudes[a,b,h],conj(amplitudes[r-a,s-b,f]))
                          for h,f in product((-1,0,1),repeat=2) if (h-f-2)%5==0)
            if (a,b)!=(r,s):
                terms=add(terms,scale(-1,mul(result[a,b],conj(A[r-a,s-b][i]))))
            coeff=add(coeff,scale(comb(r,a)*comb(s,b),terms))
        assert coeff==A[r,s][j]
        result[r,s]=coeff


def top_harmonic(H,cycle):
    # Expand state by time derivative and total Fourier exponent.
    k=len(cycle)
    start=cycle[0]
    amplitudes={(0,0):unit(len(H),start)}
    for step in range(k):
        new={}
        for (m,p),v in amplitudes.items():
            for r in range(k-m+1):
                factor=comb(m+r,r)
                for j,x in enumerate(v):
                    if x==Z:
                        continue
                    exponent=p
                    if step<k-1:
                        exponent+=int(j==cycle[step+1])-int(j==start)
                    col=new.setdefault((m+r,exponent),[Z]*len(H))
                    col[j]=add(col[j],scale(factor,x))
                v=[mul(conj(I),x) for x in matvec(H,v)]
        amplitudes=new
    target=E
    for i,j in zip(cycle,cycle[1:]+cycle[:1]):
        target=mul(target,mul(conj(I),H[j][i]))
    # Discrete Fourier extraction on 4k-3 roots via exact exponent congruence.
    for r in range(k+1):
        coeff=total(scale(comb(r,m),mul(a[start],conj(b[start])))
                    for (m,p),a in amplitudes.items() for (n,q),b in amplitudes.items()
                    if m+n==r and (p-q-2*(k-1))%(4*k-3)==0)
        assert coeff==(Z if r<k else scale(factorial(k),target))


def main():
    tests=[]
    for a,b in product((1,-1),repeat=2):
        H=triangles(a,b)
        sig,_=decode(H,range(5),2,5)
        tests.append((sig,principal(H)))
        trans,kick=finite_checks(H)
        p,q = (727,77) if a==1 else (172,329)
        assert Q(p,1000)+Q(1,10**20)<trans<Q(p+1,1000)-Q(1,10**20)
        assert Q(q,1000)+Q(1,10**20)<kick<Q(q+1,1000)-Q(1,10**20)
        print("Signs",a,b,"| transfer, kicked return",f"{float(trans):.8f}",f"{float(kick):.8f}")
        for loop in ([0,1,2],[0,3,4]):
            top_harmonic(H,loop)
    assert all(t==tests[0] for t in tests)
    print("All four local data sets and 32 labelled principal minors agree")
    C=conference()
    M=[[scale(-1,x) for x in row] for row in C]
    assert decode(C,range(6),3,2)[0]==decode(M,range(6),3,2)[0]
    fixed=[0,1,1,0,0,0]
    d=[data(shift(H,fixed),0,0,0,6)[6] for H in (C,M)]
    assert d[0]-d[1]==16
    print("Real example | sixth gap moments with two biases",*d)
    chain=graph([2,5,4,7,1,9],[(0,1,E),(1,2,I),(2,3,(1,1)),(3,4,(2,-1))])
    _,counts=decode(chain,range(6),-2,5)
    assert counts==(15,6,5)
    assert decode(chain,[0,4,5],-2,5)[1]==(3,1,2)
    print("Checked origin alignment | 4 adjacent, 6 indirect, 5 disconnected pairs")
    for H in (chain,triangles(1,-1)):
        for i,j in combinations(range(len(H)),2):
            two_wait(H,i,j,5)
    print("Two-wait pulse | 25 pairs, 25 mixed derivative orders per pair")
    for k in range(3,9):
        edges=[(i,(i+1)%k,(1,i%3-1)) for i in range(k)]
        H=graph(range(k),edges+[(0,k-2,E)]*(k>3))
        top_harmonic(H,list(range(k)))
    print("Pulse coefficients | eight triangle checks and cycles of lengths 3 through 8")


if __name__=="__main__":
    main()
