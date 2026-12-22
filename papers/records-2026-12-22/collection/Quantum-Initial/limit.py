"""Validated first variation at zero correlation in the large N test."""
from bounds import at, num, add, sub, times, inv, mul, show, bracket, F, S
def apply(state,N=31):
    # Every polynomial has degree <=2 and absolute row sum <=16.
    # Padded majorant B=5/4, step 1/100, ratio 1/5.
    assert all(bracket(x,F(-5,4),F(5,4)) for x in state[:6]+state[7:13])
    coeff=[[v] for v in state]
    coeff[6]=[num(0)]
    coeff[13]=[num(0)]
    for n in range(N):
        def term(i,j):
            v,w=coeff[i],coeff[j]
            lo=hi=0
            for k in range(n+1):
                a,b=v[k]
                c,d=w[n-k]
                r=(a*c,a*d,b*c,b*d)
                lo+=min(r)
                hi+=max(r)
            return lo//S,-((-hi)//S)
        data=[]
        for t in (0,7):
            def prod(i,j):
                if t==0:return term(i,j)
                return add(term(i+7,j),term(i,j+7))
            h,b,x,y,z,d,s=coeff[t:t+7]
            bz=prod(1,4)
            data.extend([times(add(x[n],times(y[n],3),d[n]),-3,8),
                         times(prod(0,1),-1),
                         times(sub(bz,prod(0,2)),2),
                         times(add(times(prod(0,3),3),bz),-2),
                         sub(sub(prod(1,3),prod(1,2)),times(prod(0,4),4)),
                         times(prod(0,5),-3),b[n]])
        for vec,value in zip(coeff,data,strict=True):
            vec.append(times(value,1,100*(n+1)))
    err=num(25,16*5**(N+1))[1]
    r=[add(*a,(-err,err)) for a in coeff]
    for j in (6,13):r[j]=add(r[j],state[j])
    return r
def check():
    r=at(num(0))+[num(0)]*7
    r[11]=num(1)
    for _ in range(800):
        r=apply(r)
    h,b,x,y,z,d,s,dh,db,dx,dy,dz,dd,ds=r
    a=inv(b)
    def tangent(v,w,n):
        D=sub(w,times(mul(v,mul(db,a)),n))
        for _ in range(n):D=mul(D,a)
        return D
    Q,P,C=tangent(x,dx,2),tangent(y,dy,6),tangent(z,dz,4)
    L=sub(mul(C,C),mul(Q,P))
    T=times(mul(a,ds),-1)
    def scale(v,n):
        for _ in range(n):v=mul(v,a)
        return v
    V=add(scale(x,2),times(scale(z,4),1,50),times(scale(y,6),1,10000))
    D=mul(add(Q,times(P,1,10000),times(C,1,50)),inv(V))
    assert bracket(D,F(-245,100),F(-244,100))
    print("V and relative variance slope times 10^8",show(V,8),show(D,8))
    print("Values times 10^8 at zero squeeze and proper time 8")
    for name,v in (("path",s),("Q'",Q),("P'",P),("C'",C),("-det",L),("echo tangent",T)):
        print(name,show(v,8))
    assert bracket(L,6,7) and bracket(T,F(13,10),F(14,10))
if __name__=="__main__":
    check()
