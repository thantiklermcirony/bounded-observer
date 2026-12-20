"""Check the two-cut substitution and its failure modes.
Units make the separately specified metric diag(-1,1,1,1).
"""
import csv
import numpy as np
g=np.diag([-1.,1.,1.,1.])
cuts=[np.array([1.,0,0,0]),np.array([1.,.4,.2,-.2])]
anchors=[np.zeros(3),*np.eye(3)]
def state(p,s,model):
    mass=1.0+.25*s
    speed=.8 if (model=='two_cones' and s) or model=='narrow' else 1.
    E=np.hypot(mass,speed*np.linalg.norm(p))
    v=speed**2*p/E
    q=np.r_[E,p]
    U=np.r_[1.,v]
    k=1.+.3*(s and model=='split')
    G=k*E*np.outer(U,U)
    # Offset along the metric cancels in the contrast; vary it freely.
    G+=np.cos(E)*g
    return q,U,G,E*v-p

def projected(G,n):
    l=g@n
    return G@n-l*np.dot(l,G@n)/np.dot(l,l)

def test(p,s,model):
    q,U,G,phase=state(p,s,model)
    ref=[state(r,0,model) for r in anchors]
    coeffs=np.linalg.solve(np.stack([t[0] for t in ref],axis=1),q)
    rows=[]
    for n in cuts:
        allstates=[(1.,q,U,G)]+[(-a,t[0],t[1],t[2]) for a,t in zip(coeffs,ref)]
        left=np.zeros(4);right=np.zeros(4)
        GL=np.zeros((4,4));GR=np.zeros((4,4))
        for r,Q,V,H in allstates:
            assert n@V>0
            density=abs(r)/(n@V)
            if r>0:
                left+=density*(n@V)*Q; GL+=density*H
            else:
                right+=density*(n@V)*Q; GR+=density*H
        assert np.linalg.norm(left-right)<1e-12
        rows.append(float(np.linalg.norm(projected(GL-GR,n))))
    return rows+[float(np.linalg.norm(phase))]
def main():
    rng=np.random.default_rng(4013)
    momenta=rng.normal(size=(128,3))
    with open('cuts.csv','w',newline='') as o:
        w=csv.writer(o);w.writerow(['model','sample','x','y','z','residual_first','residual_second','phase_defect'])
        for m in ['common','split','two_cones','narrow']:
            vals=np.array([test(p,1,m) for p in momenta])
            for i,(p,y) in enumerate(zip(momenta,vals)):
                w.writerow([m,i,*p,*[format(x,'.9g') for x in y]])
            success=vals.max(axis=1)<1.e-10
            assert success.all() if m=='common' else not success.any()
            if m in ('common','narrow'): assert np.all(vals[:,:2]<1e-11)
            else: assert np.all(vals[:,:2]>1.e-5)
            if m in ('common','split'): assert np.all(vals[:,2]<1e-11)
            else: assert np.all(vals[:,2]>1.e-5)
            print(m, 'median residuals', *[round(x,7) for x in np.median(vals,axis=0)])
    print('PASS 512 paired substitutions. All total incident charges matched independently.')
if __name__=='__main__':main()
