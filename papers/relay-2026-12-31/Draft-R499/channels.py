"""Exact posteriors, including one-way flags and impossible outcomes."""
from fractions import Fraction as Q
count=0
big=Q(0)
for j in range(11):
    for k in range(11):
        K=[(Q(j,10),Q(k,10)),(1-Q(j,10),1-Q(k,10))]
        tau=sum(((a-b)**2/(2*(a+b)) for a,b in K if a+b),Q())
        for i in range(31):
            r=Q(i-15,15)
            gain=Q()
            for a,b in K:
                p=a*(1+r)/2;q=b*(1-r)/2
                if p+q:
                    z=(p-q)/(p+q)
                    gain+=(p+q)*(z-r)**2
            assert 0<=gain<=Q(32,27)*tau
            if tau:big=max(big,gain/tau)
            count+=1
assert big>1
print(count,"binary channel and prior combinations. The factor one can fail.")
print("Largest variance ratio on this rational grid",big)
