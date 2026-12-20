"""A 2D split-step unitary. Test a necessary inequality for the four
axis and diagonal directions. No smooth continuum Hamiltonian is used."""
import numpy as np,csv
from itertools import product
from waves import I,X,Y,Z
D=np.array([[1.,0.],[0.,1.],[1.,1.],[1.,-1.]])
D=D/np.linalg.norm(D,axis=1)[:,None]

def rot(A,z):
    return np.cos(z)*I-1j*np.sin(z)*A

def blocks(t):
    return [(np.array([i,j]),((I+i*X)/2)@((I+j*Y)/2)@rot(Z,t))
            for i,j in product([-1,1],repeat=2)]

def matrix(p,t,terms):
    U=sum(np.exp(-1j*t*(p@v))*B for v,B in terms)
    assert np.linalg.norm(U-rot(X,t*p[0])@rot(Y,t*p[1])@rot(Z,t))<2e-14
    assert np.linalg.norm(U.conj().T@U-I)<2e-14
    return U

def run():
    data=[]
    for t in [.04,.02,.01,.005,.0025]:
        terms=blocks(t)
        S0=matrix(np.zeros(2),t,terms)
        B=(S0.conj().T-S0)/(2j*t)
        M=np.linalg.norm(B,2)
        for R in [2.,4.,8.]:
            lines=[]
            for n in D:
                c=max(n@v for v,F in terms)
                W=sum((v@n)**2*np.linalg.norm(F,2) for v,F in terms)
                d=sum(-1j*t*(v@n)*F for v,F in terms)
                A=(d.conj().T-d)/(2j*t)
                assert np.linalg.norm(A,2)<=c+1.e-14
                form=np.trace(A@A).real/2
                margin=[]
                for sign in [-1,1]:
                    U=matrix(sign*R*n,t,terms)
                    vals=np.abs(np.angle(np.linalg.eigvals(U)))/t
                    assert max(vals)*t<np.pi/2
                    margin.append(min(vals)-R*c)
                    S=(U.conj().T-U)/(2j*t)
                    assert np.linalg.norm(S-B-sign*R*A,2)<=.5*t*R**2*W+1e-12
                lines.append((c,W,form,min(margin)))
            c,W,q,m=np.array(lines).T
            assert abs(q[0]+q[1]-q[2]-q[3])<1.e-12
            # If every phase price had at most the measured shortfall xi,
            # all the directional squared deficits would be within E.
            xi=max(0.,-min(m))
            remainder=t*R*R*max(W)/2+t*t*(R*max(c))**3/6
            E=(M/R)**2+2*max(c)*(xi+remainder)/R
            gap=abs(c[0]**2+c[1]**2-c[2]**2-c[3]**2)/2
            floor=max(0.,R*(gap-(M/R)**2)/(2*max(c))-remainder)
            assert max(c*c-q)<=E+1e-12 and E>=gap-1e-12
            assert xi+1.e-12>=floor
            if R==4:print("tick",t,"R",R,"predicted minimum shortfall %.8f measured %.8f"%(floor,xi))
            data.append([t,R,M,max(c),max(W),*q,*m,gap,xi,floor,E])
    with open("tick.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow(['tick','radius','rest_norm','cmax','Wmax','q_x','q_y','q_plus','q_minus',
                    'margin_x','margin_y','margin_plus','margin_minus','shape','observed','lower','E'])
        w.writerows(data)
    print('PASS  15 duration/radius combinations. Prices use the whole one-step square.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
