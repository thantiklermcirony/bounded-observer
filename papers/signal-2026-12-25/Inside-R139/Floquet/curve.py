"""One sample per period. Reuse the original propagation code."""
from check import Shoot,evolve
s=evolve(Shoot(2,32,7,6,True),.00932,620,180,True)
assert len(s)==180
for i,val in enumerate(s,1):
    print(i,'%.6f'%val)
