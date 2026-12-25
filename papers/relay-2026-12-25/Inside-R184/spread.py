"""Numerical construction for Spread §§2–3. Standard library. No exact root claims."""
import math
from cmath import exp, phase

pi=math.pi
a, b = 2.9813893755, 5.719803139
p=[math.sin(b-a), -math.sin(b), math.sin(a)]
p=[x/sum(p) for x in p]
v=sum(t*x*exp(1j*x) for t,x in zip(p,[0,a,b]))
V=abs(v)
theta=phase(-v)
C=a*p[1]+b*p[2]+V
B=(a*(1-math.cos(a-theta))-C*(1-math.cos(a)))/math.sin(a)
A=-C*(1-math.cos(theta))-B*math.sin(theta)
print(f"Approximate triangle C={C:.12f}  A={A:.7f}  V={V:.7f}")
print(f"Predicted limits {A*V**2:.7f} and {2*A*V**2:.7f}")
def linear(m, r):
    data=[row+[z] for row,z in zip(m,r)]
    for i in range(len(data)):
        k=max(range(i,len(data)),key=lambda k:abs(data[k][i]))
        data[k],data[i]=data[i],data[k]
        q=data[i][i]
        assert abs(q)>1e-10
        data[i]=[x/q for x in data[i]]
        for j in range(len(data)):
            if j!=i:
                c=data[j][i]
                data[j]=[x-c*y for x,y in zip(data[j],data[i])]
    return [r[-1] for r in data]

def run(N,L):
    Y=2*pi*N
    Z=2*pi*N**4
    base=[0.,0.,0.,Y]+([Z] if L==3 else [])
    scales=[1.,1.,1.,1/Y]+([Y/Z**2] if L==3 else [])
    def law(x):
        phases=[0.,a,b]+x[L+2:]
        return [(t*s,f+y,exp(1j*f)) for t,s,f,y in zip(x,scales,phases,base)]
    def residual(x):
        points=law(x)
        r=[sum(t for t,_,_ in points)-1]
        for k in range(L):
            z=sum(t*s**k*f for t,s,f in points)/(Y if k==2 else 1.)
            r.extend([z.real,z.imag])
        return r
    x=p+[V,theta] if L==2 else p+[V,V,theta,theta+pi]
    h=1e-5
    for _ in range(9):
        r=residual(x)
        if max(map(abs,r))<2e-15:
            break
        cols=[]
        for k in range(len(x)):
            y=x[:]; y[k]+=h
            u=residual(y)
            y[k]-=2*h
            cols.append([(i-j)/(2*h) for i,j in zip(u,residual(y))])
        dx=linear([list(c) for c in zip(*cols)],r)
        x=[t-d for t,d in zip(x,dx)]
    assert max(map(abs,residual(x)))<1e-12
    points=law(x)
    assert min(t for t,_,_ in points)>0
    mean=sum(t*s for t,s,_ in points)
    var=sum(t*(s-mean)**2 for t,s,_ in points)
    e=mean-C
    assert e>0
    print(f"L={L} N={N:5d}  e={e:.7g}  e*Var={e*var:.6f}  relative SD={math.sqrt(var)/mean:.3f}")
    return e*var
for L in [2,3]:
    vals=[run(N,L) for N in [10,100,1000,10000]]
    assert abs(vals[-1]-(L-1)*A*V**2)<0.001
print("Scaled moment residuals < 1e-12 with phases evaluated modulo exact periods.")
print("PASS")
