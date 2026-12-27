"""Source for the offline comparison. Gains in bits, visibility per reference."""
from adaptive import h, tune, center
from reader import branch, Q, SQ2, norm2, info
from math import comb


def samples():
    mass, A, B, v = branch()
    a, b = norm2(A), norm2(B)
    base = sum(info(z, Q**2) for z in (a,b,v))
    x,y = A
    u,w = B
    cross = x*u+y*w+x*w-y*u
    gains = []
    for levels in range(1,33):
        t = [min(j+1,levels-j) for j in range(levels)]
        num, den = sum(i*j for i,j in zip(t,t[1:])), sum(i*i for i in t)
        diag = (a+b+v)*(Q*den**2)
        off = cross*(SQ2*num**2)
        gain = sum(info(diag+sign*off, 2*Q**3*den**2) for sign in (-1,1))-base
        gains.append([num/den,float(gain),float(gain)/(mass/(70*Q**2))])
    assert gains[6][1]<0<gains[7][1] and abs(gains[16][1]-8.729052e-6)<1.e-12
    levels = [(.5+i/200,1-h(.5+i/200)) for i in range(101)]
    levels.extend([(tune(center(70)),center(70)),(tune(.6),.6)])
    shell = []
    for n in range(2,25):
        w = n//2
        l = max(comb(n-1,w),comb(n-1,w-1))
        shell.append([comb(n,w),l,(l-1).bit_length()])
    return dict(gains=gains, levels=levels, shell=shell)
