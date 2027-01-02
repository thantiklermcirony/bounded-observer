"""Finite permutation checks. No external inputs. Reindexed array U maps a to U[a]."""
from itertools import combinations
from math import asin,pi,sin,sqrt
if not __debug__:raise RuntimeError('Enable assertions')
def mul(a,b):return tuple(a[j] for j in b)
def inv(a):
    b=list(a)
    for j,x in enumerate(a):b[x]=j
    return tuple(b)
def around(a,b):
    return mul(mul(a,b),mul(inv(a),inv(b)))
def moved(p):return sum(i!=j for i,j in enumerate(p))
def test(N,f,regular=True):
    D=len(f)
    T=[tuple((x+a)%N for x in range(N)) for a in f]
    R=(D-1)*(D-2)//2
    cases=near=far=blind=0
    for i in range(D):
        fixed=[j for j in range(D) if j!=i]
        for a,b in combinations(range(N),2):
            cases+=1
            U=list(T);new=list(T[i]);new[a],new[b]=new[b],new[a];U[i]=tuple(new)
            k1=k2=k3=adj=0
            for j,k in combinations(fixed,2):
                d=(f[k]-f[j])%N
                p=around(mul(U[i],inv(U[j])),mul(U[k],inv(U[j])))
                q=mul(p,p);z=mul(p,q)
                hits=len({a,b}&{(a+d)%N,(b+d)%N})
                assert moved(p)==[4,3,0][hits]
                assert moved(q)==[0,3,0][hits]
                assert moved(z)==[4,0,0][hits]
                k1+=moved(p);k2+=moved(q);k3+=moved(z)
                adj+=int((b-a)%N in (d,(-d)%N))
            if regular:
                assert adj<=1 and (k1,k2,k3)==(4*R-adj,3*adj,4*(R-adj))
                near+=adj;far+=1-adj
            else:blind+=int(adj and k2==0)
    if regular:
        assert (near,far)==(D*N*R,D*(N*(N-1)//2-N*R))
        print('N',N,'doors',D,'candidates',cases,'near',near,'far',far,'one-trip loss',4*R-1,4*R)
    else:
        assert blind>0
        print('N',N,'direction of order two, adjacent undetected',blind,'of all',cases)
    return cases
tot=sum(test(N,[(1<<j)-1 for j in range(D)]) for D in (3,4,5) for N in (31,37))
print(tot,'single-door swaps checked across six regular webs')
test(8,[0,1,4],False)
for N in (31,37,127,1024,10**5,10**7):
    theta=asin(sqrt(6/N-9/N**2))
    k=round(pi/(4*theta)-.5)
    p=sin((2*k+1)*theta)**2
    assert p+1e-12>=1-sin(theta)**2
    print('N',N,'squared-loop calls',2*k+1,'success on affected triple',f'{p:.8f}')
print('Amplification probabilities use analytic two-dimensional rotations.')
