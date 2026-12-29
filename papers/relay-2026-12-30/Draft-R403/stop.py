"""Stop.md. Finite product formula, rational bounds and adversarial stopping."""
from fractions import Fraction as Q
from math import factorial
import numpy as np

def exp_low(x):
    return sum(x**j/factorial(j) for j in range(17))

def table(L,M):
    n=np.arange(L+M-1)
    w=np.minimum(np.minimum(n+1,L),M+L-1-n)/L
    assert abs(w.sum()-M)<1e-8
    return n,w

def check():
    L=20000
    M=262144
    eta=Q(1,2**16)
    delta=Q(5,8)**48
    a=(1-eta)*(1-delta)
    assert 1-a<=(1+Q(1,50000))*eta
    # Exact bounds use a^n <= exp(-n eta), positive truncated exponential series.
    assert 1-1/exp_low(L*eta)>Q(262,1000)
    assert 1-1/exp_low(M*eta)>Q(981,1000)
    lower=eta/(2*L)*(Q(262,1000)*Q(981,1000)/(1-a)**2-4)
    assert lower>Q(421,1000)
    c=[Q(1),-Q(1,3)]
    for _ in range(15):
        c.append(-Q(2,3)*c[-1]-c[-2])
    assert (1+max(c[1:]))/2==Q(241,243)**2
    rival=2*16/(L*Q(2,243))
    assert rival==Q(1944,10000)
    assert 1/exp_low(900*(Q(3,10)-rival)**2/2)<Q(7,1000)
    z=complex(-1,8**.5)/3
    n,w=table(L,M)
    # Tick-by-tick recurrence for the two signs, including terminal failures.
    u,v=1.,-1/3
    ca=np.empty(len(n))
    for j in range(len(ca)):
        ca[j]=u
        u,v=v,-2*v/3-u
    assert abs(np.max(np.abs(ca))-1)<1e-9
    def F(t):
        return (1-t**L)*(1-t**M)/(1-t)**2
    a,eta=float(a),float(eta)
    exact=eta/(2*L)*(F(a)+F(a*z*z).real)
    direct=eta*np.sum(w*a**n*ca**2)
    assert abs(direct-exact)<5e-12 and direct>float(lower)
    enter=(1-a**len(n))/(1-a)
    assert abs(enter*eta+enter*(1-eta)*float(delta)+a**len(n)-1)<1e-10
    print(f"Quantum terminal score {direct:.9f}. Both evaluations agree.")
    print(f"Certified classical bound {float(rival):.4f}. Quantum mean above 0.421.")
    print("900 independent trials, threshold 0.30, either one-sided bound below 0.007.")
    print(f"Visit cap {len(n)}. Mean visits {enter:.5f}. Worst case {len(n)*64*4} ticks.")
    # A short window suffices for checking every coefficient in the convolution.
    rng=np.random.default_rng(40306)
    n,w=table(13,27)
    np.testing.assert_allclose(w,np.convolve(np.ones(13),np.ones(27))/13)
    for k in range(1,17):
        for _ in range(8):
            kill=rng.uniform(.01,.9,k)
            P=rng.dirichlet(np.ones(k),size=k)*(1-kill[:,None])
            b=kill*rng.uniform(-1,1,k)
            mu=rng.dirichlet(np.ones(k))
            Qz=P/z
            J=sum(np.linalg.matrix_power(Qz,int(i))@b for i in range(27))
            assert np.max(abs(J))<=1+1e-13
            V=sum(np.linalg.matrix_power(Qz,int(i))@J for i in range(13))/13
            assert np.max(abs(V-Qz@V))<=2/13+1e-12
            raw=sum(w[i]*(mu@np.linalg.matrix_power(P,int(i))@b)*(z**i).real for i in n)
            assert abs(raw-(mu@V).real)<1e-12
            # Full-length test via geometric sums. I-Qz invertible here.
            def sum_to(t,v):
                return np.linalg.solve(np.eye(k)-Qz,(np.eye(k)-np.linalg.matrix_power(Qz,t))@v)
            full=sum_to(L,sum_to(M,b))/L
            assert np.max(abs(full))<=float(rival)
    print("128 state-dependent stopping rules passed both forms and the full bound.")

if __name__=="__main__":
    check()
