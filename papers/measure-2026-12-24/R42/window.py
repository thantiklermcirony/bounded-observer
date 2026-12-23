"""Sharpness of the two-time reconstruction and the balanced clock bound."""
from control import device,channel,expected,message
from motion import np,clock,trial,exact,diagF,ev,block,width,W,x,z,y,sig,pi,combinations

def changed():
    # Replace only the simultaneous (+,+) eigenlabel of helper Z4,Z5.
    # Each column still uses a constant or a single data sign, except scalar yz.
    # The helper is treated as one four-dimensional site for this example.
    F=device(False)
    F-=np.kron(np.diag(2*x),np.diag([1,0,0,0]))
    return F

def one_stop():
    # Replace the aligned labels. The quarter-turn cross terms now
    # cancel as +1 and -1, in place of +i and -i.
    G=device(False)-np.kron(np.diag((1+x)/2),np.diag([1,0,0,0]))
    return G+np.kron(np.diag((1-x)/2),np.diag([0,0,0,1]))

def check():
    F=one_stop()
    exact(F,2.5)
    assert abs(width(F)-2.5)<1e-12
    print("Full width %.3f in the quarter-only example."%width(F))
    for t in [.25,.5,1]:
        e=np.max(abs(channel(F,t)-expected(t)))
        print("t %.3f   largest channel difference %.9f"%(t,e))
        if t==.5:assert e>.9
        else:assert e<1e-12
    G=changed()
    exact(G,3)
    assert abs(width(G)-3)<1e-12
    print("Full width %.3f in the four-level helper example."%width(G))
    for t in [.25,.5,1,.125]:
        e=np.max(abs(channel(G,t)-expected(t)))
        print("t %.3f   largest channel difference %.9f"%(t,e))
        if t==.125:assert e>.4
        else:assert e<1e-12
    # Exact integer table, compared with full Hermitian exponentiation.
    print("Marked pair   128 L   128 R     256 mean")
    hits=[]
    for i,j in combinations(range(8),2):
        signs=[-1 if l in (i,j) else 1 for l in range(8)]
        a,b,c,d,e,f,g,h=signs
        L=(3*a+3*g+c+e)**2+(-3*b-3*h+d+f)**2
        R=(3*a+3*d+c+b)**2+(-3*e-3*h+g+f)**2
        F=diagF([i,j])
        exact(F,1.5)
        assert abs(clock(F)[:,0,0]*128-np.array([L,R])).max()<1e-10
        print("   %d %d        %3d     %3d       %3d"%(i,j,L,R,L+R))
        if L+R>144:
            assert sig[i]==sig[j]
            hits.append((i,j,L,R))
    assert hits==[(1,7,128,40),(3,5,128,40),(4,7,40,128),(5,6,40,128)]
    from math import comb
    p=.05
    print("12 independent trials. Bound on six or more wrong bits %.12g"%sum(
        comb(12,k)*p**k*(1-p)**(12-k) for k in range(6,13)))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check()
