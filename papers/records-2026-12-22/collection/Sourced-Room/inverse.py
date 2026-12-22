"""Recover two input coefficients from local clock histories and the initial geodesic area relation."""
import numpy as np
import evolve, target

def curvature(A,B,n):
    # Integrate proper distance to the three chosen small spheres from the metric only.
    # Composite Boole quadrature avoids the leading fourth-order quadrature error.
    lengths=[]
    estimates=[]
    for j in (n//32,n//16,n//8):
        part=np.exp(A[:j+1])
        ell=np.sum(7*part[:-1:4]+32*part[1::4]+12*part[2::4]+32*part[3::4]+7*part[4::4])*2/(45*n)
        r=(j/n)*np.exp(B[j])
        estimates.append(6*(ell-r)/ell**3)
        lengths.append(ell)
    # Extrapolate the even series to zero in ell^2.
    return np.linalg.solve(np.vander(np.array(lengths)**2,3,increasing=True),estimates)[0]

def infer(D,k):
    src=9*(3-D-6*k)
    return src,k+5*src/27

def run(b,s,n):
    A,B,*_=target.initial(n,b,s,1)
    model=b if b else "minimum"
    slope,d2,_,_,ham,mom,_,_=evolve.compare(n,s,model)
    assert max(ham,mom)<1e-6
    k=curvature(A,B,n)
    q,c=infer(-d2,k)
    assert abs(k-(-b*b-5*s*s/27))<5e-6
    assert abs(slope**2-(6-9*k))<5e-5
    assert abs(q-s*s)<3e-4 and abs(c+b*b)<1e-4
    return np.array([-d2,k,q,c])

if __name__=='__main__':
    outputs=[]
    for b,s in ((0.,np.sqrt(7)),(1.,1.),(0.25,1.),(0.5,0.5)):
        y=np.array([run(b,s,n) for n in (128,256,512)])
        assert np.max(np.ptp(y,axis=0))<2e-4
        outputs.append(y[-1])
        print("Input b=%g s^2=%g. Fit D=%.5f k=%.6f Q=%.5f C=%.5f"%(b,s*s,*y[-1]))
    assert abs(outputs[0][0]-outputs[1][0])<1e-5
    assert abs(outputs[0][1]-outputs[1][1])>0.1
    print("Matched clock curvatures, distinct spatial curvatures. Both recovered on all three meshes.")
