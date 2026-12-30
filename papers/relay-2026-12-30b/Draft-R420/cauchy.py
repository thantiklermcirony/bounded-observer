"""Exact stopping using the three-outcome cycle and independent exponential waits."""
from fractions import Fraction as F
from triangle import raw, differences, inverse


class Z:
    """Complex rational arithmetic."""
    def __init__(self,a=0,b=0):
        if isinstance(a,Z):
            self.x,self.y = a.x,a.y
        else:
            self.x,self.y=F(a),F(b)
    def bar(self):
        return Z(self.x,-self.y)
    def __bool__(self):
        return bool(self.x or self.y)
    def __add__(self,u):
        u=Z(u)
        return Z(self.x+u.x,self.y+u.y)
    __radd__=__add__
    def __neg__(self):
        return Z(-self.x,-self.y)
    def __sub__(self,u):
        return self+(-Z(u))
    def __mul__(self,u):
        u=Z(u)
        return Z(self.x*u.x-self.y*u.y,self.x*u.y+self.y*u.x)
    __rmul__=__mul__
    def __truediv__(self,u):
        u=Z(u)
        num=self*u.bar()
        v=u.x**2+u.y**2
        return Z(num.x/v,num.y/v)


def dependency(rates,f):
    rows=[[Z(1)]+f]
    for i,x in enumerate(rates):
        rows.append([f[i].bar()]+[(f[i].bar()+v)/(x+y) for y,v in zip(rates,f)])
    k=len(rates)
    for i in range(k+1):
        if not rows[i][i]:
            assert i==k and not any(rows[i])
            return [-rows[j][k] for j in range(k)]+[Z(1)]
        assert rows[i][i].x>0 and not rows[i][i].y
        rows[i]=[v/rows[i][i] for v in rows[i]]
        for j in range(k+1):
            if j!=i:
                v=rows[j][i]
                rows[j]=[x-v*y for x,y in zip(rows[j],rows[i])]
    return None


def stop(oracle):
    rates=[]
    f=[]
    while True:
        r=1+len(rates)
        rates.append(r)
        f.append(oracle(r)/r)
        c=dependency(rates,f)
        if c:
            assert c[0]
            return rates,f,c


def moments(rates,f,c,n):
    # Multiply the pointwise null relation by successive powers of iD.
    # E[(iD)^r/(lambda+iD)]=E[(iD)^(r-1)]-lambda*E[(iD)^(r-1)/(lambda+iD)].
    v=f
    result=[]
    phase=Z(1)
    for k in range(n+1):
        m=-sum(x*y for x,y in zip(c[1:],v))/c[0]
        d=m/phase
        assert not d.y
        result.append(d.x)
        v=[m-t*z for t,z in zip(rates,v)]
        phase*=Z(0,1)
    return result


if __name__=='__main__':
    for h in [{2:F(1)},{-2:F(1,3),4:F(2,3)},
              {0:F(1,4),1:F(1,2),2:F(1,4)},
              {0:F(1,6),1:F(1,3),4:F(1,2)},
              {-7:F(1,2),-3:F(1,8),1:F(1,4),5:F(1,8)}]:
        for a,b in [(1,1),(2,1)]:
            q=differences(a,b,h)
            def oracle(rate):
                return sum(Z(p*rate)/Z(rate,t) for t,p in q.items())
            rates,f,c=stop(oracle)
            assert len(rates)==len(q)
            assert all(not (c[0]+sum(x/Z(r,t) for x,r in zip(c[1:],rates))) for t in q)
            ds=moments(rates,f,c,2*len(h)+2)
            assert ds==[raw(q,k) for k in range(len(ds))]
            res=inverse(a,b,ds)
            assert res==[sum(p*(t-raw(h,1))**k for t,p in h.items()) for k in range(len(ds))]
            print(len(h),'energies | separations',a,b,'| rates to stop',len(rates))
    print('All support certificates and moment checks passed in rational arithmetic.')
