"""Independent finite-action variation checks. Requires mpmath."""
from mpmath import mp
mp.dps = 80
R = mp.mpf
K, H = R("72.5"), R("73.5")  # incoming and outgoing at the write
r2, B = R(1)/4096**2, R(1)/1024
word = R(3)/16
extra = (word-word**2/2)/H
zero = mp.zero
def cell(q):
    def chart(x,y):
        return x,y,mp.sqrt(1-q*(x*x+y*y))
    def shift(x,y,p):
        # Pure isometry sending the pole to chart(x,y)
        z=chart(x,y)[2]
        b=x*p[0]+y*p[1]
        a=p[2]-q*b/(1+z)
        return p[0]+a*x,p[1]+a*y,z*p[2]-q*b
    def chord(x,y):
        return sum((x[i]-y[i])**2 for i in (0,1))+((x[2]-y[2])**2/q if q else 0)
    def edge(k,x,y,t,f,ee):
        return k*(r2*chord(x,y)+t*t)/2+f*t+(B+ee)*mp.log(k)
    def cost(k,x,y,t,ee):
        return k*(r2*chord(x,y)+t*t)/2+B+ee
    S=chart(R(".03"),R("-.02"))
    L=chart(R(".04"),R(".01"))
    D=chart(-L[0],-L[1])
    N=chart(-S[0]*K/H,-S[1]*K/H)
    ti=1/K
    to=(1-word)/H
    fl=cost(K,S,L,ti,0)
    fr=cost(K,S,D,ti,0)
    fn=fl+cost(H,L,N,to,extra)
    assert abs(fn-fr-cost(H,D,N,to,extra))<R("1e-70")
    x0=[N[0],N[1],ti+to,fn]
    z0=[zero]*4
    def A(x,z,charged=True,priced=True):
        north=chart(x[0],x[1])
        h,j,u,s=z
        f=word if charged else zero
        ee=extra if priced else zero
        def edges(h,j,u,s):
            out=zero
            for i,p in enumerate((L,D)):
                moved=shift(h,j,p)
                out+=edge(K,S,moved,ti+u,zero,zero)
                out+=edge(H*mp.exp(s if i==0 else 0),moved,north,x[2]-ti-u,f,ee)
            return out
        return edges(h,j,u,s)-edges(*z0)-s*(x[3]-fl)
    def dz(x,i,g=True,e=True):
        return mp.diff(lambda t:A(x,z0[:i]+[t]+z0[i+1:],g,e),zero)
    assert max(abs(dz(x0,i)) for i in range(4)) < R("1e-65")
    assert abs(dz(x0,2,False)-2*word)<R("1e-65")
    assert abs(dz(x0,3,True,False)+extra)<R("1e-65")
    M=mp.matrix(4)
    for i in range(4):
        for j in range(4):
            M[i,j]=mp.diff(lambda y:dz(x0[:j]+[y]+x0[j+1:],i),x0[j])
    det=abs(mp.det(M))
    target=(2*L[2]*H*r2)**2*(2*H)
    assert abs(det-target)<R("1e-65")
    assert abs(A(x0,z0))<R("1e-70")
    # The ordinary vertex variation at a free top, compared with the frame derivative.
    u=R(".002")
    def same_vertex(t):
        return K*t*t+H*((t-u)**2+t*t)/2
    assert abs(mp.diff(same_vertex,zero)+H*u)<R("1e-65")
    print("q=%2d   all 4 frame slopes below 1e-65    |mixed determinant| %s"%(q,mp.nstr(det,12)))

print("Finite action at a write. 80 decimal digits. Tests are numerical.")
for q in (1,0,-1,-2):
    cell(q)
