"""A three-setting check. python -B three.py PATH_TO_R341"""
from copies import c,R,data,power
from math import factorial

rows=data('Bao60')[56:59]
d=R("0.051501518911306832")
shift=max(abs(x-rows[1][0]-j*d) for j,(x,y,e) in zip([-1,0,1],rows))
assert shift<R(1,10**13)

def score(q):
    u=[-q,1,-q]
    return sum(w*y for w,(_,y,e) in zip(u,rows)),sum(abs(w)*e for w,(_,y,e) in zip(u,rows))

def upper(n,div,q):
    # v0=(left+right)/sqrt(2), with norm^2=1+b and centre overlap sqrt(2)*a.
    # Positive root of t^2 + (q*(1+b)-1)t - q*(1+b-2*a^2)=0.
    a,b=(power(c.rotation(h*d/(2*div))[0],n) for h in [1,2])
    A=R(a[0],c.S)
    B=R(b[1],c.S)
    assert 0<A<1 and 0<B<1 and 1+B>2*A*A
    def poly(t):
        return t*t+(q*(1+B)-1)*t-q*(1+B-2*A*A)
    # Root increases with b and decreases with positive a.
    lo,hi=R(0),R(1)
    for _ in range(60):
        t=(lo+hi)/2
        if poly(t)>0:hi=t
        else:lo=t
    assert poly(hi)>=0
    # At most 2*n*shift probability change per noncentral setting.
    return hi+4*q*n*shift

for q in [R(1),R(3,2)]:
    value,err=score(q)
    floor=value-3*err
    print("q",q,"score",c.show(value,False),"allowance floor",c.show(floor,False))
    for div,nums in [(1,[60,600,734,771]),(2,[2400,2938,3086])]:
        for n in nums:
            limit=upper(n,div,q)
            print(f"  divisor {div}  n={n:4}   <= {c.show(limit,True)}  excluded {limit<floor}")
            if q==1 and n in (600,2400):
                assert limit<R(".173") and floor>R(".2405")
            if q==R(3,2) and n in (771,3086):
                assert limit<floor

# Fixed design: 12,000 fresh independent Bernoulli trials per setting.
# One-sided Hoeffding bound under either separated composite hypothesis.
cut=R(".2065")
margin=min(cut-R(".173"),R(".2405")-cut)-3*R(".002")
exponent=2*12000*margin**2/3
assert sum(exponent**j/factorial(j) for j in range(24))>400
print("Planned threshold 0.2065. If assumptions hold, either directional error below 1/400.")
print("No new trials. Systematic allowance 0.002 per setting. Independent outcomes required.")
