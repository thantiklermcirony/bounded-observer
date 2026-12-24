from fractions import Fraction as F
from pathlib import Path
import importlib.util, sys
sys.dont_write_bytecode=True
folder=Path(__file__).resolve().parent
lib=folder.parent/'Inside-R110/Through/check.py'
import hashlib
for name in ('Through/check.py','Quantum/check.py'):
    assert hashlib.sha256((lib.parents[1]/name).read_bytes()).hexdigest() == {
        'Through/check.py':'48820d35be4f6bfd647a49d9179ee00034f4e944e07b47741e3c87eb92227115',
        'Quantum/check.py':'7dd36d46fb61445c520a6d59602e3549af0399a51d3a261033f2e53d31e83807'
    }[name]
spec=importlib.util.spec_from_file_location("initial",lib)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
q=m.q
box=q.asbox
eps=F("1e-8")
u=q.unit
amp=F("0.3")
def sweep(sign,N,order):
    data=m.start(sign,2*eps,eps)
    step=box((1-2*eps)/N)
    jump=q.Ball(0,step.hi)
    hits=[]
    for i in range(N):
        step_start=data[1]
        # Duplicate the first-exit box independently of the endpoint update.
        region=[q.widen(x) for x in data]
        jets=q.field("active",amp)
        for _ in range(40):
            slopes=jets(region,1)
            end=[x+jump*b[1] for x,b in zip(data,slopes)]
            if all(x.inside(y) for x,y in zip(end,region)):break
            region=[y if x.inside(y) else q.widen(q.cover(x,y)) for x,y in zip(end,region)]
        else:raise ArithmeticError
        z,t,p,x,v,w,b,U,E,B,L,J,R,D=region
        assert p.lo>0 and R.lo>0 and L.lo>0 and D.lo>0
        h=4*z*(1-z)
        delta=-amp*h*h*h*x*(x*x-1)*D
        assert q.bounded(delta,F("-.15"),F(".15"))
        data,_=q.advance("active",amp,data,step,1,order)
        if step_start.lo<=box(F("4.77")).hi and data[1].hi>=box(F("4.75")).lo:
            assert sign==-1 and q.bounded(delta,F(".0004"),F(".0011"))
            hits.append(delta)
    stop=data[1]
    assert data[0].lo<=u<=data[0].hi
    if sign==1:
        assert stop.hi<box(F("4.75")).lo and not hits
    else:
        assert stop.lo>box(F("4.77")).hi and stop.hi<box(F("4.91")).lo and hits
    print("N",N,"order",order,"sign",sign,"exit area",stop.show())
    if hits:
        bound=q.Ball(min(x.lo for x in hits),max(x.hi for x in hits))
        print("Overlapping steps",len(hits),"early H0-H",bound.show(10))
    final,minimum=q.advance('free',amp,data,5-stop,N//6,order)
    assert minimum>0 and final[1].lo<=5*u<=final[1].hi
for n,d in [(200,10),(256,11)]:
    for s in (1,-1):sweep(s,n,d)
import sympy as sy
A,L,R,Rd,Bp,Bpp,k,H=sy.symbols('A L R Rd Bp Bpp k H',positive=True)
dP=R*Bp+A*Bpp-Rd/2
Ric_xx=Bpp+R*Bp/A
Ric_yy=Rd/(2*L**2)
assert sy.simplify(dP-A*L**2*(Ric_xx/L**2-Ric_yy/A))==0
assert sy.simplify(dP.subs(Bpp,k*H-R*Bp/A+Rd/(2*A))-k*A*H)==0
gain_min,gain_max=F(".8"),F("1.2")
eta=F("0.000075")
lo,hi=F("0.0004"),F("0.0011")
assert 2*eta<gain_min*lo-2*eta
print("Measured difference at most",float(2*eta),"for plus and above",float(gain_min*lo-2*eta),"for minus")
t=sy.symbols('t')
profile=140*t**3*(1-t)**3
assert sy.integrate(profile,(t,0,1))==1
assert all(sy.diff(profile,t,i).subs(t,s)==0 for i in range(3) for s in [0,1])
omega=3750
assert F(22,7)/3<omega*gain_min*lo<omega*gain_max*hi<5*F("3.14")/3
assert F(3,4)**65<F("8e-9")
print("Ideal phase between",float(omega*gain_min*lo),"and",float(omega*gain_max*hi),"radians for minus, zero for plus")
print("65-spin conditional upper",float(F(3,4)**65))
print("PASS")
