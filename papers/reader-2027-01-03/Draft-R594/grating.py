"""R594. Exact checks of local odd-moment recovery in the patterned source model.
No integration or fitting. All inputs and checks use rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import comb
from functools import lru_cache

axes = range(3)
ij = [(i,j) for i in axes for j in range(i,3)]
kap = F(1,3)
beta_set = [F(j,2) for j in range(-2,3)]

def cubic(A,B,C):
    return sum(A[i][j]*B[j][k]*C[k][i]
               for i,j,k in product(axes,repeat=3))

def mat(fn):
    return tuple(tuple(fn(i,j) for j in axes) for i in axes)

def combine(a,A,b,B):
    return mat(lambda i,j: a*A[i][j] + b*B[i][j])

def profile(t,beta,pilot=True):
    c,s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    assert c*c+s*s == 1
    cos1 = (c,-s,-c,s)
    cos2 = (c*c-s*s,-2*c*s,s*s-c*c,2*c*s)
    # Fourier profile of g'(theta), then its spatial derivatives.
    gp = [F(2,3)*(cos1[n] + (2**n*cos2[n] if pilot else 0))
          for n in range(4)]
    # Spatial flux directly from all eight velocity streams.  E=2.
    def raw(i,j):
        return -kap*sum(p[i]*p[j]*sum(p)*p[0]*p[1]*p[2]*beta/8
                        for p in product((-1,1),repeat=3))
    T = [mat(lambda i,j: raw(i,j)*g) for g in gp]
    assert all(T[r][i][j] == (-kap*beta*gp[r] if i!=j else 0)
               for i,j in ij for r in range(4))
    if not pilot:
        return T
    # All three spatial partials act as d/dtheta.
    U,du = [combine(F(4,3),T[r],F(1,3),T[r+2]) for r in (0,1)]
    V,dv = [combine(-F(1,3),T[r],-F(1,3),T[r+2]) for r in (0,1)]
    J = (cubic(U,U,V) - sum(cubic(du,du,V) for _ in axes)/3
         +sum(cubic(U,du,dv) for _ in axes)/3)
    assert J == -F(16,9)*kap**3*beta**3
    return J

def gates():
    # Local controlled interchange on four simultaneous streams.
    def shell(p):
        return sum(x*x for x in p)==3
    def swap(pair):
        a,b = pair
        assert a[0]==b[0] and a[2]==-b[2]
        c,d = (a[0],a[1],b[2]),(b[0],b[1],a[2])
        assert shell(a) and shell(b) and shell(c) and shell(d)
        assert all(a[i]+b[i]==c[i]+d[i] for i in axes)
        return c,d
    cube = list(product((-1,1),repeat=3))
    image = {}
    for sig in (-1,1):
        old = [p for p in cube if p[0]*p[1]*p[2]==sig]
        new = []
        for x in (-1,1):
            pair = tuple(p for p in old if p[0]==x)
            flip = swap(pair)
            assert swap(flip)==pair
            new.extend(flip)
        assert sorted(new)==[p for p in cube if p not in old]
        assert all(moment([(p,1) for p in old],d)==moment([(p,1) for p in new],d)
                   for d in range(3))
        for flag in (-1,1):
            image[sig,flag] = old if flag==1 else new
    cases=0
    for beta,u in product(beta_set,range(-10,11)):
        g=F(u,10)
        weights = {p:F(0) for p in cube}
        for (sig,flag),quartet in image.items():
            for p in quartet:
                weights[p]+=(1+sig*beta)*(1+flag*g)/4
        assert all(w==(1+p[0]*p[1]*p[2]*beta*g)/2 for p,w in weights.items())
        cases+=1
    print("Reversible pair exchange. Matched pressure and controlled mixtures",cases)

def pilot_checks():
    trials = 0
    for beta in beta_set:
        for r in range(-30,31):
            t = F(r,17)
            profile(t,beta)
            trials += 1
            if t:
                assert profile(t,beta,False) == profile(-1/t,-beta,False)
    gap = min(abs(profile(F(0),a)-profile(F(0),b))
              for a,b in product(beta_set,repeat=2) if a!=b)
    assert gap == 2*kap**3/9
    delta = kap/2000
    bound = 90*(4*kap/3+delta)**2*delta
    assert 2*bound < gap
    print(trials, "local scalar checks. Pure first harmonic sign translation checks", trials-5)
    print("J / kappa^3:", ", ".join(str(profile(F(0),b)/kap**3) for b in beta_set))
    print("Worst error / kappa^3",bound/kap**3,"< half-gap",gap/(2*kap**3))

@lru_cache(None)
def powers(d):
    return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]

def mon(p,r):
    return p[0]**r[0]*p[1]**r[1]*p[2]**r[2]

def moment(mu,j):
    return [sum(w*mon(p,r) for p,w in mu) for r in powers(j)]

def odd_pair(d):
    # On a unit momentum shell. The baseline is isotropic in second moment.
    m = 2*d-3
    weights = [(-1)**j*comb(m,j)*(1+j*j)**(d-2) for j in range(m+1)]
    norm = sum(abs(w) for w in weights)
    base,odd = [],[]
    for j,w in enumerate(weights):
        x,y = F(1-j*j,1+j*j),F(2*j,1+j*j)
        assert x*x+y*y==1
        for sign in (1,-1):
            u = (sign*x,sign*y,0)
            odd.append((u,sign*F(w,2*norm)))
            for p in (u,(-sign*y,sign*x,0),(0,0,sign)):
                base.append((p,F(abs(w),2*norm)))
    assert moment(base,0)==[3] and moment(base,1)==[0]*3
    assert moment(base,2)==[1 if 2 in r else 0 for r in powers(2)]
    assert all(not any(moment(odd,j)) for j in range(d))
    assert any(moment(odd,d))
    return odd

def lagrange(nodes):
    for root in nodes:
        c = [F(1)]
        for x in nodes:
            if x==root:
                continue
            c = [(a-b*x)/(root-x) for a,b in zip([0]+c,c+[0])]
        yield c

def solve(rows):
    n = len(rows)
    assert all(len(r)==n+1 for r in rows)
    for j in range(n):
        i = next(i for i in range(j,n) if rows[i][j])
        rows[j],rows[i] = rows[i],rows[j]
        rows[j] = [F(x,rows[j][j]) for x in rows[j]]
        for i in range(n):
            if i!=j and rows[i][j]:
                rows[i] = [a-rows[i][j]*b for a,b in zip(rows[i],rows[j])]
    return [r[-1] for r in rows]

def directional(d,k):
    return [comb(d,a)*comb(d-a,b)*mon(k,(a,b,c)) for a,b,c in powers(d)]

def trace_rows(d):
    for r in powers(d-2):
        yield [int(sum(a==b for a,b in zip(m,r))==2)
               for m in powers(d)] + [0]

def forward(odd,d,K,E):
    n = d-2
    c = -kap*(-1)**((n-1)//2)/(len(K)*E**(n+1))
    free = []
    for k in K:
        vec = [(p,w*sum(a*b for a,b in zip(p,k))**n) for p,w in odd]
        free.append([sum(w*p[i]*p[j] for p,w in vec) for i,j in ij])
    assert any(any(row) for row in free)
    # Inputs to the inverse are the actual mixed derivatives, not divided by factorials.
    return [[c*sum((-k[2]**2)**q*r[j] for k,r in zip(K,free))
             for j in range(6)] for q in range(len(K))]

def inverse(local,d,K,E):
    n = d-2
    c = -kap*(-1)**((n-1)//2)/(len(K)*E**(n+1))
    rows = list(trace_rows(d))
    dirs = []
    for k,weights in zip(K,lagrange([-k[2]**2 for k in K])):
        tensor = [sum(w*r[j] for w,r in zip(weights,local))/c for j in range(6)]
        dirs.append(sum((1 if i==j else 2)*k[i]*k[j]*a
                        for (i,j),a in zip(ij,tensor)))
    for k,x in zip(K[:2*d+1],dirs):
        rows.append(directional(d,k)+[x])
    result = solve(rows)
    assert all(sum(a*b for a,b in zip(directional(d,k),result))==x
               for k,x in zip(K,dirs))
    return result

def main():
    gates()
    pilot_checks()
    D,E = 9,F(5,4)
    K = [(1-a*a,2*a,D*(1+a*a)) for a in range(2*D+1)]
    assert len({k[2]**2 for k in K})==len(K)
    assert all(k[2]**2==D*D*(k[0]**2+k[1]**2) for k in K)
    print("Grating modes",len(K),"highest spatial derivative",2*(len(K)-1))
    for d in range(3,D+1,2):
        odd = odd_pair(d)
        local = forward(odd,d,K,E)
        result = inverse(local,d,K,E)
        assert result == moment(odd,d)
        print("degree",d,"time derivative",d-2,"exact entries",len(result),
              "independent",2*d+1,"nonzero",sum(bool(x) for x in result))
    print("Checks use the leading jet formula. No numerical Einstein evolution.")

if __name__ == "__main__":
    main()
