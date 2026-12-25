"""Widths. Identities, conditioning, and one family of exact hiding filters."""
from fractions import Fraction as F
from math import pi,cos,cosh,log,prod,fsum

def weights(x):
    return [prod(y/(y-z) for j,y in enumerate(x) if i!=j) for i,z in enumerate(x)]

def cosine(x,n):
    a,b=1,x
    for _ in range(n):a,b=b,2*x*b-a
    return a

def multiply(f,g):
    h={}
    for i,x in f.items():
        for j,y in g.items():h[i+j]=h.get(i+j,0)+x*y
    return h

def main():
    assert weights([F(1),F(9)])==[F(9,8),-F(1,8)]
    for m in range(1,31):
        x=[F(j*j) for j in range(1,m+1)]
        w=weights(x)
        for i in range(m):
            assert sum(a*z**i for a,z in zip(w,x))==int(i==0)
    print("465 exact squared-variable identities. Two radii 1,3 cost 1.25.")
    print("Chebyshev extrema on [1,m^2].")
    for m in [2,3,5,10,30,100,300]:
        x=[1+(m*m-1)*(1-cos(pi*j/(m-1)))/2 for j in range(m)]
        w=weights(x)
        total=fsum(map(abs,w))
        actual=cosh((m-1)*log((m+1)/(m-1)))
        assert abs(total-actual)<1e-9 and total<3.77
        print("%4d nodes   absolute sum %.8f"%(m,total))
    print("Exact hiding filters. Scaled transport cost of scalar polynomial.")
    # a=u^(-2m), ar=arccos(1-u^-2), t_j=j. Same boundary order as in paper.
    for m in [1,2,3,4,5]:
        costs=[]
        for u in [10,100,1000]:
            x=1-F(1,u*u)
            a=F(1,u**(2*m))
            f={0:F(1)}
            for j in range(1,m+1):
                d=1-cosine(x,j)
                f=multiply(f,{0:1-1/d,1:1/(2*d),-1:1/(2*d)})
            assert sum(f.values())==1 and max(map(abs,f))==m
            for j in range(1,m+1):
                assert sum(y*cosine(x,j*abs(k)) for k,y in f.items())==0
            costs.append(a*sum(abs(k*y) for k,y in f.items()))
            assert costs[-1]<3
        print(m,"radii   "," ".join("%.8f"%float(q) for q in costs))
    print("PASS. No empirical data.")
if __name__=="__main__":main()
