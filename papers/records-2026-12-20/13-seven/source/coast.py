"""Reproduce the single-block current tests for the two sample layouts.

Run python coast.py with NumPy and assertions enabled. Output is synthetic.
The controls pass a deliberately incomplete set before the omitted point
and five independent momenta are opened. No large-momentum fit is used.
"""
import csv
import math
import numpy as np

I2 = np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
G0 = np.kron(Z,I2)
G = np.array([np.kron(X,g) for g in (X,Y,Z)])
I = np.eye(4)
E = np.eye(3)
O = np.zeros(3)
theta = 0.08
time = 0.20
cycle = [O,*E,E[0]/2,(E[0]+E[1])/2,(E[1]+E[2])/2,E[2]/2]
cube = [O,*E,E[0]+E[1],E[0]+E[2],E[1]+E[2]]
ten = [O,*E,*(-E),*cube[-3:]]
off_grid = np.array([[.23,-.47,.81],[-.42,.38,1.07],[1.4,.2,-.75],
                     [2.0,-2.3,.57],[-3.1,1.4,2.8]])

def pencil(B,A,p):
    return B + np.einsum("i,ijk->jk",p,A)

def comm(x,y):
    return x@y-y@x

def rotate(generator,M):
    assert np.linalg.norm(generator@generator-I)<1e-13
    U = math.cos(theta)*I+1j*math.sin(theta)*generator
    return U@M@U.conj().T

def cases():
    yield "ordinary",G0,G,1.0,np.zeros(4)
    # This hidden drift, offset, anisotropy and momentum shift are used
    # only for data generation and to check the fitted calibration.
    L = np.array([[1.05,.06,0],[.06,.94,.03],[0,.03,1.09]])
    a = np.array([.12,-.05,.07])
    z = np.array([.11,.09,-.04,.06])
    B = pencil(G0,G,L@a)+z[0]*I
    A = np.einsum("ji,jkl->ikl",L,G)+z[1:,None,None]*I
    k = np.linalg.norm(L-np.eye(3),2)+np.linalg.norm(L@a)+np.linalg.norm(z)
    yield "shifted",B,A,1-k,z
    # The first control moves the vertex 0 while preserving the edge 01.
    W = rotate((G0+G[0])/math.sqrt(2),G0)
    delta = W-G0
    yield "cycle_fault",W,G-delta,1-4*theta,np.zeros(4)
    # The second moves vertex 2 while preserving its sum with slope 1.
    A = G.copy()
    A[1] = rotate(G[0],G0+G[1])-G0
    yield "cube_fault",G0,A,1-2*math.sqrt(2)*theta,np.zeros(4)

def commutant_gap(B,A):
    # Matrix units form an orthonormal complex Hilbert-Schmidt basis.
    units = np.eye(16).reshape(16,4,4)
    op = np.column_stack([np.array([comm(M,T) for M in [B,*A]]).ravel()
                          for T in units])
    vals = np.linalg.svd(op,compute_uv=False)
    assert vals[-1]<1e-12 and vals[-2]>.5
    return vals[-2]

def fit_calibration(B,A,points):
    # For a local active channel project [H^2,A] onto 2[H,A].
    shifts = []
    for p in points:
        H = pencil(B,A,p)
        C = 2*comm(H,A)
        D = comm(H@H,A)
        weight = np.vdot(C,C).real
        assert weight > 1e-10
        shifts.append(np.vdot(C,D).real/weight)
    design = np.column_stack([np.ones(len(points)),np.array(points)])
    z,residual,rank,_ = np.linalg.lstsq(design,np.array(shifts),rcond=None)
    assert rank==4 and np.linalg.norm(design@z-shifts)<1e-12
    return z

def centered(B,A,z,p):
    # The physical H determines the propagation. The fitted affine shift
    # determines the corrected energy K and currents J.
    H = pencil(B,A,p)
    K = H-(z[0]+z[1:]@p)*I
    Y = A-z[1:,None,None]*I
    J = (K@Y+Y@K)/2
    return H,K,J

