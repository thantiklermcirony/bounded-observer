"""R468. Construct the hidden four-state selector and compare conditional readings."""
from tick import np,I,S,adj,g,phase
from scipy.linalg import block_diag

v=np.sqrt(np.array([2.,1,1,1])/5)
z=v-np.eye(4)[0]
W=np.kron(np.eye(4)-2*np.outer(z,z)/(z@z),I)
def herald(k):
    A=W@block_diag(-I,*(phase(t,s) for t,s in zip(k,S)))@W
    assert np.max(abs(adj(A)@A-np.eye(8)))<2.e-14
    return A[:2,:2]

if __name__=="__main__":
    grid=np.moveaxis(np.indices((8,8,8)),0,-1).reshape(-1,3)*np.pi/4
    r=[]
    for k in grid:
        C=herald(k)
        h=np.linalg.norm(C[:,0])
        assert np.max(abs(C/h-g(k)))<4.e-14
        assert np.max(abs(adj(C)@C-h*h*I))<4.e-14
        r.append(h*h)
    assert np.allclose([min(r),max(r)],[1/25,1])
    print("512 block unitaries. Conditional targets identical to 4e-14.")
    print("Success probability range %.2f to %.2f"%(min(r),max(r)))
    
    def click(k,F):return abs(F(np.array([k,np.pi,0.]))[1,0])**2
    for F in [g,herald]:
        p,q,r=(np.mean([click(x,F),click(-x,F)]) for x in [np.pi/4,3*np.pi/4,0.])
        score=(4*p+4*(1-q)+3*(1-r))/11
        print(F.__name__,"low, high, zero, pooled %.9f %.9f %.9f %.9f"%(p,q,r,score))
        if F==herald:assert abs(score-7/11)<1.e-14
        else:assert score>.6968
