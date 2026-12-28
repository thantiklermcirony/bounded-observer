"""R343 companion. No external input. Run python -B pair.py."""
from fractions import Fraction as R
from math import comb
if not __debug__:raise RuntimeError("Assertions required.")

def swap(x,y):
    # Strings use the order signal, reference. Exchange only the references.
    return ((x[0],y[1]),(y[0],x[1]))

O,F,A,B=(0,0),(1,1),(1,0),(0,1)
strings=[O,F,A,B]
pairs=[(x,y) for x in strings for y in strings]
for x,y in pairs:
    w,z=swap(x,y)
    assert swap(w,z)==(x,y)
    assert tuple(a+b for a,b in zip(x,y))==tuple(a+b for a,b in zip(w,z))
assert swap(O,F)==(B,A) and swap(A,B)==(F,O)
print("All 16 extreme pairs. Involution and both bank totals preserved.")

def rates(p,e):
    r=[R(0),R(0)]
    for x,y in pairs:
        w,z=swap(x,y)
        prob=p[x]*p[y]*e[w]*e[z]
        if {x,y}=={O,F}: r[0]+=prob
        if {x,y}=={A,B}: r[1]+=prob
    assert r==[2*p[O]*p[F]*e[A]*e[B],2*p[A]*p[B]*e[O]*e[F]]
    return r

for a in range(0,9):
    for b in range(0,9-a):
        p={O:R(a,16),F:R(b,16),A:R(1,8),B:R(1,4)}
        for j in range(9):
            rates(p,{O:R(j,8),F:R(8-j,8),A:R(1,2),B:R(1,3)})
print("405 rational population and effect examples matched the two rates.")

t=R(".06541990")
b=R(".20191930")/2
low=R(".002528")
high=R(".008558")
assert 0<b/2<t<b and 2*(b-t)**2<low<high<2*t*t
print("Input PPT requires first rate above 0.008558.")
print("Yes effect PPT requires first rate below 0.002528.")

def below(n,k,p):
    a,d=p.numerator,p.denominator
    return R(sum(comb(n,i)*a**i*(d-a)**(n-i) for i in range(k)),d**n)
n,k=6000,30
bias=R(".0004")
for p,big in [(low+bias,True),(high-bias,False)]:
    err=1-below(n,k,p) if big else below(n,k,p)
    assert err<R(".005")
    print("6000 independent pairs, 30-count threshold, outward error",R(-((-err*10**8)//1),10**8))
print("No experimental data collected. The systematic rate allowance is 0.0004.")
