"""Conservative certificate for the finite quantum clock. No scientific data."""
from math import pi,cosh,exp,log,comb,sqrt,sin,tanh
h=log(2)
w,b=0.05,0.006
d=c=0.01
R=1.25
K=2**24
p=2**48
dur=2.25
F=4/(3*w)
D=2*pi/w+d
power=2*pi/b
W2=w*w*(1/3-5/(2*pi*pi))
G=2*pi*F
M=0
C=0
bad=0
print("Per-probe bounds (gain, slope and offset errors included)")
for a in (1.,2/3):
    r=exp(a*h)
    S=(r+1/r)*cosh(h)**a-2
    A=2*pi/S
    e0=exp(c+(a+d)*w+a*b)*2**(-a)*2*(cosh(d*h)-1)/S
    t=a*b+d*h
    H=exp(t)*(t*t+a*b*b)/2
    J=exp(t+(a+d)*w)*((a+d)**2+a)*W2/2
    L=(r-1/r)*cosh(h)**a*(a*tanh(h)*b+d*h)
    e1=exp(c)-1+exp(c)*(L+(S+4)*(H+J))/S
    print(f"a={a:.5f} gain coefficient {A:.9f} phase/pi errors E {e0:.9f} B {e1:.9f}")
    assert e0<.00006 and e1<.030
    bad+= (pi*e1/2)**2
    M+=cosh(R)**a*(1+2*A*exp(c+d*(h+w))*F)
    C+=(r+2+1/r)*A*cosh(R)**a*exp(c+d*(h+w))*(8/3)/2
print("Total ideal failure <=",round(bad,8))
# Uniform norm of ideal interaction and derivative budgets
M0=M/2+G
C+=2*pi*8/3
print("Ideal potential norm, integrated derivative factor",M0,C)
E=[1]
for j in range(1,5):
    E.append(power**j+sum(comb(j,k)*C*D**k*E[j-k] for k in range(1,j+1)))
tail=E[-1]/(K+1)**4
print("Tail norm / accumulated cost",tail,(2+dur*M0)*tail)
lo=p-K
hi=p+K+G
rho=M/lo*(p/lo)**(1/3)
z=(K+G)/p
dist=z/(6*(1-z)**(7/6))
err=hi*2*rho**2+M*(2+dist)*dist/2
print("Finite root",rho,dist,err,err*dur)
total=bad+(2+dur*M0)*tail+dur*err
assert M<3000 and M0<920 and C<180
assert rho<1.1e-11 and dist<1e-8 and err<4e-5 
assert tail<2e-9 and total<.005
print("Sum of upper estimates",total)
# A smaller clock, retaining the conservative norm comparison.
K,p=2**18,2**36
C1,C2,C3,C4=180*20.01,180*126**2,180*126**3,180*126**4
q=1048+C1
e4=q**4+6*q*q*C2+3*C2*C2+4*q*C3+C4
tail=e4/(K+1)**4
lo=p-K
hi=p+K+G
rho=M/lo*(p/lo)**(1/3)
z=(K+G)/p
dist=z/(6*(1-z)**(7/6))
err=2*hi*rho**2+M*(2+dist)*dist/2
loss=dur*err+(2+dur*920)*tail
print("Smaller clock",K,p,16*(2*K+1))
print(f"Tail < {tail*1.001:.6g}, root < {err*1.001:.6g}, vector loss < {loss*1.001:.6g}")
print("Smaller-clock failure bound",round((sqrt(.0046)+loss)**2,8))
assert rho<3e-8 and tail<1.85e-7 and loss<.00268
assert (sqrt(.0046)+.00268)**2<.005
print("PASS")
