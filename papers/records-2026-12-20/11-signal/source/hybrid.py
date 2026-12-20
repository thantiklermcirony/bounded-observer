"""Mixed 8-component homogeneous wave. All data are synthetic.

The three factors are Dirac, spin and flavour. Signed negative modes at
momentum -k represent holes of charge -1 at physical momentum k.
The contact calculation tests one local vertex at tree level. It does
not solve a many-body interacting theory or determine a decay rate.
"""
import csv
import math
import numpy as np

I = np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
SIG = np.array([X,Y,Z])
D = .9*I+.1*Z
M = 2*I+.5*X
def triple(a,b,c):
    return np.kron(a,np.kron(b,c))

A = np.array([triple(X,u,D) for u in SIG])
B = triple(Z,I,M)
I8 = np.eye(8)
ez = np.array([0.,0.,1.])


def gen(p):
    return B+np.einsum('i,ijk->jk',p,A)


def bands(r):
    x=r*r
    y=.09*x
    e=1/72
    L=math.sqrt(1+2*e*y+y*y)
    sign=np.array([-1.,1.])
    E=np.sqrt(4.25+.82*x+2*sign*L)
    derivative=.82+.18*sign*(y+e)/L
    v=r*derivative/E
    rest=4.25+2*sign*(1+e*y)/L
    second=sign*2*.09**2*(1-e*e)/L**3
    curvature=(derivative*rest+2*x*E**2*second)/E**3
    assert E[0]>.8*r and 0<=v[0]<.8 and curvature[0]>0
    return E,v,curvature


def subspace(p,band):
    # Sorted eigenspaces are -high, -low, low, high.
    E,U=np.linalg.eigh(gen(p))
    block={-2:0,-1:2,1:4,2:6}[band]
    return E[block],U[:,block:block+2]


def verify_bit(n,r):
    H=gen(r*n)
    spin=triple(I,np.einsum('i,ijk->jk',n,SIG),I)
    assert np.linalg.norm(H@spin-spin@H)<1.e-12
    # Encode the two eigenvalues in an ancillary degenerate bit. The
    # coupling is an algebraic control for a selected ray, not a detector.
    U=np.kron((I8+spin)/2,I)+np.kron((I8-spin)/2,X)
    assert np.linalg.norm(U@U-np.eye(16))<1.e-12
    for band in (1,2):
        _,space=subspace(r*n,band)
        labels,V=np.linalg.eigh(space.conj().T@spin@space)
        assert max(abs(labels-[-1,1]))<1.e-12
        for j in (0,1):
            psi=space@V[:,j]
            encoded=U@np.kron(psi,I[0])
            assert np.linalg.norm(encoded-np.kron(psi,I[1-j]))<1.e-12


def on_shell():
    # Upper 12 -> upper 4 and a lower particle/hole pair, each with
    # longitudinal momentum 4. Vary opposite transverse momenta.
    Ei,ui=subspace(12*ez,2)
    Ef,uf=subspace(4*ez,2)
    gain=Ei-Ef-2*bands(4)[0][0]
    assert .16786<gain<.16787
    lo,hi=0.,4.
    for _ in range(65):
        h=(lo+hi)/2
        if Ei-Ef > 2*bands(math.hypot(4,h))[0][0]:
            lo=h
        else:
            hi=h
    k=np.array([h,0.,4.])
    kbar=np.array([-h,0.,4.])
    E1,u=subspace(k,1)
    En,v=subspace(-kbar,-1)
    assert abs(Ei-Ef-E1+En)<2.e-13
    assert np.linalg.norm(12*ez-4*ez-k-kbar)<1.e-14
    # For a normal ordered local density-density interaction the
    # antisymmetrized undifferentiated spin factor is a 2x2 determinant.
    # Sum over spin basis vectors. Common coupling, volume and other
    # normalizations are omitted. Incoming negative mode is removed.
    total=0.
    for a in ui.T:
        for b in v.T:
            for c in uf.T:
                for d in u.T:
                    amp=np.vdot(c,a)*np.vdot(d,b)-np.vdot(c,b)*np.vdot(d,a)
                    total+=abs(amp)**2
    assert total>1.e-9
    print("Surplus %.12f  transverse offset %.12f  contact spin sum %.12f"%
          (gain,h,total))
    return gain,h,total


def groups():
    # Energetic thresholds at p=5 for distinguishable copies. If a
    # fixed number N of upper carriers survives and one lower pair is
    # produced, strict convexity puts each group at equal momenta.
    # If only charge survives, N+2 lower energies are cheapest.
    p=5.
    base=bands(p)[0][1]
    for n in range(1,9):
        lo,hi=0.,n*p
        for _ in range(60):
            r=(lo+hi)/2
            if bands(p-r/n)[1][1] > bands(r/2)[1][0]:
                lo=r
            else:
                hi=r
        g=n*(base-bands(p-r/n)[0][1])-2*bands(r/2)[0][0]
        rearranged=n*base-(n+2)*bands(n*p/(n+2))[0][0]
        assert (g>0)==(n>=8) and (rearranged>0)==(n>=2)
        if n in [1,2,7,8]:
            print("p=5 N=%d transfer %.12f upper retained %.12f charge only %.12f"%
                  (n,r,g,rearranged))


def run():
    maps=np.vstack([np.kron(I8,T)-np.kron(T.T,I8) for T in [*A,B]])
    singular=np.linalg.svd(maps,compute_uv=False)
    assert singular[-2]>.01 and singular[-1]<1.e-12
    gain,h,total=on_shell()
    groups()
    directions=np.array([[0,0,1],[1,2,3],[-3,1,2]],float)
    directions/=np.linalg.norm(directions,axis=1)[:,None]
    rows=[]
    for p in [0.,.1,.5,1.,2.,3.,4.,5.,6.,8.,10.,12.,16.,24.,32.,64.,128.]:
        E,v,curvature=bands(p)
        err=0.
        for n in directions:
            actual,V=np.linalg.eigh(gen(p*n))
            err=max(err,max(abs(actual-np.repeat([-E[1],-E[0],*E],2))))
            for j in range(2):
                W=V[:,4+2*j:6+2*j]
                slope=W.conj().T@(gen(n)-B)@W
                assert np.linalg.norm(slope-v[j]*I)<1.e-12
            verify_bit(n,p)
        assert err<1.e-12
        floor=math.hypot(4.5,.8*p)
        if p==5:
            assert v[1]>.90 and E[1]<floor
            print("p=5 upper speed %.12f  energy %.12f  triple floor %.12f"%
                  (v[1],E[1],floor))
        gaps=[]
        for m in [1,2,4,16,64,256,1024]:
            out=(m+2)*bands(p*m/(m+2))[0][0]
            gaps.append(out-m*E[0])
        assert min(gaps)>0
        witness=[gain,h,total] if p==12 else ['','','']
        rows.append([p,*E,*v,curvature[0],2*(E[0]-.8*p),floor,
                     min(gaps),err,*witness])
    with open('hybrid.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['p','low','high','v_low','v_high','curvature_low',
                    'pair_price_at_0.8','triple_floor','min_sampled_extra_pair_cost',
                    'spectrum_error','collinear_surplus','transverse_offset','contact_spin_sum'])
        w.writerows(rows)
    print("PASS  17 radii, 3 directions, 7 carrier counts, 1 on-shell vertex.")


if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    run()