print("Deleting the charge term gives clock slope",mp.nstr(2*word,10))
print("Deleting the word cost gives scale slope",mp.nstr(-extra,12))
defect=extra-(word-word**2/2)/(H+1)
assert defect>0
print("First retuned crossing against zero, route mismatch",mp.nstr(defect,12))
# Momentum k dependence for power-law responses.
a,b=R("64.5"),R("65.5")
R1,R2=a/b,(a/b)**2
print("Matched at k=64.5. Ratios for exponents 1 and 2 at the next step",mp.nstr(R1,12),mp.nstr(R2,12))
print("Half separation",mp.nstr((R1-R2)/2,12))
assert (R1-R2)/2>R(".0075")
# The three-level coefficient obstruction: test 8 strictly ordered scale triples.
for j in range(8):
    i=R("64.5")+j
    l=i+1
    k=i+2
    for m,n in [(R(2),-2*l),(R(1),R(-50)),(R(-2),R(3))]:
        x,y,z=i*m+n,l*m+n,k*m+n
        assert (k-l)*x*y+(l-i)*y*z==(k-i)*y*y
        assert l*x+i*y!=0 and k*y+l*z!=0
print("Three-level obstruction tested on eight triples, including zero middle derivative.")

# A finite space-time region. Each interior edge occurs once, touching two frames.
def ring():
    width,last=8,4
    vertices=lambda n: range(n%2,width,2)
    cells=[(n,j) for n in range(1,last) for j in vertices(n-1)]
    x={(0,i):(zero,zero,zero,zero) for i in vertices(0)}
    symbols={}
    def energy(k,V,W,f):
        return k*((V[2]-W[2])**2+r2*sum((V[i]-W[i])**2 for i in (0,1)))/2+B+(f-f*f/2)/H
    def price(k,V,W,f):
        t=W[2]-V[2]
        return k*(t*t+r2*sum((V[i]-W[i])**2 for i in (0,1)))/2+f*t+(B+(f-f*f/2)/H)*mp.log(k)
    for i in vertices(1):
        v=(R(i-3)/200,R(i%3-1)/120,1/K)
        x[1,i]=(*v,energy(K,x[0,0],v,0))
        for j in ((i-1)%width,(i+1)%width):
            symbols[0,j,i]=zero
    for n,j in cells:
        l,r=(j-1)%width,(j+1)%width
        s=x[n-1,j]
        a,b=x[n,l],x[n,r]
        k=K+n
        f,g=symbols[n-1,j,l],symbols[n-1,j,r]
        u,v=(word,word) if (n,j)==(1,0) else (g,f)
        symbols[n,l,j],symbols[n,r,j]=u,v
        new=[(1-1/(2*k))*(a[t]+b[t])-(1-1/k)*s[t] for t in range(3)]
        new[2]+=(f+g-u-v)/(2*k)
        fl=a[3]+energy(k,a,new,u)
        fr=b[3]+energy(k,b,new,v)
        assert abs(fl-fr)<R("1e-70")
        x[n+1,j]=(*new,fl)
    def action(controls):
        def apply(V,h): return tuple(V[i]+h[i] for i in range(3))
        total=zero
        for (n,i,j),f in symbols.items():
            A=controls.get((n,j),(zero,)*4)
            C=controls.get((n+1,i),(zero,)*4)
            s=A[3] if i==(j-1)%width else zero
            X,Y=x[n,i],x[n+1,j]
            total+=price((K+n)*mp.exp(s),apply(X,A),apply(Y,C),f)
            total-=price(K+n,X,Y,f)+s*(Y[3]-X[3])
        return total
    for c in cells:
        for i in range(4):
            slope=mp.diff(lambda t:action({c:[zero]*i+[t]+[zero]*(3-i)}),zero)
            assert abs(slope)<R("1e-65")
    def pair(a,b):
        return action({(1,0):[zero,zero,a,zero],(2,1):[zero,zero,b,zero]})
    assert abs(mp.diff(pair,(zero,zero),(1,1))+H)<R("1e-65")
    print("Planar ring: 12 cells, 32 unique edges, 48 control derivatives below 1e-65.")
    print("Adjacent clock frames share one edge. Mixed derivative:",mp.nstr(-H,6))

ring()
