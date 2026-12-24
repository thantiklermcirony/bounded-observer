"""R114 Alias. Fixed-point integer intervals in the certificate, no floating-point decisions."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")

R=Q(1,1000)
eps=Q(1,10**6)
rho=Q(1,10**5)
h=Q(1,10**30)
radius=Q(1,10**49)
order=40
A=[Q(0),Q(1,2),Q(3,20),Q(1)]
D=10**139


def up(x,y):
    return -((-x)//y)


class I:
    """Closed outward-rounded interval with denominator D."""
    def __init__(self,a,b=None):
        self.a,self.b=a,a if b is None else b
        assert self.a<=self.b

    def __add__(self,other):
        if not isinstance(other,I):
            other=box(other)
        return I(self.a+other.a,self.b+other.b)

    __radd__=__add__

    def __neg__(self):
        return I(-self.b,-self.a)

    def __sub__(self,other):
        return self+(-other)

    def __rsub__(self,other):
        return -self+other

    def __mul__(self,other):
        if isinstance(other,int):
            x,y=self.a*other,self.b*other
            return I(min(x,y),max(x,y))
        if not isinstance(other,I):
            other=box(other)
        z=(self.a*other.a,self.a*other.b,self.b*other.a,self.b*other.b)
        return I(min(z)//D,up(max(z),D))

    __rmul__=__mul__

    def __truediv__(self,other):
        if isinstance(other,int) and other>0:
            return I(self.a//other,up(self.b,other))
        if not isinstance(other,I):
            other=box(other)
        assert other.a>0
        return self*I(D*D//other.b,up(D*D,other.a))

    def __rtruediv__(self,other):
        return box(other)/self

    def mag(self):
        return Q(max(abs(self.a),abs(self.b)),D)

    def mid(self):
        return Q(self.a+self.b,2*D)

    def show(self,n):
        return f"[{(10**n*self.a)//D},{up(10**n*self.b,D)}] / 10^{n}"


def box(x,err=0):
    a,b=Q(x)-err,Q(x)+err
    return I((a*D).__floor__(),(b*D).__ceil__())


def series(parameters,k,limit,number):
    """Ordinary Taylor coefficients in s of dt/ds on the launch branch."""
    xi,lam,P0,eta=parameters
    zero=number(0)
    one=number(1)
    K0=3*(number(247)/9000+number(4)/3*(number(607)/1920+one/12)*xi-P0*P0)
    graph=[]

    class Node:
        def __init__(self,rule=None):
            self.values=[]
            if rule is not None:
                graph.append((self.values,rule))

        def __add__(self,o):
            a=self.values
            if isinstance(o,Node):
                b=o.values
                return Node(lambda n:a[n]+b[n])
            return Node(lambda n:a[n] if n else a[0]+o)

        __radd__=__add__

        def __neg__(self):
            return self*(-1)

        def __sub__(self,o):
            return self+(-o)

        def __rsub__(self,o):
            return -self+o

        def __mul__(self,o):
            a=self.values
            if isinstance(o,Node):
                b=o.values
                return Node(lambda n:sum((a[i]*b[n-i] for i in range(n+1)),zero))
            return Node(lambda n:a[n]*o)

        __rmul__=__mul__

        def inv(self):
            a=self.values
            g=Node()
            b=g.values
            def invcoef(n):
                if n==0:
                    return one/a[0]
                return -b[0]*sum((a[i]*b[n-i] for i in range(1,n+1)),zero)
            graph.append((b,invcoef))
            return g

    state=[Node() for _ in range(10)]
    a,b,z,ha,hb,hc,F,m,x,y=state
    initial=[one/4,one/3,one/6,number(607)/1920,one/12,one/12+xi,one/3,P0,zero,one]
    for var,value in zip(state,initial):
        var.values.append(value)
    s=Node(lambda n:one if n==1 else zero)
    invH=(ha+hb+hc).inv()
    G=b*x*x*K0
    K=y*y*K0
    wedge=a*G*eta
    P=m*(wedge+1).inv()
    invF=F.inv()
    Y2=z*z*invF*invF*(one/96)
    first=1-s*20
    second=1-s*(number(200)/23)
    material=(first*first+second*second-2-first*40-second*(number(400)/23))*(lam/4096)+1
    fluid=z*material*(number(3)/4000)
    rhs=[
        -2*ha*a*invH,-2*hb*b*invH,-z,
        -ha+((F*(one/96)+number(1)/5)*a*(number(3)/2)+fluid)*invH,
        -hb+(F*G*(number(3)/2)+fluid)*invH,
        -hc+(wedge*P*P*(number(3)/2)+fluid)*invH,
        -P*F*invH,
        -m-F*(Y2+K-G-a*(one/96))*invH*(one/2),
        y*k*invH,(P*invH-1)*y-(1-a*P*P*invF*eta)*b*x*k*invH
    ]
    for n in range(limit+1):
        for values,rule in graph:
            values.append(rule(n))
        if n<limit:
            for var,rate in zip(state,rhs):
                var.values.append(rate.values[n]/(n+1))
    return invH.values


def observe(parameters,k,limit,number,step):
    """H(w)/w^3 at w=j*step, j=1,...,5. Truncated polynomial only."""
    coeff=[2*x/((n+1)*(n+2)*(n+3)) for n,x in enumerate(series(parameters,k,limit,number))]
    out=[]
    for j in range(1,6):
        total=number(0)
        for v in reversed(coeff):
            total=total*(j*step)+v
        out.append(total)
    return out


# Trial centre from an exploratory high-precision fit. Exact rationals in this file.
centre=list(map(Q,(
    "-4.7262807343321802522153076196956309361113897534662286428719240899809896182212465607072736621687e-25",
    "0.49999999999963807987472052979447203598806160953387351127589721004403775885349714011959480826564",
    "0.15000000246809879926035784905457441896702583464608909776097595461708286762951878516212740065677",
    "7.1766634945901005985048826846059245989862837900040401797476873968049870691728237518433089369463"
)))


def analytic():
    """Bounds on the complex analytic launch branch for both parameter polydisks."""
    for xi,lam,P,eta in (A,centre):
        assert abs(xi)+rho<Q(".00005") and abs(lam)+rho<1 and abs(eta)+rho<12
        assert abs(P-Q(".15"))+rho<Q(".001")
        assert Q(1,4)<lam-radius<lam+radius<1 and eta>radius
    assert centre[3]-radius>7 and centre[3]+radius<8
    ha,hb=Q(607,1920),Q(1,12)
    assert ha+2*hb-Q(".00005")-Q(".03")>Q(".45")
    assert max(ha,hb+Q(".00005"))+Q(".01")<Q(".327")
    Kdiff=4*(ha+hb)*Q(".00005")+3*Q(".301")*Q(".001")
    assert Q(".013")<Q(89,6000)-Kdiff<Q(89,6000)+Kdiff<Q(".016")
    assert Q(".013")*20**2>5
    # Radii for the three expansion rates, five ordinary and two wave variables.
    assert Q(1,3)+Q(".02")<Q(".354") and Q(1,3)-Q(".02")>Q(".313")
    assert Q(1,6)+Q(".02")<Q(".187")
    a,b,z=Q(".27"),Q(".354"),Q(".187")
    F,Fmin,th=Q(".354"),Q(".313"),Q(".45")
    x,y,m,H=Q(".30"),Q("1.30"),Q(".171"),Q(".327")
    K=Q(".016")*y*y
    G=Q(".016")*b*x*x
    wedge=12*a*G
    assert wedge<Q(".002") and m/(1-wedge)<Q(".18")
    P=Q(".18")
    Y2=(z/Fmin)**2/96
    mat=(1+(2+sum((1+R*c)**2+2*c*(1+R*c) for c in (20,Q(200,23))))/4096)/1000
    assert mat<Q(".0011")
    sources=[(Q(1,5)+F/96)*a,F*G,wedge*P*P]
    grav=H+Q(3,2)*(max(sources)+z*mat/2)/th
    ordinary=max(2*H*a/th,2*H*b/th,z,P*F/th,m+F*(Y2+K+G+a/96)/(2*th))
    wave=max(21*y/th,(1+P/th)*y+(1+12*a*P*P/Fmin)*b*21*x/th)
    assert R*grav<Q(".01") and R*ordinary<Q(".02") and R*wave<Q(".30")
    assert 1/(3*th)<1 and h<rho and radius<rho/2
    print("Complex bounds passed: |s| <= 1/1000, parameter radii 1/100000, |H(w)/w^3| < 1")


def values(parameters,k):
    u=observe([box(x) for x in parameters],k,order,box,box(eps))
    for index in range(5):
        q=(index+1)*eps/R
        assert 0<q<1
        u[index]+=box(0,q**(order+1)/(1-q))
    return u


def inverse(matrix):
    # Invert the midpoint exactly. It only serves as a preconditioner.
    n=len(matrix)
    rows=[[v.mid() for v in line]+[Q(i==j) for j in range(n)] for i,line in enumerate(matrix)]
    for j in range(n):
        i=next(i for i in range(j,n) if rows[i][j])
        rows[i],rows[j]=rows[j],rows[i]
        rows[j]=[x/rows[j][j] for x in rows[j]]
        for i in range(n):
            if i!=j:
                rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    return [row[n:] for row in rows]


def inner(row,x):
    return sum(box(a)*b for a,b in zip(row,x))


def cosine(x):
    """Direct Taylor interval with derivative bound one, real arguments."""
    assert x.mag()<2
    out=term=box(1)
    for n in range(2,33,2):
        term=-term*x*x/(n*(n-1))
        out+=term
    return out+box(0,Q(2**33,factorial(33)))


def two_hypotheses(left,gap):
    def atan(q,n):
        return sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
    # Machin identity by two tangent doublings and a subtraction.
    x=Q(1,5)
    for _ in range(2):
        x=2*x/(1-x*x)
    assert (x-Q(1,239))/(1+x/239)==1
    lower=16*atan(5,12)-4*atan(239,13)
    upper=16*atan(5,13)-4*atan(239,12)
    pi=box((lower+upper)/2,(upper-lower)/2)
    size=2**126
    assert (pi*gap*(size//2-1)).mag()<Q('.854')<1-Q('.0002')
    duration=(left[4]*(5*eps)**3-left[3]*(4*eps)**3)/Q(".115")**2
    reference=Q(3184452937433823384007113698206481073502,10**54)
    wt=Q(".880715480001")
    a=duration-box(reference)
    b=a+gap
    wrongA=(pi*a*(size-1)).mag()**2
    overlap=cosine(pi*b*(size-1))*wt+cosine(pi*b)*(1-wt)
    assert wrongA<Q("1e-20") and overlap.mag()**2<Q("1e-20")
    count=Q(10**60,4)*Q(1,4096000)*2*Q(".1")**3/(9*(size-1))
    assert count>10**11
    print("A fifth incremental phase",duration.show(54))
    print("Restricted binary decision: <= 125-bit consecutive ladder excluded")
    print("126-bit consecutive ladder with four occupied levels, both ideal errors < 1e-20")


def main():
    analytic()
    left=values(A,21)
    right=values(centre,20)
    residual=[b-a for a,b in zip(left,right)]
    correction=(h/rho)**2/(rho*(1-(h/rho)**2))
    neighborhood=32*radius/rho**2
    cols=[]
    for j in range(4):
        low,high=centre[:],centre[:]
        low[j]-=h
        high[j]+=h
        v1,v2=values(low,20),values(high,20)
        cols.append([(v-u)/(2*h)+box(0,correction+neighborhood) for u,v in zip(v1,v2)])
    jac=list(zip(*cols))[:4]
    C=inverse(jac)
    norm=max(sum((inner(row,col[:4])-int(i==j)).mag() for j,col in enumerate(cols))
             for i,row in enumerate(C))
    error=max(inner(row,residual[:4]).mag() for row in C)
    print("Sup norm bounds on the parameter cube")
    print("||I-CJ|| <=",box(norm).show(24))
    print("||C residual|| <=",box(error).show(80))
    assert norm<Q(1,10) and error<radius/10
    assert norm*radius+error<radius
    print("Contraction certified. Coordinate radius 1e-49.")
    print("B centre (xi, lambda, P0, eta), shown with outward rounding")
    for x in centre:
        print(box(x,radius).show(51))
    print("Cumulative H values for A at j / 1000000")
    for j,q in enumerate(left,1):
        print(j,(q*(j*eps)**3).show(53))
    # The fifth coordinate varies by row norm times the parameter radius.
    change=radius*sum(col[4].mag() for col in cols)
    fifth=(residual[4]+box(0,change))*(5*eps)**3
    cycles=fifth/Q(".115")**2
    print("B-A at marks 1 to 4 = 0 at the certified root")
    print("B-A at mark 5, H gap",fifth.show(53))
    print("B-A at mark 5, phase cycles",cycles.show(51))
    assert fifth.a*10**43>844*D and fifth.b*10**43<845*D
    two_hypotheses(left,cycles)
    print("PASS")


if __name__=="__main__":
    main()
