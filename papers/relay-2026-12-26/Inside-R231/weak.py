"""R231 weak-response rate. Exact polynomial identities and quadrature."""
from fractions import Fraction as Q
from math import comb, factorial, fsum, sin, cos, sqrt, exp

def exact():
    # Tensor-product reconstruction, one-dimensional building blocks.
    def basis(i):
        p=[Q(1)]
        for j in range(7):
            if i==j:continue
            p=[(-j*x+y)*Q(1,i-j) for x,y in zip(p+[0],[0]+p)]
        return p
    def average(p):
        return [sum(v*comb(k,m)*Q(1,k-m+1) for k,v in enumerate(p) if k>=m)
                for m in range(7)]
    def undo(p):
        # Invert the unit forward-average triangular operator.
        z=[Q(0)]*7
        for m in reversed(range(7)):z[m]=p[m]-average(z)[m]
        assert average(z)==p
        return z
    for m in range(7):
        for k in range(7):
            assert sum(i**k*basis(i)[m] for i in range(7))==int(k==m)
            assert sum(Q((i+1)**(k+1)-i**(k+1),k+1)*undo(basis(i))[m]
                       for i in range(7))==int(k==m)
    # Two eigenspaces of E have eigenvalues u,v with u+v=1, uv=-1/2.
    # J in the unrotated frame is diag(1,-1,0).
    S=[[Q(0),Q(1,2),Q(1,2)],[Q(1,2),Q(1),Q(0)],[Q(1,2),Q(0),Q(1)]]
    tr=sum(S[i][i] for i in range(3))
    J=[1,-1,0]
    c=sum(J[i]*(sum(x*x for x in S[i])-tr*S[i][i]/3) for i in range(3))/2
    assert c==Q(-1,24)
    print("98 univariate reconstruction checks. Principal coefficient",c)
    print("Mean coefficient",c/2)
    for k in (3,4,5,8):
        count=comb(k+4,4)-3
        rows=32*comb(k+1,4)
        print("Degree",k,"columns",count,"tests",rows,"phase exponent",Q(3*(k-2),4*(k+3)))

def bump(t):
    # Standard smooth compact bump. Coefficients of (t+z)^j expansion.
    d=1-16*t*t
    if d<0.002:return [0.]*5
    u=[1/d]
    for j in range(1,5):
        u.append((32*t*u[j-1]+(16*u[j-2] if j>1 else 0))/d)
    p=[exp(1-u[0])]
    for j in range(1,5):p.append(-sum(i*u[i]*p[j-i] for i in range(1,j+1))/j)
    return [x*factorial(j) for j,x in enumerate(p)]

eigs=[(1+sqrt(3))/2,(1-sqrt(3))/2,0.]
js=[(e*e-.25)/(e*e+.5) for e in eigs]
assert abs(sum(js))<1e-14

def density(t,n):
    # Hold the variation window constant on the support of p.
    p=bump(t)
    if p[0]==0:return 0.,0.
    ct,st,cn,sn=cos(t),sin(t),cos(n*t),sin(n*t)
    slow=[ct,-st,-ct,st,ct]
    fast=[cn,-sn,-cn,sn,cn]
    r=1./n
    a=[sum(comb(j,k)*slow[k]*p[j-k] for k in range(j+1)) for j in range(5)]
    u=[sum(comb(j,k)*a[k]*fast[j-k]*r**(7-j+k) for k in range(j+1)) for j in range(5)]
    A=ct+u[0]
    # b=q-1 is evaluated without cancellation.
    b=-(u[2]+u[0])/A
    bp=-(u[3]+u[1]+b*(-st+u[1]))/A
    bpp=-(u[4]+u[2]+2*bp*(-st+u[1])+b*(-ct+u[2]))/A
    c=[1+b*e for e in eigs]
    d=c[0]*c[1]
    N=sqrt(d)
    z=[bp*e/x for e,x in zip(eigs,c)]
    zz=[bpp*e/x-w*w for e,x,w in zip(eigs,c,z)]
    nu=sum(z)/2
    L=[sum(z)-x for x in z]
    Lp=[sum(zz)-x for x in zz]
    k=[x/(2*N) for x in L]
    v=[(x-nu*y)/(2*d) for x,y in zip(Lp,L)]
    # delta log h_i = h_i j_i - mean(h_j j_j)
    first=[d/x*j*y for x,j,y in zip(c,js,L)]
    second=[d/x*j*(y*y+w) for x,j,y,w in zip(c,js,L,Lp)]
    dl=[x-sum(first)/3 for x in first]
    dlp=[x-sum(second)/3 for x in second]
    dk=[x/(2*N) for x in dl]
    dv=[(x-nu*y)/(2*d) for x,y in zip(dlp,dl)]
    T=sum(v)+sum(x*x for x in k)
    dT=sum(dv)+2*sum(x*y for x,y in zip(k,dk))
    spatial=sum((x+sum(k)*y)*(dx+sum(dk)*y+sum(k)*dy)
                for x,y,dx,dy in zip(v,k,dv,dk))
    return 2*d*N*(T*dT+spatial),p[0]**2

def experiment(n,N):
    # Uniform midpoint quadrature. Normalize by integral of p^2.
    a,b=zip(*(density((j+.5)/N*.5-.25,n) for j in range(N)))
    return fsum(a)*n**6/fsum(b)

if __name__=="__main__":
    exact()
    print("Frequency, normalized response times n^6, ratio to leading term")
    for n in (128,256,512,1024,2048):
        v=experiment(n,2*n)
        w=experiment(n,4*n)
        assert abs(v-w)<1.e-10
        print(n,format(w,'.9f'),format(-48*w,'.7f'))
    assert abs(w*48+1)<.001

