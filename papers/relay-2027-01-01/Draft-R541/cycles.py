"""Compressed cycles verified with the Python standard library."""
from itertools import combinations
from math import comb, factorial, gcd, sin, pi, lcm
from fractions import Fraction as F

# Masks of omitted sites. Rotate the whole segment thirteen times.
SEEDS = {8: (11,
     [31, 4126, 4119, 4246, 4756, 5776, 5761, 5824, 5762, 5792, 1700, 1760, 1634, 626, 118, 598,
      214, 242, 1264, 1392, 5456, 5952, 7488, 5441, 5385, 5448, 5472, 1378, 1380, 3396, 5444,
      5412, 5396, 1301, 285, 2329, 2441, 2187, 2190, 2202, 2586, 666, 662, 2198, 2258, 6290,
      4274, 2226, 2195, 2450, 4498, 466, 406, 434, 314, 4402, 370, 310, 1330, 818, 810, 866,
      4450, 4514, 4528, 6560, 6308, 6196, 6188, 6181, 6179, 6433, 6689, 4705, 1633, 1123, 103,
      551, 295, 167, 678, 1574, 1543, 535, 789, 279, 1287, 4359, 4387, 419, 395, 4483, 4291,
      4546, 4322, 6338, 4294, 199, 4231]),
 9: (3,
     [15, 4109, 5125, 5252, 5140, 1172, 1169, 5264, 1680, 1560, 600, 2136, 6224, 6672, 7184,
      7200, 6432, 2352, 2328, 6168, 4632, 4376, 4496, 4880, 6416, 6401, 6153, 4233, 4121, 4617,
      523, 4107, 6154, 6402, 7424, 7232, 3392, 6464, 2384, 338, 83, 337, 1297, 5137, 5185, 4177,
      4417, 4928, 4420, 4432, 5200, 1360, 1112, 1106, 1136])}

def rotate(b,r):
    r %= 13
    return ((b<<r)|(b>>(13-r))) & 8191

def lists(k):
    step, seeds = SEEDS[k]
    return [rotate(b,i*step) for i in range(13) for b in seeds]

def partitions(n,lo=1):
    if not n: yield ()
    for i in range(lo,n+1):
        for tail in partitions(n-i,i):
            yield (i,)+tail

def check(k):
    r=13-k
    m=comb(13,k)
    step,segment=SEEDS[k]
    a=lists(k)
    allm={sum(1<<i for i in c) for c in combinations(range(13),r)}
    assert len(a)==m==len(allm) and set(a)==allm
    assert all((x^y).bit_count()==2 for x,y in zip(a,a[1:]+a[:1]))
    assert all(rotate(x,step)==a[(i+len(segment))%m] for i,x in enumerate(a))
    assert gcd(step,13)==1 and m%2==1
    orders={lcm(*c) for c in partitions(13)}
    candidates=[]
    for d in range(1,m+1):
        if m%d: continue
        primes=[p for p in [3,5,11,13] if d%p==0]
        assert all(p*q not in orders for p,q in combinations(primes,2))
        if len(primes)<=1: candidates.append(d)
    assert max(candidates)==13
    # Equal sines at distinct indices require 2*(i+j) = m mod 2m.
    assert not any((2*h-m)%(2*m)==0 for h in range(m))
    loss={8:F(90353,189197868),9:F(3,3094)}[k]
    margin={8:F(405150752523307,1013309916158361600),
            9:F(1374609749012517663,599519182395560427520)}[k]
    assert (loss*F(19,20)>margin)==(k==8)
    gap=4*sin(pi/m)*sin(pi/(2*m))
    print(f'k={k}, lists={m}, seed length={len(segment)}, shift={step}')
    print('  one replacement per edge, cyclic shift and coverage passed')
    print('  stabilizer candidates by divisibility and orders:',candidates)
    print('  minimum orbit of classical frames',factorial(13)//max(candidates))
    print('  minimum gap at unit coupling, optimum phase',f'{gap:.10f}')
    print('  minimum time span from one gap alone',f'{pi/gap:.4f}')
    print('  first omission penalty after empty-row correction',f'{float(loss*F(19,20)):.12f}')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions.')
    for k in [8,9]:check(k)
