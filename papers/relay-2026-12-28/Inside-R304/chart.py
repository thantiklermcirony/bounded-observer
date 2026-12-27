"""Offline numbers for the clock and detector panels."""
from math import comb,pi,sin,cos
from pathlib import Path


def ready(n,j):
    p=sin(pi*j/160)**2
    if j in (0,160):
        return 0.
    if j==80:
        return 1.
    return min(1.,sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(51,n+1)))


def samples():
    path=Path(__file__).with_name('threshold.txt')
    bounds=[list(map(int,s.split()[-2:])) for s in path.read_text(encoding="utf8").splitlines()
            if s.startswith("Packets")]
    assert bounds==[[268781,268782],[229617,229618],[322219,322220],[265993,265994]]
    curves=[[ready(n,j) for j in range(161)] for n in (51,137,204)]
    assert abs(curves[2][40]-1)<1.e-12 and curves[0][40]<1.e-14
    flags=[(5+3*cos(i*pi/180))/8 for i in range(181)]
    return dict(bounds=bounds,curves=curves,flags=flags)
