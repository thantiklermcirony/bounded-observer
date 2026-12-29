"""An exact alternative clock and a test on a rotating binary observable."""
from fractions import Fraction as F
from math import comb
from clocks import exp_cf, mean, power, erlang_race
assert __debug__

r=F(10)
v=exp_cf(r,F(1))
target=exp_cf(F(1),F(1))
a,b=power(v,9)
c,d=power(v,10)
e,g=power(v,50)
a-=e
b-=g
c-=e
d-=g
det=a*d-b*c
assert det
p=((F(1,2)-e)*d-(F(1,2)-g)*c)/det
q=(a*(F(1,2)-g)-b*(F(1,2)-e))/det
weights=[F(0)]*50
weights[8],weights[9],weights[49]=p,q,1-p-q
assert min(p,q,1-p-q)>0
assert sum(weights)==1
assert mean((w,power(v,k)) for k,w in enumerate(weights,1))==target
assert erlang_race(r,weights,1)==target
print('Stages 9,10,50 at rate 10')
for w in (p,q,1-p-q):
    print(str(w),format(float(w),'.10f'))
print('Both one-clock transforms:', *[str(x) for x in target])

z=erlang_race(r,weights,2)
def same(z,j):
    return (1+power(z,j)[0])/2

# Independent reference via a two-counter recursion. Each step removes
# one stage from one of the two clocks, chosen with equal probabilities.
# At either zero boundary the wait has ended.
k=exp_cf(r*2,F(1))
from clocks import mul
table={(i,0):(F(1),F(0)) for i in range(51)}
table.update({(0,i):(F(1),F(0)) for i in range(51)})
for i in range(1,51):
    for j in range(1,51):
        avg=mean([(F(1,2),table[i-1,j]),(F(1,2),table[i,j-1])])
        table[i,j]=mul(k,avg)
assert z==mean((weights[i-1]*weights[j-1],table[i,j])
               for i in [9,10,50] for j in [9,10,50])
print('The race transform matches the independent stage recursion exactly.')
u=exp_cf(F(2),F(1))
for j in [1,2,6,7,8]:
    print('rounds',j,'same sign reference / rival',
          format(float(same(u,j)),'.10f'),format(float(same(z,j)),'.10f'))
x,y=same(u,7),same(z,7)
assert x<F(28,100) and y>F(70,100)
print('reference after seven races',x)
def tail(n,l,h,bias):
    a,b=bias.numerator,bias.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(l,h+1)),b**n)
def pair(n,t,l,h):
    return tail(n,t,n,l),tail(n,0,t-1,h)
for l,h in [(F(28,100),F(70,100)),(F(31,100),F(67,100))]:
    n,t=48,24
    errors=pair(n,t,l,h)
    print('48 trials. Choose rival at >=24 matches. Conditional p <=',str(l),
          'or >=',str(h),'error bounds',*[format(float(e),'.10f') for e in errors])
    assert max(errors)<F(1,100)
for n in range(1,100):
    candidates=[t for t in range(1,n+1)
                if max(pair(n,t,F(28,100),F(70,100)))<F(1,100)]
    if candidates:
        t=candidates[0]
        print('First count at these conservative endpoints with <1% errors',
              n,'threshold',t,'bounds',
              *[format(float(e),'.10f') for e in pair(n,t,F(28,100),F(70,100))])
        break
else:
    raise AssertionError