def fit_geometry(B,A,z):
    # Only the four vertices 0,e1,e2,e3 are used for this prediction.
    # If K^2=Q I, mean(J_i)=half the derivative of Q.
    def means(p):
        J = centered(B,A,z,p)[2]
        return np.trace(J,axis1=1,axis2=2).real/4
    K0 = centered(B,A,z,O)[1]
    c = np.trace(K0@K0).real/4
    h = means(O)
    C = np.column_stack([means(p)-h for p in E])
    assert np.linalg.norm(C-C.T)<1e-12 and np.linalg.eigvalsh(C)[0]>0
    assert c-h@np.linalg.solve(C,h)>0
    def predict(p):
        return z[0]+z[1:]@p + math.sqrt(c+2*h@p+p@C@p)*np.array([-1,-1,1,1])
    return predict

def measure(B,A,p,z,predict,rho,margin):
    H,K,J = centered(B,A,z,p)
    d,V = np.linalg.eigh(H)
    assert time*(d[-1]-d[0]) < math.pi
    assert d[1]<0<d[2]
    # The analytic relative perturbation bound is at least margin
    # times sqrt(1+|p|^2) for the physical gap at every p.
    gap = min(abs(d))/math.sqrt(1+p@p)
    assert gap>=margin-1e-12
    U = (V*np.exp(-1j*time*d))@V.conj().T
    echo = np.linalg.norm(U.conj().T@J@U-J)
    Q = K@K
    residual = np.linalg.norm(Q-np.trace(Q)*I/4)
    assert residual <= math.pi*echo*math.sqrt(1+p@p)/(rho*time)+1e-11
    err = max(abs(d-predict(p)))
    return gap,echo,residual,err

def main():
    print("theta =",theta," time =",time," held-out momenta =",len(off_grid))
    print("pencil layout fit_count gap_lower_bound commutant_gap max_fit_sqrtD",
          "omitted_sqrtD worst_off_grid_spectral_error")
    rows = []
    for case,B,A,margin,truth in cases():
        assert margin>0
        rho = commutant_gap(B,A)
        good = case in ("ordinary","shifted")
        for layout,points in (("cycle",cycle),("cube",cube),("ten",ten)):
            if not good and case!=layout+"_fault":
                continue
            train = points if good else points[:-1]
            omitted = [] if good else points[-1:]
            z = fit_calibration(B,A,train)
            assert max(abs(z-truth))<1e-12
            predict = fit_geometry(B,A,z)
            groups = {}
            for tag,ps in (("fit",train),("omitted",omitted),("off_grid",off_grid)):
                records = []
                for p in ps:
                    data = measure(B,A,p,z,predict,rho,margin)
                    records.append(data)
                    rows.append([case,layout,tag,*p,margin,rho,*z,*data])
                if records:
                    groups[tag] = np.array(records)
            fit = groups["fit"]
            off = groups["off_grid"]
            assert np.max(fit[:,1:])<1e-11
            if good:
                assert np.max(off[:,1:])<1e-11
                missing = None
            else:
                missing = groups["omitted"][0,1]
                assert missing>1e-4 and np.min(off[:,1])>1e-4 and np.min(off[:,3])>1e-4
            print(case,layout,len(train),f"{margin:.6f}",f"{rho:.6f}",
                  f"{np.max(fit[:,1]):.3g}","-" if good else f"{missing:.8f}",
                  f"{np.max(off[:,3]):.8g}")
    with open("coast.csv","w",newline="",encoding="utf-8") as out:
        w = csv.writer(out,lineterminator="\n")
        w.writerow(["pencil","layout","stage","p1","p2","p3","analytic_gap_factor",
                    "commutant_gap","fit_b","fit_u1","fit_u2","fit_u3",
                    "measured_gap_factor","sqrt_D","square_residual","max_band_error"])
        w.writerows([[x if isinstance(x,str) else f"{x:.13g}" for x in row] for row in rows])
    print("PASS",len(rows),"rows. Ordinary and shifted pencils pass all complete layouts.")
    print("Both faults pass incomplete layouts and fail the omitted and off-grid tests.")

if __name__ == "__main__":
    main()
