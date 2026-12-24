"""R114 Moments. Independent rational Taylor expansion in proper time.
Uses P directly including dD/dt. No spectral coefficient formula in the forward solver.
"""
from fractions import Fraction as Q
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


class Quad:
    """Exact a+b*sqrt(217/9000) for the original launch."""
    rad=Q(217,9000)
    def __init__(self,a,b):
        self.a,self.b=a,b

    def __eq__(self,other):
        return isinstance(other,Quad) and self.a==other.a and self.b==other.b

    def __add__(self,other):
        if isinstance(other,Quad):
            return pair(self.a+other.a,self.b+other.b)
        return pair(self.a+other,self.b)

    __radd__=__add__

    def __neg__(self):
        return Quad(-self.a,-self.b)

    def __sub__(self,other):
        return self+(-other)

    def __rsub__(self,other):
        return -self+other

    def __mul__(self,other):
        if isinstance(other,Quad):
            return pair(self.a*other.a+self.rad*self.b*other.b,self.a*other.b+self.b*other.a)
        return pair(self.a*other,self.b*other)

    __rmul__=__mul__

    def __truediv__(self,other):
        if isinstance(other,Quad):
            return self*(Q(1)/other)
        return pair(self.a/other,self.b/other)

    def __rtruediv__(self,other):
        return pair(self.a,-self.b)*(other/(self.a*self.a-self.rad*self.b*self.b))


def pair(a,b):
    return Quad(a,b) if b else a


class Jet:
    """Truncated power series. Index m stores the ordinary Taylor coefficient."""
    def __init__(self, seq):
        self.c = seq

    def __add__(self, other):
        if isinstance(other, Jet):
            return Jet([a+b for a,b in zip(self.c,other.c)])
        return Jet([self.c[0]+other]+self.c[1:])

    __radd__ = __add__

    def __neg__(self):
        return Jet([-a for a in self.c])

    def __sub__(self,other):
        return self+(-other)

    def __rsub__(self,other):
        return -self+other

    def __mul__(self,other):
        if not isinstance(other,Jet):
            return Jet([a*other for a in self.c])
        return Jet([sum(self.c[j]*other.c[n-j] for j in range(n+1))
                    for n in range(len(self.c))])

    __rmul__ = __mul__

    def inv(self):
        out=[Q(1)/self.c[0]]
        for n in range(1,len(self.c)):
            out.append(-out[0]*sum(self.c[j]*out[n-j] for j in range(1,n+1)))
        return Jet(out)

    def __truediv__(self,other):
        return self*(other.inv() if isinstance(other,Jet) else Q(1)/other)

    def __rtruediv__(self,other):
        return self.inv()*other


mu,load,kappa,C,q2=Q(1,1000),Q(1,4096),Q(3,2),Q(1,5),Q(1,96)
P0,F0,a2,b2 = Q(3,20),Q(1,3),Q(1,4),Q(1,3)  # a2,b2 are inverse squares
M0=Q(1,12)-mu-3*P0*P0
assert M0==Q(89,6000)


def forward(spectrum,eta,order,root=P0):
    """Return ordinary Taylor coefficients of log volume."""
    z=list(spectrum)
    initial=[a2,b2,Q(1,6),Q(607,1920),Q(1,12),Q(1,12),F0,root,0]+[0,1]*len(z)
    state=[Jet([h if isinstance(h,Quad) else Q(h)]) for h in initial]
    for m in range(order):
        a,b,r,ha,hb,hc,F,P,s = state[:9]
        x,y=state[9::2],state[10::2]
        K=sum(spectrum[l]*v*v for l,v in zip(z,y))
        W=b*sum(l*spectrum[l]*u*u for l,u in zip(z,x))
        dW=2*b*sum(l*spectrum[l]*u*v for l,u,v in zip(z,x,y))-2*hb*W
        D=eta*a*W
        dD=eta*a*(dW-2*ha*W)
        H=ha+hb+hc
        Y2=q2*(r/F)*(r/F)
        f1,f2=1-20*s,1-Q(200,23)*s
        u=mu*(1+load*(f1*f1+f2*f2-2))
        us=-2*mu*load*(20*f1+Q(200,23)*f2)
        fluid=kappa*r*(u+us)/2
        rho=r*u+((1+D)*P*P+F*(Y2+K+W+q2*a)+C*a)/2
        assert (ha*hb+hb*hc+hc*ha-kappa*rho).c[m]==0
        dp=-H*P-(dD*P+F*(Y2+K-W-q2*a)/2)/(1+D)
        rhs=[-2*ha*a,-2*hb*b,-H*r,
             -H*ha+kappa*(C+q2*F)*a+fluid,
             -H*hb+kappa*F*W+fluid,-H*hc+kappa*D*P*P+fluid,
             -P*F,dp,H]
        for l,xx,yy in zip(z,x,y):
            rhs.extend([yy,(P-H)*yy-(1-eta*a*P*P/F)*l*b*xx])
        new=[v.c[m]/(m+1) for v in rhs]
        for v,n in zip(state,new):
            v.c.append(n)
    return state[8].c


def moments(spec,n):
    return [sum(w*z**i for z,w in spec.items()) for i in range(n+1)]


def difference_factor(n,eta):
    # Factor for the actual derivative, without Taylor factorial.
    L=(1-eta*a2*P0*P0/F0)*b2
    T=F0+eta*a2*P0*P0
    return kappa*T*b2*2**(2*n-1)*(-L)**(n-1)


