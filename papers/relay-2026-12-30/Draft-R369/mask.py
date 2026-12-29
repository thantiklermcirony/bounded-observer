"""R369. Cancel every positive time in a predeclared two-read menu.
The proof is exact. This finite calculation illustrates the spectral construction.
"""
import math
import itertools
r=math.sqrt(2)
words=[(i,n-i) for n in range(1,4) for i in range(n+1)]
times=[i+j*r for i,j in words]
def frequency(signs):
    return math.fsum(s*math.pi/(2*t) for t,s in zip(times,signs))
def average(t):
    # Global sign duplicates the cosine.
    vals=(math.cos(t*frequency((1,)+signs))
          for signs in itertools.product([-1,1],repeat=len(times)-1))
    return math.fsum(vals)/2**(len(times)-1)
def product(t):return math.prod(math.cos(t*math.pi/(2*u)) for u in times)
assert average(0)==1
for t in times:
    assert abs(average(t))<1e-12 and abs(product(t))<1e-12
print("Distinct positive wait-count pairs",len(times))
print("Parity pointer dimension",2**len(times))
print("Zero-delay gain 1, all scheduled positive-time gains below 1e-12 in magnitude.")
# A longer experiment need not vanish.
t=max(range(5,1000),key=lambda j:abs(product(j)))
assert abs(average(t)-product(t))<1e-12 and abs(average(t))>.05
print("Outside the menu, time %d gives gain %.7f"%(t,average(t)))
