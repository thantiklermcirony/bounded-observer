"""Exact rational exponents of q. Strict gains are required except named log balances."""
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Enable assertions')
def exponents(P,alpha):
    depth=P*alpha
    action=1-P/2
    # Three simultaneous refinements. Record kappa_j / kappa, rho_j / sqrt(kappa).
    k=F(0);u=[]
    for j in range(3):
        r=F(1,2)+k-F(3,8)
        u.append(r)
        k=max(k,2*r)
    assert u==[F(1,8),F(3,8),F(7,8)]
    eps=max(u+[F(1,2)+F(3,8)])+action/2
    assert eps==F(11,8)-P/4
    near=8*eps-6-8*depth+3*P
    if P==16:
        assert eps+depth==near==0
        # B powers at equality, b^L scales as B^2, epsilon as B^(1/4)
        assert 1+F(1,4)-2<0 and 8*F(1,4)+8*2==18
    else:assert eps+depth<0 and near<0
    far=-8*depth-4*eps
    assert far<0
    D=(P-1)/2; N=(P+1)/2
    first=4+depth-N
    mixed=2-N
    second=max(3+action,4+F(1,2)-N)
    smooth=F(5,2)
    proof=[first,mixed,second]
    z=max(first,second+smooth,1-smooth,eps+F(1,2))
    u=mixed+smooth
    assert z<F(-5,4) and u<F(-15,4)
    assert max(first,second+1)<F(-3,2)
    pulse=[D+2*action,2+action,2*D+2*action-2]
    assert max(pulse)<=-1
    print("P",P,"alpha",alpha,"epsilon",eps,"far",far,"near excess",near)
    print("interpolation",*proof,"after smoothing",z,u,"pulse",*pulse,"D",D)
    if P==16:
        assert proof==[F(-15,8),F(-13,2),-4]
        assert eps==-F(21,8) and pulse==[F(-13,2),-5,-1]

for P,a in [(16,F(21,128)),(17,F(1,6)),(18,F(1,6)),(96,F(3,16))]:
    exponents(F(P),a)
print("All exponent checks passed. The endpoint includes the logarithmic shift in L.")

# Low-rank covering and averaged inverse, Scale sections 7-8.
for P,l in [(F(11),F(15,8)),(F(25,2),F(35,16))]:
    e=F(11,8)-P/4
    radius=e-F(1,2)
    near=6*(e-1)+2*radius-8*l+3*P
    assert radius+l<=0 and -8*l-4*radius<0 and near<=0
    print('Covered P',P,'epsilon',e,'radius',radius,'near',near,'averaged inverse',radius+l)
    if P!=11:
        assert near==-1 and F(15,16)-P/4+l==0
        continue
    assert radius+l==near==0
    assert F(3,2)+F(1,4)-2==-F(1,4)
    assert 6*F(1,4)+2*F(3,4)+8*2==19
    N=(P+1)/2;D=N-1; action=1-P/2
    first=4+l-N; mixed=2-N; second=max(3+action,F(9,2)-N)
    smooth=F(5,4)
    assert max(first,second+smooth,1-smooth,e+F(1,2))<-F(1,10)
    assert mixed+smooth<-F(5,2) and max(first,second+1)<-F(1,10)
    pulse=[D+2*action,2+action,2*D+2*action-2]
    assert pulse==[-4,F(-5,2),-1]
    print('Covered interpolation',first,mixed,second,'pulse',*pulse,'D',D)
print('Additional powers checked. These are implications of the bounds, not a proof of those bounds.')