def twins(n):
    nodes=[i*i for i in range(n+1)]
    coeff={z:Q(1,prod(z-y for y in nodes if z!=y)) for z in nodes}
    norm=sum(x for x in coeff.values() if x>0)
    assert sum(x for x in coeff.values() if x<0)==-norm
    return [{z:M0*s*c/norm for z,c in coeff.items() if s*c>0} for s in (1,-1)]


def solve(A,B):
    """Exact square solve, or None on rank loss."""
    n=len(B)
    rows=[list(map(Q,row))+[Q(b)] for row,b in zip(A,B)]
    for j in range(n):
        pivot=next((i for i in range(j,n) if rows[i][j]),None)
        if pivot is None:
            return None
        rows[j],rows[pivot]=rows[pivot],rows[j]
        rows[j]=[x/rows[j][j] for x in rows[j]]
        for i in range(n):
            if i!=j:
                rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]


def weights(nodes,M):
    return dict(zip(nodes,solve([[z**i for z in nodes] for i in range(len(M))],M)))


def recover(jet,eta):
    """Use a signed interpolation measure for the known part of each Taylor coefficient."""
    seq=[M0]
    for n in range(1,(len(jet)-1)//2):
        order=2*n+2
        proxy=weights([j*j for j in range(n+1)],seq+[0])
        assert moments(proxy,n)==seq+[0]
        baseline=forward(proxy,eta,order)
        assert baseline[:order]==jet[:order]
        seq.append((jet[order]-baseline[order])*factorial(order)/difference_factor(n,eta))
        if n%2:
            continue
        r=n//2
        hankel=[seq[i:i+r+1] for i in range(r+1)]
        if solve(hankel,[0]*(r+1)) is None:
            polynomial=solve([row[:r] for row in hankel[:r]],[-seq[i+r] for i in range(r)])+[Q(1)]
            # On this 2pi torus the nodes are nonnegative integer squares.
            # After extracting zero, nonzero integer roots divide the constant.
            c=next(x for x in polynomial if x)
            assert c.denominator==1
            nodes=[j*j for j in range(abs(c.numerator)+1)
                   if sum(y*(j*j)**i for i,y in enumerate(polynomial))==0]
            assert len(nodes)==r
            out=weights(nodes,seq[:r])
            assert all(w>0 for w in out.values()) and moments(out,n)==seq
            return out,n,order
    raise AssertionError("Need more derivatives")


for eta in (0,12):
    for n in range(1,7):
        plus,minus=twins(n)
        order=2*n+2
        ja,jb=forward(plus,eta,order),forward(minus,eta,order)
        ma,mb=moments(plus,n),moments(minus,n)
        assert ma[:n]==mb[:n] and ma[n]>mb[n]
        assert ja[:order]==jb[:order]
        got=(ja[order]-jb[order])*factorial(order)
        assert got==difference_factor(n,eta)*(ma[n]-mb[n])
        assert (-1)**(n-1)*got>0
        if eta==12:
            print(f"n={n}, atoms={len(plus)}/{len(minus)}, first derivative order={order}, difference={got}")

# Derive the moments from the volume coefficients alone, with all launch controls fixed.
for target in ({0:M0}, {0:M0/4,4:3*M0/4}, twins(6)[1]):
    size=len(target)
    jet=forward(target,12,4*size+2)
    data,n,order=recover(jet,12)
    assert data==target and n==2*size and order==4*size+2
    print("Recovered",sorted(data),"through order",order,"including unknown support count")

# Original seven wave numbers and irrational scalar launch, now with R113 clocks.
full={(10*j)**2:Q((2 if j else 1)*comb(12,6+j),4096*100) for j in range(7)}
even,odd=[{z:2*v for j,(z,v) in enumerate(full.items()) if j%2==parity} for parity in (0,1)]
me,mo=moments(even,6),moments(odd,6)
assert me[:6]==mo[:6] and me[0]==Q(1,100)
assert me[6]-mo[6]==Q(1,100)*10**12*factorial(12)/2**11
original,plus,minus=[forward(spec,12,14,Quad(Q(0),Q(1))) for spec in (full,even,odd)]
assert plus[:14]==minus[:14]==original[:14]
assert plus[14]+minus[14]==2*original[14]
diff=plus[14]-minus[14]
assert diff==-Q(1,2)*Q(1217,3000)*Q(1,100)*10**12*Q(261,1000)**5/(14*13)
print("R112 launch with R113 load: even, odd and original agree through 13")
print("Even minus odd, t^14 coefficient",diff)

# Unknown support on the full integer lattice. Interlace seven new wave numbers.
grid=[(5*j)**2 for j in range(14)]
change={z:Q(1,prod(z-y for y in grid if z!=y)) for z in grid}
scale=min(full[z]/(-change[z]) for z in full)/2
other={z:full.get(z,0)+scale*change[z] for z in grid}
assert all(x>0 for x in other.values())
base,perturbed=moments(full,13),moments(other,13)
assert base[:13]==perturbed[:13] and perturbed[13]-base[13]==scale
H=[base[i:i+7] for i in range(7)]
assert solve(H,[0]*7) is not None
shift=[base[i+1:i+8] for i in range(7)]
assert solve(shift,[0]*7) is None
poly=solve([x[:6] for x in shift[:6]],[-x[6] for x in shift[:6]])+[Q(1)]
assert all(sum(y*z**i for i,y in enumerate(poly))==0 for z in full if z)
assert weights(list(full),base[:7])==full
print("Unknown support: 14 atoms mimic 7 through moment 12, shifted rank test closes at 13")
print("PASS")
