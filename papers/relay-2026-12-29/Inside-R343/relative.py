"""Exact lower and upper tests with a common phase rotation unobservable.
python -B relative.py PATH_TO_R341 [WITNESS_DIRECTORY]
"""
from math import isqrt
from copies import S,R,c,data,gram,table,matrix,pd

m=2069
L=122
H=10**25

def lower(rows):
    # Orient the two arms at plus and minus half of each input.
    g=gram([[c.rotation((x-y)/4)[0] for y,_,_ in rows] for x,_,_ in rows],2*m-1)
    Z=matrix('relative-dual',L)
    v=[t for t, in table('relative-weights')]
    assert len(v)==L
    pd(Z)
    pd([[a-(v[i] if j==i else 0) for j,a in enumerate(row)] for i,row in enumerate(Z)])
    rhs=R(sum(a*b+abs(a) for r,t in zip(Z,g) for a,b in zip(r,t)),S)
    return (sum(w*y for w,(_,y,_) in zip(v,rows))-rhs)/sum(abs(w)*e for w,(_,_,e) in zip(v,rows))

def pi_box():
    # Machin identity and the alternating series remainder.
    def interval(q):
        s=sum(R((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(60))
        return s,s+R(1,121*q**121)
    a,b=interval(5)
    d,e=interval(239)
    return 16*a-4*e,16*b-4*d

def roots():
    # Approximate cos(pi*j/L) with certified absolute error <=1/H.
    lo,hi=pi_box()
    assert 0<hi-lo<R(1,10**80)
    z=[]
    for i in range(2*L):
        a,b=c.rotation(lo*i/L)[0]
        q=((a+b)*H+c.S)//(2*c.S)
        assert R(q-1,H)<=R(a,c.S)-2*(hi-lo)
        assert R(q+1,H)>=R(b,c.S)+2*(hi-lo)
        assert abs(q)<=H
        z.append(q)
    return [[[z[(i*(2*j-parity))%(2*L)] for j in range(L)] for i in range(L)] for parity in (0,1)]

def binoms(n):
    u=[1]
    for i in range(n):
        u.append(u[-1]*(n-i)//(i+1))
    assert sum(u)==2**n
    return u

def upper(rows):
    lo,hi=pi_box()
    # Each signal spin may shift in norm by at most the angular error.
    shift=max(max(abs(x-2*i*t/L) for t in (lo,hi)) for i,(x,y,e) in enumerate(rows))
    assert shift<R(1,10**12)
    C=roots()
    W=binoms(m)
    total=2**(2*m)
    results=[0]*L
    mass=0
    for parity,name in enumerate(('even','odd')):
        E=matrix(name,L)
        pd(E)
        pd([[(S if i==j else 0)-a for j,a in enumerate(r)] for i,r in enumerate(E)])
        assert max(abs(v) for r in E for v in r)<=S
        M=[[0]*L for _ in range(L)]
        # r and 2m-r have identical cosine sums by complementation.
        for r in range(m-310,m+1):
            if (r&1)!=parity:continue
            weights=[0]*L
            for h in range(r+1):
                weights[(h-r//2)%L]+=W[h]*W[r-h]
            reps=1 if r==m else 2
            mass+=reps*sum(weights)
            a=[isqrt((v*H*H)//(total*L)) for v in weights]
            assert max(a)<=H
            b=[sum(v*w for v,w in zip(a,row)) for row in C[parity]]
            for i,s in enumerate(b):
                d=reps*s
                old=M[i]
                for j,t in enumerate(b):old[j]+=d*t
        for i in range(L):
            idx=[abs(j-i) for j in range(L)]
            results[i]+=sum(a*M[h][k] for h,row in zip(idx,E) for k,a in zip(idx,row))
    # Each entry in a column differs by at most 2L/H.
    # The ideal column has norm at most one. Each effect is a contraction.
    # For L>=1 use the conservative vector bound 2 L^2 / H.
    delta=R(2*L*L,H)
    assert 0<=total-mass and (total-mass)*10**18<total
    arithmetic=(2*m+1)*delta*(2+delta)+R(total-mass,total)
    assert arithmetic<R(1,10**15)
    radius=arithmetic+2*m*shift
    assert radius<R(1,10**9)
    return max((abs(R(q,S*H**4)-y)+radius)/e for q,(_,y,e) in zip(results,rows)),radius

if __name__=='__main__':
    rows=data('Bao60')
    assert len(rows)==L
    l=lower(rows)
    print("Any split of 4137 spins, lower bars",c.show(l,False))
    u,r=upper(rows)
    print("2069 signal plus 2069 reference spins, upper bars",c.show(u,True))
    print("Numerical and printed grid allowance below 1e-9 in each probability.")
    assert l>3>u
    print("Minimum total 4138. All 122 rows. Fixed common-rotation invariant effect.")
