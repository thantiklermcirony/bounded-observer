"""Integer scaling of the determinant identity and the coherence inequality."""
from itertools import product
count=0
for m in range(11):
    n=10-m
    for a,b,e,f in product(range(9),repeat=4):
        p=m*(a+e)+n*(b+f)
        q=n*(a+e)+m*(b+f)
        lhs=p*q-100*a*b
        assert lhs==100*(e*b+a*f+e*f)+m*n*(a+e-b-f)**2
        assert 100*(e*b+a*f)<=lhs
        count+=1
print(count,"scaled branch identities, including both energy eigenstates")
