"""Construct the finite machines, check the inverse and compare two candidate dynamics."""
from itertools import product
from math import sqrt,atanh,log
from fractions import Fraction as Q
def fib(n):
    a,b=0,1
    for _ in range(n):a,b=b,a+b
    return a
def build(h):
    # Strings here are newest first, as in the Lean theorem.
    space={p for p in product((0,1),repeat=h+1) if all(a*b==0 for a,b in zip(p,p[1:]))}
    assert len(space)==fib(h+3)
    a=sum(x[0]==0 for x in space)
    assert (a,len(space)-a)==(fib(h+2),fib(h+1))
    maps=[]
    for command in (0,1):
        shift={w:((1-w[0])*command,)+w[:-1] for w in space if w[-1]==0}
        assert len(set(shift.values()))==len(shift)
        shift.update(zip(sorted(space-shift.keys()),sorted(space-set(shift.values()))))
        assert set(shift)==set(shift.values())==space
        maps.append(shift)
    def run(bit,u,path):
        assert u[0]==bit
        if len(path)==h:
            end=u
            for c in path[::-1]:
                end=inverse[c][end]
            assert end==(u[-1],)+(0,)*h
            return
        for c in range(2):run(c*(1-bit),maps[c][u],path+(c,))
    inverse=[{v:k for k,v in m.items()} for m in maps]
    for b in (0,1):run(b,(b,)+(0,)*h,())
for h in range(13):build(h)
print('PASS permutation construction, every command word through 12 steps, exact inverse')
a=b=1; q=sqrt(5); r=q/3; inc=2*log((1+q)/2)
for h in range(251):
    D=a*a+b*b
    J=a*a+4*a*b-b*b
    assert 5*D*D-J*J==4
    assert D==fib(2*h+3) and a+b==fib(h+3)
    Dnext=(a+b)**2+a*a
    Jnext=(a+b)**2+4*(a+b)*a-a*a
    assert (2*Dnext,2*Jnext)==(3*D+J,5*D+3*J)
    # No cancellation in the inverse using the exact ratio J / D.
    assert Q(Jnext,Dnext)==(3*Q(J,D)+5)/(3+Q(J,D))
    assert Q(J,D)==(3*Q(Jnext,Dnext)-5)/(3-Q(Jnext,Dnext))
    if h<=8:
        z=J/(q*D)
        znext=Jnext/(q*Dnext)
        assert abs(znext-(z+r)/(1+z*r))<1e-14
        assert abs(atanh(znext)-atanh(z)-inc)<1e-7
        print('%2d states %3d same-end pairs %5d bounded %.9f shown %.3f'%(h,a+b,D,z,z))
    a,b=a+b,a
print('PASS exact quadratic, forward and reverse maps through 250 steps')
def energy(u):return sum(i*i for i in u)
def act(m,u):a,b,c,d=m;x,y=u;return (a*x+b*y,c*x+d*y)
def residual(m,u):
    a,b,c,d=m; v=act(m,u)
    return energy(act(m,v))-energy(m)*energy(v)+(a*d-b*c)**2*energy(u)
tests=good=0
for m in product(range(-3,4),repeat=4):
    a,b,c,d=m
    if a*d==b*c:continue
    tests+=1
    agrees=all(residual(m,u)==0 for u in [(1,0),(0,1),(1,1)])
    assert agrees==(c*c==b*b and (a-d)*(b-c)==0)
    good+=agrees
print('PASS normality criterion across',tests,'invertible integer matrices,',good,'pass')
for m in [(1,1,1,0),(1,1,0,1)]:
    w=(1,1);counts=[]
    for i in range(4):
        counts.append(energy(w));w=act(m,w)
    print(m,'same-end pairs',counts)
assert residual((1,1,0,1),(1,1))==-3
