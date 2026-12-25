"""Two-photon energy accounting. Frequencies in kHz, energies divided by h.
Parameters from Kirchmair et al., arXiv:1211.2228, Fig 1 and supplemental Fig 2.
"""
from fractions import Fraction as F
from math import sqrt

nu=F(9274700)
p=[F(1,9),F(4,9),F(4,9)]
together=sum(t*t for t in p)
apart=sum(2*x*y for i,x in enumerate(p) for y in p[:i])
assert together==F(11,27) and apart==F(16,27)
print("Bunch",together,"separate",apart)
for K in (F(325),2*F(163)):
    ein=2*nu-K
    eout=together*ein+apart*2*nu
    need=eout-ein
    assert need==apart*K
    hide=need/eout
    assert (1-hide)*eout==ein
    print("K/2pi in kHz",K,"required kHz",need,"%.6f"%float(need),
          "vacuum admixture ppm %.6f"%float(10**6*hide))
for i in [0,1,2,3,4]:
    b=apart*i/4
    bound=(sqrt(float(together*(1-b)))+sqrt(float(apart*b)))**2
    assert 0<=bound<=1+1e-12
    print("Budget fraction",F(i,4),"squared overlap bound %.6f"%bound)
# In the 0,1,2 sector, read average number and on-site double counts
# without postselection. Check the energy balance on arbitrary mixtures.
count=0
for n0 in range(21):
    for n1 in range(21-n0):
        for n2 in range(21-n0-n1):
            p0,p1,p2,p11=(F(x,20) for x in [n0,n1,n2,20-n0-n1-n2])
            N=p1+2*(p2+p11)
            change=p1*nu+p2*(2*nu-325)+p11*2*nu-(2*nu-325)
            assert change==325*(1-p2)-nu*(2-N)
            count+=1
print(count,"exact population identities. PASS")
