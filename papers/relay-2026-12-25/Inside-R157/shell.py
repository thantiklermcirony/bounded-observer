"""R157. Synthetic three-level tests with shared momentum, no time transfer."""
from fractions import Fraction as F
from itertools import combinations
from math import sqrt
from motion import labels, gaps, obs, eig, system

def ratio(data,p,law):
    f,a=obs(data,p,law)
    for t in labels[1:3]:
        assert abs(2*a[0][t])>.001
        assert min(abs(f[j]-f[i]-f[t]+f[0])
            for i,j in combinations(range(len(f)),2) if (i,j)!=(0,t))>.004
    return gaps([f[i] for i in labels[:3]])[2]

def metric(v):
    x,y,z=v
    return 2*x*x+3*y*y+z*z+x*y+(y-x)*z/2

def crossing(oracle,target,v):
    l,h=0.,16.
    assert oracle([l*x for x in v]) < target < oracle([h*x for x in v])
    for _ in range(70):
        mid=(l+h)/2
        if oracle([mid*x for x in v])<target:l=mid
        else:h=mid
    return 1/((l+h)/2)**2

def reconstruct(oracle,target):
    axes=[(1,0,0),(0,1,0),(0,0,1)]
    g=[[0.]*3 for _ in axes]
    for i,e in enumerate(axes):g[i][i]=crossing(oracle,target,e)
    for i,j in combinations(range(3),2):
        ray=[x+y for x,y in zip(axes[i],axes[j])]
        g[i][j]=g[j][i]=(crossing(oracle,target,ray)-g[i][i]-g[j][j])/2
    residuals=[]
    for v in [(1,-1,0),(1,0,-1),(0,1,-1),(2,-1,1),(-1,2,1)]:
        guess=sum(g[i][j]*x*y for i,x in enumerate(v) for j,y in enumerate(v))
        actual=crossing(oracle,target,v)
        residuals.append(abs(guess/actual-1))
    return g,max(residuals)

def main():
    data=eig(system())
    for law in ('root','rival'):
        a,b=[ratio(data,p,law) for p in (12,24)]
        print(law,'12 to 24, ratios %.9f and %.9f'%(a,b))
        diff=F(f'{b:.9f}')-F(f'{a:.9f}')
        assert diff>F(1,10) if law=='root' else diff<-F(1,10)
    print('Sorted intervals after +/-0.05 per rounded ratio. Rival reverses order.')
    # Synthetic reports for three tracked levels. No assertion of any
    # particular readout lines along the rays in this separate example.
    masses=[6+data[i][0] for i in labels[:3]]
    def signal(R):
        return gaps([sqrt(R+m*m) for m in masses])[2]
    for model in ('quadratic','radial','quartic'):
        def change(q):return q+q*q/360 if model=='radial' else q
        def oracle(v):
            r=change(metric(v))
            if model=='quartic':r+=(v[0]-v[1])**4/360
            return signal(r)
        for q in (9,36):
            g,r=reconstruct(oracle,signal(change(q)))
            print(model,'shell',q,'six rays scaled to g[0,0]=2')
            for row in g:
                print('  '+' '.join('% .6f'%(2*y/g[0][0]) for y in row))
            print('Max relative error on five other rays %.6f'%r)
            if model=='quartic':
                assert r>.01
            else:
                assert r<1e-11
                want=((2,.5,-.25),(.5,3,.25),(-.25,.25,1))
                assert all(abs(q*x-y)<1e-11 for row,ref in zip(g,want) for x,y in zip(row,ref))
    print('PASS. Numerical shell inversion. Exact order comparison on rounded reports.')
if __name__=='__main__':main()
