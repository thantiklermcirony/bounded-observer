"""Phase-to-derivative bounds and a full-wave-rank ambiguity. Exact rationals."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod

N = 6
nodes = [k for k in product(range(N+1),repeat=4) if sum(k)<=N]

@lru_cache(None)
def log_power(p):
    # (log(1+x))^p through degree seven.
    if p == 0:
        return [F(1)]+[F(0)]*(N+1)
    prev = log_power(p-1)
    return [sum((F((-1)**(i-1),i)*prev[j-i] for i in range(1,j+1)), F())
            for j in range(N+2)]

@lru_cache(None)
def rem(m):
    # E[(sum of m+1 independent unit uniforms)^(7-m)]/(7-m)!
    p = N+1-m
    a = [F(1)]+[F()] * p
    for _ in range(m+1):
        a = [sum(a[j-i]/factorial(i+1) for i in range(j+1)) for j in range(p+1)]
    return a[-1]

def weights(b):
    a = [log_power(b[0]+1)[1:]]+[log_power(i) for i in b[1:]]
    w = {}
    D = F()
    for g in nodes:
        c = prod(row[j] for row,j in zip(a,g))
        if not c:
            continue
        D += abs(c)*rem(sum(g))
        for n in product(*(range(i+1) for i in g)):
            v = c*(-1)**(sum(g)-sum(n))*prod(comb(i,j) for i,j in zip(g,n))
            w[n] = w.get(n,F()) + v
    return w,D

def check_weights():
    assert len(nodes) == 210
    # Independent test against integral averages of every monomial at h=1.
    y = {n:[F((n[0]+1)**(a+1)-n[0]**(a+1),a+1)*n[1]**i*n[2]**j*n[3]**k
            for a,i,j,k in nodes] for n in nodes}
    Cmax,Dmax = [0]*7,[0]*7
    for i,b in enumerate(nodes):
        w,D = weights(b)
        C = sum(map(abs,w.values()))
        m = sum(b)
        Cmax[m] = max(Cmax[m],C)
        Dmax[m] = max(Dmax[m],D)
        if m == N:
            assert (C,D)==(64,F(7,2))
        for c in w.values():
            # Factor eight factorial clears all denominators of these weights.
            assert factorial(8)%c.denominator==0
        den = factorial(8)
        ww = [(int(c*den),y[n]) for n,c in w.items()]
        out = [F() for _ in nodes]
        for c,data in ww:
            for j,t in enumerate(data):
                if t:
                    out[j] += c*t
        assert out[i] == prod(map(factorial,b))*den
        out[i] = 0
        assert not any(out)
    ends = set(nodes) | {(n+1,i,j,k) for n,i,j,k in nodes}
    assert len(ends)==294
    print(len(ends),'phase nodes,',len(nodes),'time windows per channel')
    print('Exact monomial tests:',len(nodes)**2)
    print('Order, max window noise factor, max remainder factor')
    for j in range(7):
        print(j,Cmax[j],Dmax[j])

def check_alias():
    from law import Jet,M,sign,curvature,waves,determinant
    from response import basis
    c = [-7,14,-9,2]
    moment = lambda p:sum(x*k**p for k,x in enumerate(c,1))
    assert [moment(i) for i in (0,2,4,6)] == [0,0,0,2520]
    assert sum(F(abs(x),k) for k,x in enumerate(c,1))==F(35,2)
    assert sum(abs(x)*k**7 for k,x in enumerate(c,1))==54250
    # In radial/tangent pair coordinates, no value or tt column.
    rows = [[1]+[0]*12]
    for j,k in enumerate(waves):
        d=int(j>=3)
        rows.append([d]+[0]*6+[-k[i]*k[l] for i in range(3) for l in range(i,3)])
        rows.append([0,*k,*(d*x for x in k)]+[0]*6)
    assert abs(determinant(rows))==2
    E = [[1,F(-1,2),F(-1,2)],[F(-1,2),0,0],[F(-1,2),0,0]]
    for n,k in enumerate(waves):
        assert sum(k[i]*k[j]*E[i][j] for i,j in product(range(3),repeat=2)) == int(n==0)
    print('Absolute wave minor',abs(determinant(rows)))
    for s in (1,-1):
        # Through order six: A_1^2=cos(t)^2-s*2520*a*ell*t^6/720.
        # The metric through order four is exactly linear in a*ell.
        # Collect coefficients per a*ell=1, no finite-amplitude evolution here.
        A6 = -1-s*moment(6)//2
        q4 = -(A6+1)
        z = Jet({(0,)*4:F(q4,24)})
        g = M(lambda i,j: Jet(sign[i]*int(i==j))+
              z*(E[i-1][j-1]-int(i==j) if i*j else int(i==j)))
        bundle = (g,*curvature(g))
        scalar = bundle[-2]
        eq = basis(bundle)[(3,)][1][2]
        assert scalar.d(0).d(0).val==-s*2520 and eq==s*315
        print('Sign',s,'R_tt derivative / (a*ell)',scalar.d(0).d(0).val,
              'Q response 12 / (a*ell)',eq)

if __name__=='__main__':
    check_weights()
    check_alias()
