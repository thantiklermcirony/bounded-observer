"""Third-event intervention. Exact integer comparison of two conditional bounds."""
from fractions import Fraction as F
from math import comb
assert __debug__

def tails(n,t,p):
    a,b=p.numerator,p.denominator
    low=F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(t)),b**n)
    return low,1-low

plain=F(3,8)
interrupted=(1+F(1,2)**3)/2
ideal=(interrupted+1-plain)/2
assert interrupted==F(9,16) and ideal==F(19,32)
print('Third match no middle reads',plain,'both middle reads',interrupted)
print('Scored success. Noninvasive sign 1/2. Exact rotation',ideal)
for n,t,p,q in [(768,420,F(1,2),ideal),(1536,840,F(51,100),F(58,100))]:
    a=tails(n,t,p)[1]
    b=tails(n,t,q)[0]
    print('N',n,'threshold',t,'conditional endpoints',p,q,
          'error under first / second',format(float(a),'.10f'),format(float(b),'.10f'))
    assert max(a,b)<F(1,100)
# A four-state chain with a persistent direction matches the passive pairs.
# Its starting hidden phase is uniform. Each step advances zero or one slot.
# Directly propagate integer path counts for both sign values.
sign=(1,1,-1,-1)
for n in range(1,41):
    c=F(sum(comb(n,j)*sign[k]*sign[(k+j)%4] for k in range(4)
            for j in range(n+1)),4*2**n)
    if n==1: x,y=F(1,2),F(1,2)
    else: x,y=(x-y)/2,(x+y)/2
    assert c==x
print('Passive classical four-state model matched all 40 checked pair correlations.')
