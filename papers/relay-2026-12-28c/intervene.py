"""Do a source-only intervention and query the reader's age, without reading X."""
from math import pi, sqrt
import numpy as np
def tick(F,z,t):
    return (F*np.exp(-1j*t*z))@F.conj().T
def read(psi):
    return np.sum(abs(psi.reshape(2,2,3,2)[:,:,2,:])**2)
# dimension order X, preloaded Y, position J. Columns purify the classical mixture.
theta=np.array([-2*pi/3,0.,2*pi/3])
F=np.kron(np.eye(4),np.exp(1j*np.outer(np.arange(3),theta))/sqrt(3))
clean=np.tile(theta,4)
alias=clean.copy()
alias[[4,7]]+=2*pi # only central frequencies of (X,Y)=(0,1),(1,0)
v=np.eye(12,dtype=complex)[:,[0,9]]/sqrt(2)
flip=np.kron(np.array([[0.,1.],[1.,0.]]),np.eye(6))
switched=flip@v
def moments(z,state):
    w=(abs(F.conj().T@state)**2).sum(axis=1)
    return round(float(w@(z*z)-(w@z)**2),9),round(float(np.ptp(z[w>1e-12])/pi),9)
assert np.allclose(tick(F,clean,1),tick(F,alias,1),atol=1e-12)
for t in np.linspace(-2,5,701):
    C=tick(F,clean,t)
    A=tick(F,alias,t)
    assert np.linalg.norm(C@v-A@v)<1e-12
    assert np.linalg.norm(C@flip-flip@C)<1e-12
for t in range(4):
    assert np.allclose(tick(F,clean,t),tick(F,alias,t))
    assert np.isclose(read(tick(F,alias,t)@v),float(t==2))
assert np.isclose(read(tick(F,alias,.5)@switched),1.)
assert np.isclose(read(tick(F,clean,.5)@switched),1/9)
print("Full sampled unitaries agree. All 701 untreated amplitude comparisons passed.")
for name,state in [('untouched',v),('flipped',switched)]:
    for model,z in [('independent',clean),('coupled',alias)]:
        prob=read(tick(F,z,.5)@state)
        print(name,model, "variance and width/pi",moments(z,state),"on %.9f"%prob)
print("Initial deficit %.9f. R328 T=6. R329 v3=%.9f."%(np.log2(12)-1,8*pi*pi/27))

# Keep the area of occupied energies as small as possible on each launch.
# Raising the lowest of the three energies rotates the centered frequencies.
edge=clean.copy()
edge[[3,6]]+=2*pi
assert np.isclose(np.ptp(edge),2*pi)
assert np.allclose(tick(F,clean,1),tick(F,edge,1))
for s in np.linspace(-1,4,501):
    L=tick(F,edge,s)
    assert np.linalg.norm(L@v-tick(F,clean,s)@v)<1e-12
    assert np.isclose(read(L@v),read(L@switched))
ref=tick(F,clean,.5)[:3,0]
test=np.kron(np.eye(4),np.outer(ref,ref.conj()))
def yes(s):
    return np.linalg.norm(test@s)**2
mix=np.column_stack([v,switched])/sqrt(2)
assert moments(edge,v)==moments(edge,switched)==moments(clean,v)
assert np.isclose(yes(tick(F,edge,.5)@v),1)
assert np.isclose(yes(tick(F,edge,.5)@switched),1/9)
print("Lowest-node lift. 501 additional age comparisons passed.")
for name,state in [('untouched',v),('flipped',switched),('pooled',mix)]:
    print(name,"variance and width/pi",moments(edge,state),
          "phase test %.9f"%yes(tick(F,edge,.5)@state))
v3=8*pi*pi/27
b=8+4*(-2*v3+8*pi/(3*sqrt(3)))
C=2/b
assert np.isclose(moments(edge,mix)[0],v3+pi*pi/9)
print("At difference 8/9 pooled variance >= %.9f."%(v3+(8/9)**2/(4*C)))
