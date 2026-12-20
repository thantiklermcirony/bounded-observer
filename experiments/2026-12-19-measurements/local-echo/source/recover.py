"""Recover the size of a radius-two cut from local amplitudes.
Call recover with exact rationals. No topology is passed to the decoder.
"""
from fractions import Fraction as F

def integer(q):
    if q.denominator!=1:raise ValueError("Unexpected non-integer. Check the assumptions.")
    return q.numerator

def recover(d,h4lr,h5ll,h5lr,h5rr,pair5):
    """hKij is <i|U^K C|j>. L,R are the two transmitting doors of the root.
    pair5 is the signed local pair return, nonnegative for this family.
    d >= 5, the two neighbours have full degree, each distance-two site
    has three live edges (at most three if d=5). The near neighbours must
    be nonadjacent. No constraint on exterior wiring beyond the model.
    The graph is simple and static. Uses exact inputs, not measured estimates.
    """
    if d<5: raise ValueError('d below scope')
    s,t=d-1,d-3
    p=F(2,d);q=p-1
    a=integer((h4lr-q*q*p)/p**3)
    if not 0<=a<=s:raise ValueError('Incompatible overlap')
    ll,lr,rr=[integer((h-(d-2)*q*q*p*p)/p**4) for h in (h5ll,h5lr,h5rr)]
    total=ll+2*lr+rr
    Q=integer(2*(pair5-(d-2)*q*q*p**6*total)/p**8)
    deficit=integer(F(2*(ll*rr+lr*lr)-Q,4))-t*t*a
    if a<s:
        u,y=divmod(deficit,2*t)
        candidates=[z for z in range(y+1) if (d==5 or z==0) and
                    (y-z)%2==0 and 2*y<=u+z<=a+y]
        if len(candidates)!=1 or y>a:raise ValueError('Impossible shared row counts')
        z=candidates[0]
        x=u+z
        weight=total-t*(2*s+2*a)-2*x+y
    else:
        weight=ll-t*s
        x,y=2*weight,weight
        z=x-integer(F(deficit-y,2*t))
    if not (0<=weight<=3*(2*s-a)-2*s and 0<=z<=y and 2*t*(x-z)+y==deficit):
        raise ValueError('Invalid reconstructed geometry')
    return dict(overlap=a,B11=ll,B12=lr,B22=rr,Q=Q,deficit=deficit,x=x,y=y,
                z=z,shell_weight=weight,boundary=3*(2*s-a)-2*s-weight)

def inputs(w,root,pair=None):
    """Measure four single-excitation coefficients and one pair coefficient.
    Reconstruct from door launches by linearity. Use C just on the initial door.
    """
    d=w.d
    cols=[list(w.single(root,5,j)) for j in range(d)]
    def h(k,i,j):return sum(cols[l][k][i]*(F(2,d)-int(l==j)) for l in range(d))
    if pair is None:pair=list(w.pair(root,5))[-1][0]
    return h(4,0,1),h(5,0,0),h(5,0,1),h(5,1,1),pair
