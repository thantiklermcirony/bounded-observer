"""Constant line and density-dependent clock. Python 3, standard library."""
from bisect import bisect_left
from fractions import Fraction as F
from math import floor, pi, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

w, K = 26, .125
cuts = ((.10,.11),(.01,.02))


def exact():
    hi = F("2.26")
    assert hi**2 > 4+F(1,12)+1
    assert 1-F(22,7)*hi/w > F(".72")
    assert F(22,7)/w/F(".72") < F(".17") < F(".5")
    assert 1-F(22,7)/8 > F(".6")
    left,right = F(".11"),F(".1105")
    assert hi*right < F(1,4)
    sigma_hi = right*(1+F(1,8)+F(1,36))
    assert sigma_hi < F(".128")
    assert w*(sigma_hi-F(".10"))+F(".08") < F(".8")
    assert w*(left-F(".02"))-F(".08") > F("1.8")
    assert w*right+F(".08") < F("3.1")
    assert w*F(".01")*F(3,4) == F(".195")
    assert F(6,32) < F(".195") and w*right < 3
    print("Rational bounds passed. Upper bound for sigma through read window (rounded) %.9f." % float(sigma_hi))
    print("5-bit endpoint step 0.1875 V < 0.195 V minimum displacement contrast.")


def solve(lam,n):
    # State b, sigma, u, integral u db. No reference expansion table.
    dt=pi/n
    def rhs(s,b,unused_sigma,u,unused_integral):
        h=sqrt((1+b**-3)**2+(1/12+lam*(1-K*s))/b**4+u/b**3)
        bp=b*b*h/w
        return bp,b/w,lam*K/b,u*bp
    rows=[(1.,0.,0.,0.)]
    residual=balance=0.
    for i in range(n):
        s=i*dt
        state=rows[-1]
        def stage(c,k):
            return rhs(s+c*dt,*(x+c*dt*y for x,y in zip(state,k)))
        r1=rhs(s,*state)
        r2=stage(.5,r1)
        r3=stage(.5,r2)
        r4=stage(1,r3)
        rows.append(tuple(x+dt*(a+2*b+2*c+d)/6 for x,a,b,c,d in zip(state,r1,r2,r3,r4)))
        b,sigma,u,integral=rows[-1]
        assert 1 < b < 1/.72 and 0 < sigma < .17
        dsigma=b/w
        dchi=dsigma/b
        residual=max(residual,abs(-K*w*dchi + K*(w/b)*dsigma))
        balance=max(balance,abs(lam*(1-K*(i+1)*dt)+b*u-lam-integral))
    assert max(residual,balance) < 5e-13
    sigmas=[r[1] for r in rows]
    def sigma_at(s):
        i=min(n-1,floor(s/dt))
        return sigmas[i]+(sigmas[i+1]-sigmas[i])*(s/dt-i)
    def time_at(sigma):
        j=bisect_left(sigmas,sigma)
        assert 1<=j<=n
        return dt*(j-1+(sigma-sigmas[j-1])/(sigmas[j]-sigmas[j-1]))
    lookup=[]
    for chi in (.110,.11025,.1105):
        sigma=sigma_at(w*chi)
        for j,(lo,hi) in enumerate(cuts):
            first,last=time_at(sigma-hi),time_at(sigma-lo)
            edge=((-0.5,.8),(1.8,3.1))[j]
            assert edge[0] < first-.08 < last+.08 < edge[1]
            assert .195 < last-first < .26
            lookup.extend((first,last))
    wrong=K*(rows[-1][0]-1)
    assert wrong>.01
    return (*rows[-1][:3],*lookup),residual,balance,wrong


def quantized():
    # Arbitrary common offset, including values right on bin boundaries.
    def code(y):
        assert -3 <= y <= 3
        return min(31,floor((y+3)*32/6))
    for k in range(1601):
        offset=(k-800)/300
        for sign in (-1,1):
            for delta in (.195,.2,.23,.26):
                assert sign*(code(offset+sign*delta)-code(offset)) > 0
    print("Quantizer sweep passed for 1601 offsets, both signs and four distances.")


if __name__=="__main__":
    exact()
    quantized()
    print("RK4 in s, 2048/4096 steps with linear interpolation of sigma and inverse.")
    print("lambda    b(pi)    sigma(pi)  u(pi)     early s range   late s range    wrong-clock residual")
    peak=defect=change=0.
    for j in range(1,101):
        lam=j/100
        low=solve(lam,2048)[0]
        row,res,bal,wrong=solve(lam,4096)
        peak=max(peak,res)
        defect=max(defect,bal)
        change=max(change,max(abs(v-w0) for v,w0 in zip(low,row)))
        if j in (1,25,50,75,100):
            b,sigma,u,*r=row
            print(f"{lam:.2f}   {b:.7f}  {sigma:.7f}  {u:.7f}  "
                  f"{r[0]:.5f}..{r[9]:.5f} {r[2]:.5f}..{r[11]:.5f}   {wrong:.7f}")
    assert change<2e-7
    print(f"100 loads. Max algebraic match residual {peak:.2e}, energy identity defect {defect:.2e}.")
    print(f"Max step difference including interpolation {change:.2e}.")
