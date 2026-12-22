"""Count the remaining states directly. Tests of broken assumptions use no experimental inputs."""
from itertools import product
from fractions import Fraction as Q
from collections import Counter
def states(m):
    for s in product(range(2),repeat=len(m)-1):
        if m[sum(s)]: yield s,m[sum(s)]
def unmatched(m,r):
    count=Counter()
    for s,n in states(m):
        w=s[:-r]
        if min(w)!=max(w):count[w]+=n
    words=set(count)|{tuple(1-v for v in w) for w in count}
    return sum(count[w]!=count[tuple(1-v for v in w)] for w in words)
def cubic(m):
    return Q(sum(n*(s[0]+s[1]-2*s[2])**3 for s,n in states(m)),-6)
def cost(m):
    return Q(sum(n*(s[0]-s[1])**2 for s,n in states(m)),2)
def main():
    print('L states index_twice cubic_chiral unmatched')
    for L in range(5,14,2):
        m=[int(i>0 and i%2==0) for i in range(L+1)]
        assert unmatched(m,1)==0 and cubic(m)==0 and cost(m)==2**(L-3)
        print(L,sum(n for s,n in states(m)),cost(m),cubic(m),unmatched(m,1))
    print('color_count weak_count 6Y weight_count')
    m=[0,0,1,0,1,0]
    weights=Counter()
    charges=Counter()
    for w,mult in states(m):
        a,b=sum(w[:3]),sum(w[3:])
        weights[a,b,-2*a+3*b]+=mult
        charges[Q(-a,3)+w[3]]+=mult
    for key,value in sorted(weights.items()):print(*key,value)
    print('electric charge and multiplicity after fixing the last weak axis')
    for q,n in sorted(charges.items()):
        assert charges[-q]==n
        print(q,n)
    print('linear cubic square fifth',*[sum(q**p*v for (_,_,q),v in weights.items()) for p in (1,3,2,5)])
    assert sum(weights.values())==15 and charges[0]==1
    # SU(6) antisymmetric + 2 antifundamentals, tested after fixing two directions.
    two=[0,0,1,0,0,2,0]
    assert cubic(two)==0 and unmatched(two,1) and not unmatched(two,2)
    print('two-axis control: cubic, unmatched after 1 and 2',cubic(two),unmatched(two,1),unmatched(two,2))
    large=[0,0,1,0,0,0,3,0]
    assert cubic(large)==0 and unmatched(large,1)
    print('seven-axis control: cubic, unmatched after one',cubic(large),unmatched(large,1))
    print('allowed complete conjugate pairs under the binary calibration extension')
    for g in range(3,6):
        allowed=[]
        for p,q in product(range(7),repeat=2):
            m=[0,p,g+q,q,g+p,0]
            assert not unmatched(m,1) and cubic(m)==0
            assert cost(m)==4*g+2*p+6*q
            if Q(1,2)+cost(m)<22:allowed.append((p,q))
        print(g,allowed)
if __name__=='__main__':main()
