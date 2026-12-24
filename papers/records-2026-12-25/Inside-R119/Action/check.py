"""R119. Ideal model tests with the Python standard library. No observations supplied."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as R
from itertools import combinations, product
from math import cos
from random import Random
getcontext().prec = 55

# Dynamics in proper time, then reparametrize the entire system by r.
# Slots: a b c   Ha Hb Hc   F P   Y Ydot   u udot   rdot   w1 w2 w3    wdot1 wdot2 wdot3.
k,ell,C,q,KAP = D(2), (D(1), D(2), D(3)), D('.2'), D('.1'), D('1.5')
def flow(x,eta,mu):
    a,b,c,A,B,L,F,P,Y,T,u,v,dr,*rest=x
    w,z=rest[:3],rest[3:]
    H=A+B+L
    W=(k*u/b)**2
    D0=eta*W/a**2
    alpha=eta*P**2/(F*a**2)
    dD=2*eta/a**2*((k/b)**2*u*v-(B+A)*W)
    dust=mu/(a*b*c)
    ref=[(l*w0/a0)**2 for l,w0,a0 in zip(ell,w,x[:3])]
    rho=dust+((1+D0)*P**2+F*(T*T+v*v+W+(q/a)**2)+C/a**2
              +sum(ref)+sum(t*t for t in z)+dr**2)/2
    fields=[(C+F*q*q)/a**2,F*W,D0*P*P]
    expansion=[KAP*(f+s+dust/2)-H*h for f,s,h in zip(fields,ref,x[3:6])]
    dP=(-F*(T*T+v*v-W-(q/a)**2)/2-dD*P)/(1+D0)-H*P
    wz=[-H*h-(l/a0)**2*w0 for l,h,w0,a0 in zip(ell,z,w,x[:3])]
    yp=[a*A,b*B,c*L,*expansion,-P*F,dP,T,(P-H)*T,v,
        (P-H)*v-(1-alpha)*(k/b)**2*u,-H*dr,*z,*wz]
    return [s/dr for s in yp],rho,alpha

def step(x,h,f):
    def off(v,s):
        return [xi+s*vi for xi,vi in zip(x,v)]
    a=f(x)
    b=f(off(a,h/2))
    c=f(off(b,h/2))
    d=f(off(c,h))
    return [xi+h*(ai+2*bi+2*ci+di)/6 for xi,ai,bi,ci,di in zip(x,a,b,c,d)]

def initial(eta,mu):
    x=list(map(D,'2 1.4 1.7 0 .22 .18 .4 .15 0 .06 .26 -.11 .125 .16 .12 .18 .12 -.18 .16'.split()))
    rho=flow(x,eta,mu)[1]
    x[3]=(KAP*rho-x[4]*x[5])/(x[4]+x[5])
    return x

def record(eta,mu,x,h):
    # Only the five amplitudes are passed to infer(). The geometric quantities are
    # retained separately to test the ODE and never passed to the reconstruction.
    rows={}
    def save(j,y):
        a,b,c,A,B,L,F,P,Y,T,u,v,dr,*rest=y
        _,rho,alpha=flow(y,eta,mu)
        assert abs(A*B+A*L+L*B-KAP*rho)<D('1e-16')
        assert abs(a*b*c*dr-x[0]*x[1]*x[2]*x[12])<D('1e-16')
        assert abs(a*b*c*F*T-x[0]*x[1]*x[2]*x[6]*x[9])<D('1e-16')
        assert 0<=alpha<1
        rows[j]=[Y,u,*rest[:3]]
    save(0,x)
    for sign in (-1,1):
        y=x
        for m in range(1,3):
            for _ in range(16):
                y=step(y,sign*h/16,lambda r:flow(r,eta,mu)[0])
            save(sign*m,y)
    return rows

def infer(rows,h,mu):
    def grad(i):
        return (rows[1][i]-rows[-1][i])/(2*h)
    def lap(i,j=0):
        return (rows[j+1][i]+rows[j-1][i]-2*rows[j][i])/h**2
    phi=lap(0)/grad(0)
    Q={j:[-lap(i+2,j)/(l*l*rows[j][i+2]) for i,l in enumerate(ell)] for j in (-1,0,1)}
    qa,qb,qc=Q[0]
    alpha=1+(lap(1)-phi*grad(1))/(k*k*qb*rows[0][1])
    xi=alpha*qb*qc/phi**2
    def logscale(j,i):
        return sum(v.ln() for v in Q[j])/4-Q[j][i].ln()/2
    B=[]
    for i,l in enumerate(ell):
        dl=(logscale(1,i)+logscale(-1,i)-2*logscale(0,i))/h**2
        B.append(dl/KAP-l*l*Q[0][i]*rows[0][i+2]**2)
    B[0]-=C*qa
    F=(B[1]-B[2])/((1-alpha)*k*k*qb*rows[0][1]**2)
    delta=B[2]-F*alpha*k*k*qb*rows[0][1]**2
    unused=B[0]-F*q*q*qa-delta
    Lambda=mu**2*(qa*qb*qc).sqrt()/(4*delta**2)
    eta=xi*F*Lambda**2
    return xi,F,Lambda,eta,unused

def grav():
    print('Three reference pairs with full Einstein backreaction. Centered finite differences.')
    print(' true eta    recovered eta       recovered F  recovered Lambda    x residual')
    for raw in [0,2,6,10]:
        eta,mu=D(raw),D('.07')
        x=initial(eta,mu)
        Lambda=x[0]*x[1]*x[2]*x[12]
        exact=eta/(x[6]*Lambda**2)
        prev=None
        for h in map(D,['.00008','.00004','.00002']):
            rows=record(eta,mu,x,h)
            xi,F,L,recovered,unused=infer(rows,h,mu)
            err=max(abs(a-b) for a,b in zip([xi,F,L,recovered,unused],[exact,x[6],Lambda,eta,D(0)]))
            if prev is not None:assert D('3.9')<prev/err<D('4.1')
            prev=err
        print('%9d %16.8f %17.9f %17.9f    %.2e'%(raw,recovered,F,L,unused))
        assert err<D('.001')
        scaled=[2*v if i<3 else v/2 if i in (3,4,5,7,9,11,12,16,17,18) else v for i,v in enumerate(x)]
        twin=record(eta*16,mu*2,scaled,h)
        assert max(abs(rows[j][i]-twin[j][i]) for i in range(5) for j in rows)<D('1e-48')
        assert abs(infer(twin,h,2*mu)[3]-16*recovered)<D('1e-30')
    print('Unseen scale: identical records for four rescaled histories, eta multiplied by 16.')
    for eta in (0,2,6,10):
        for j in (0,1,7):
            F,P2,K,a2,b2=R(1,3),R(217,9000),R(1,100),4,3
            alpha=eta*P2/(F*a2)
            contrast=-alpha*j*j/b2-F*K/4-P2/4
            assert contrast==-R(247+217*eta*j*j,36000)
    print('12 rational checks on the earlier zero-load spectator contrast.')

def meter():
    # Exact margins from energy and time bounds.
    h,delta=R(1,30),R(1,12)
    assert 6*h*h<delta**2 and 1+2*(1+delta)**2+delta**2<4
    assert (1-4*delta*h)*h>R(1,32)
    assert 2*(1-delta)**2-8*delta>1 and 2*(1+delta)**2+8*delta<4
    assert R(2,5000)<R(1,2*32**2)
    def model(x):
        s,a,b,c,ds,da,db,dc=x
        R2=a*a+b*b
        return [ds,da,db,dc,-s-(a*a-b*b)/2,-a*(1+s+R2+c*c),-b*(1-s+R2+c*c),-c*(1+R2)]
    def energy(x):
        s,a,b,c=x[:4]
        return sum(v*v for v in x)/2+s*(a*a-b*b)/2+(a*a+b*b)**2/4+c*c*(a*a+b*b)/2
    for sign in [1,-1]:
        x=list(map(float,[sign,1,1,0,0,0,0,1]))
        dt=1/100000
        for n in range(1,3334):
            x=step(x,dt,model)
            if x[3]>=1/32:break
        t=n*dt
        shift=sign*x[0]-cos(t)
        assert 1/32<t<1/30 and sign*(x[2]-x[1])>1/2048 and abs(energy(x)-3)<1e-12
        assert 11/576<shift/t**4<13/72
        print('source %+d, first sampled crossing %.5f, probe difference %+.9f, signed backreaction %.9e'
              %(sign,t,x[1]-x[2],shift))

def fourth():
    # Direct polarization of 8 times the determinant action's quartic at c=1.
    rng=Random(795)
    sign=(1,-1,-1,-1)
    def add(x,y):
        return [[a+b for a,b in zip(X,Y)] for X,Y in zip(x,y)]
    def quartic(x):
        S=[[sum(t*a*b for t,a,b in zip(sign,u,v)) for u in x] for v in x]
        return 2*sum(s*s for row in S for s in row)-sum(row[i] for i,row in enumerate(S))**2
    def second(x,i,m,j,n):
        z=[row[:] for row in x]
        total=0
        for a,b in product([-1,1],repeat=2):
            z[i][m]+=a
            z[j][n]+=b
            total+=a*b*quartic(z)
            z[i][m]-=a
            z[j][n]-=b
        return total
    for size in [2,3,4]:
        for _ in range(4):
            H=[[[rng.randint(-3,3) for _ in sign] for _ in sign] for _ in range(size)]
            for h in H:
                for i,j in combinations(range(4),2):h[j][i]=h[i][j]
            T=[[[h[i][j] for j in range(4)] for h in H] for i in range(4)]
            zero=[[0]*4 for _ in H]
            offset=None
            for i,j in product(range(size),repeat=2):
                total=0
                for m,n in product(range(4),repeat=2):
                    def q(u):return second(u,i,m,j,n)
                    total+=q(add(T[m],T[n]))-q(T[m])-q(T[n])+q(zero)
                gram=sum(sign[m]*sign[n]*H[i][m][n]*H[j][m][n] for m,n in product(range(4),repeat=2))
                rest=total-64*gram
                if i!=j:assert rest==0
                elif offset is None:offset=rest
                else:assert rest==offset
    print('12 integer polarizations of the full quartic Hessian, including off-diagonal terms.')

def couplings():
    rng=Random(387)
    count=0
    for n in range(2,9):
        ids=list(product(range(n),repeat=3))
        for rep in range(11):
            sym={tuple(sorted(t)):R(rng.randint(-4,4)) for t in ids}
            T={t:sym[tuple(sorted(t))] for t in ids}
            if rep==0:T={(i,j,k):R((i==j)*(k+1)+(j==k)*(i+1)+(i==k)*(j+1)) for i,j,k in ids}
            trace=[sum(T[i,j,j] for j in range(n)) for i in range(n)]
            C={(i,j,k):T[i,j,k]-(j==k)*trace[i]/n for i,j,k in ids}
            b=[R(n,n-1)*sum(C[j,i,j] for j in range(n)) for i in range(n)]
            assert all(T[i,j,k]==C[i,j,k]+(j==k)*b[i]/n for i,j,k in ids)
            gap=3*n*sum(x*x for x in C.values())-2*(n-1)*sum(x*x for x in T.values())
            assert gap>=0 and (rep!=0 or gap==0)
            count+=1
    print(count,'exact cubic reconstructions, including 7 sharp norm examples.')
    def spread(A):
        n=len(A)
        return R(sum(v*v for row in A for v in row),n)-R(sum(A[i][i] for i in range(n))**2,n*n)
    for n in range(2,9):
        M=[[i*j+1 for i in range(n)] for j in range(n)]
        for kind in ['bend','curvature','form']:
            if n<5 and kind=='form':continue
            B=[[int(i==j and (i==0 if kind=='bend' else i>=(1 if kind=='curvature' else 3) and (kind!='form' or i<5)))
                for i in range(n)] for j in range(n)]
            S=[spread([[M[i][j]+t*B[i][j] for j in range(n)] for i in range(n)]) for t in range(3)]
            assert S[2]-2*S[1]+S[0]==2*spread(B)>0
    print('18 three-load spread tests for bend, constant curvature and a five-form.')
if __name__=='__main__':
    grav()
    meter()
    fourth()
    couplings()
