"""Integer Taylor columns and exact one-sided binomial tests for Horizon.md."""
from fractions import Fraction as F
from math import comb,factorial
N=176;steps=256
den=20**steps*factorial(steps)
def col(j,m):
    # t=45, -itH*20 has real symmetric-shift difference and imaginary diagonal.
    x=[0]*N;y=[0]*N;x[j]=1
    a=x.copy();b=y.copy()
    for r in range(1,steps+1):
        u=[0]*N;v=[0]*N
        for k in range(N):
            shift=45*m*(-1)**k
            u[k]=450*((x[k-1] if k else 0)-(x[k+1] if k+1<N else 0))+shift*y[k]
            v[k]=450*((y[k-1] if k else 0)-(y[k+1] if k+1<N else 0))-shift*x[k]
            a[k]=20*r*a[k]+u[k];b[k]=20*r*b[k]+v[k]
        x,y=u,v
    return list(zip(a[98:],b[98:]))
def tail(n,p,k):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
def main():
    delta=F(61**(steps+1),factorial(steps+1))
    err=2*delta+delta**2
    assert err<F(1,10**49)
    # Coherent uniform final 10 send sites, coordinates -9 to 0.
    columns=[col(j,0) for j in range(55,65)]
    success=F(sum(sum(u for u,v in row)**2+sum(v for u,v in row)**2 for row in zip(*columns)),10*den**2)
    # Uniform mixture of all 16 send sites, coordinates -15 to 0.
    random=F(sum(x*x+y*y for j in range(49,65) for x,y in col(j,7)),16*den**2)
    assert success-err>F(894,1000)
    assert random+err<F(234,100000)
    print('Taylor order 256, probability truncation < 1e-49')
    print('zero mass, uniform coherent launch %.12f'%success)
    print('mass 0.35, random localized launch %.12f'%random)
    p=F(5,8)
    false_yes=tail(64,p,51)
    false_no=1-tail(300,p/16,4)
    miss_yes=1-tail(64,F(894,1000),51)
    miss_no=tail(300,F(234,100000),4)
    for title,risk in [('false yes',false_yes),('false no',false_no),('miss yes',miss_yes),('miss no',miss_no)]:
        print(title,'%.10f'%risk)
    assert false_yes+false_no<F(5,1000)
    assert max(miss_yes+false_no,miss_no+false_yes)<F(1,100)
    print('union false-certificate bound %.10f'%(false_yes+false_no))
    print('worst model-specific chance of failing to issue the right certificate %.10f'%max(miss_yes+false_no,miss_no+false_yes))
if __name__=='__main__':main()
