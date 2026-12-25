"""Direct four-qubit simulation of Readout and the endpoint measurements."""
from math import sqrt, cos, pi
from cmath import exp
from itertools import product

lam=165325
w=0.1
def q0(a):
    return 2*(16561/4176+159049/(29928*a)+1531441/(727272*a*a))+6/a
def gap(a):
    return (a-1)*(a-2)/(a*a)
def integral(f,a=1,b=2,n=2048):
    return sum((1 if i in [0,n] else 4 if i%2 else 2)*f(a+i*(b-a)/n)
               for i in range(n+1))*(b-a)/(3*n)
labels=list(product((0,1),repeat=4))
blank=[complex(x==(0,0,0,0)) for x in labels]

def norm2(x):
    return sum(abs(t)**2 for t in x)

def toggle(i,k):
    return i^(8>>k)

def op(t,k,axis):
    # Full unitary: a preparation H or a controlled flip onto a separate pointer.
    if axis=='H':
        return [(a*(-1)**labels[i][k]+t[toggle(i,k)])/sqrt(2) for i,a in enumerate(t)]
    if axis=='Z':
        return [t[toggle(i,k+2)] if labels[i][k] else a for i,a in enumerate(t)]
    return [(a+t[toggle(i,k)]+t[toggle(i,k+2)]-t[toggle(toggle(i,k),k+2)])/2
            for i,a in enumerate(t)]

def gate(t,b,k,axis,model):
    U=op(t,k,axis)
    assert norm2([a-c for a,c in zip(t,op(U,k,axis))])<1e-22
    projected=[(a-c)/2 for a,c in zip(t,U)]
    z=norm2(projected)
    def rate(a):
        r=pi/(lam*w)*(1-cos(2*pi*(a-b)/w))
        h=q0(a)
        u=2*sqrt(h)*r+r*r
        return lam*(u/(sqrt(h+u)+sqrt(h)) if model=='reduced' else u/(2*sqrt(h+z*u)))
    angle=integral(rate,b,b+w,256)
    assert abs(angle-pi)<pi/20000
    return [a+(exp(-1j*angle)-1)*c for a,c in zip(t,projected)]

def run(axes,model):
    t=gate(gate(blank,.75,0,'H',model),.875,1,'H',model)
    population=sum((a+b)*abs(v)**2 for (a,b,_,_),v in zip(labels,t))
    def rate(a,l):
        d=gap(a)
        if model=='reduced':
            return lam*l*d/(sqrt(q0(a)+l*d)+sqrt(q0(a)))
        return lam*l*d/(2*sqrt(q0(a)+population*d))
    phases=[exp(-1j*integral(lambda x:rate(x,l))) for l in range(3)]
    t=[phases[a+b]*v for (a,b,_,_),v in zip(labels,t)]
    t=gate(gate(t,2,0,axes[0],model),2.125,1,axes[1],model)
    assert abs(norm2(t)-1)<1e-11
    return sum(abs(v)**2 for v,(_,_,i,j) in zip(t,labels) if i==j)

for model in ['reduced','mean']:
    for axes in ['XZ','ZX']:
        win=run(axes,model)
        print(f"{model} {axes}: agree {win:.8f}")
        if model=='reduced':
            assert .98028<win<.98030
        else:
            assert abs(win-.5)<.000315
print("Five events per run: two preparations, free interval, two separate pointer couplings.")
print("PASS")
