"""R79 controlled interventions. Check the full maps against two independent contrasts."""
from itertools import product
import numpy as np
from bridge import I,X,Y,Z,keys,close,operators,dag,terminal

def propagate(K,rho,input_state):
    R=np.kron(input_state,rho)
    out=sum(L@R@dag(L) for L in K.values())
    return np.trace(out.reshape(2,2,2,2),axis1=0,axis2=2)

def measure(J,states):
    tables=[terminal(J,rho) for rho in states]
    means=[sum(np.trace(E).real/2 for (s,r),E in table.items() if s==1) for table in tables]
    F={key:(tables[0][key]+tables[1][key])/2 for key in keys}
    def response(fn,probe):
        return sum(fn(*key)*np.trace(E@probe).real/2 for key,E in F.items())
    R=np.array([[response(fn,probe) for probe in (X,Y)] for fn in (lambda s,r:r,lambda s,r:s*r)])
    return means[0]-means[1],response(lambda s,r:s,Z),R

def test():
    q=np.sqrt(3/32)
    K=operators(np.pi/6,q)
    J=operators(np.pi/4,q)
    initial=(I+X)/2
    returned=[propagate(K,initial,(I+i*Z)/2) for i in (1,-1)]
    avg=sum(returned)/2
    close(avg,I/2+np.sqrt(3)*X/4)
    print('Keep  Phase    H          a2         v2         b2')
    for keep,phase in product([1.,0.],repeat=2):
        R=[keep*rho+(1-keep)*avg for rho in returned]
        R=[(1+phase)*rho/2+(1-phase)*Z@rho@Z/2 for rho in R]
        H,a,B=measure(J,R)
        print(f'{keep:.0f}     {phase:.0f}        {H:.7f}  {a:.7f}  {abs(B[0,0]):.7f}  {abs(B[1,1]):.7f}')
        close([H,a],[keep*q/4,q])
        close(B,q*phase*I)
    count=0
    for keep,phase,theta in product(np.linspace(0,1,5),np.linspace(0,1,5),np.arange(32)*np.pi/16):
        U=np.diag([1,np.exp(-1j*theta)])
        R=[keep*rho+(1-keep)*avg for rho in returned]
        R=[(1+phase)*rho/2+(1-phase)*Z@rho@Z/2 for rho in R]
        H,a,B=measure(J,[U@rho@dag(U) for rho in R])
        c,s=np.cos(theta),np.sin(theta)
        close([H,a],[keep*q/4,q])
        close(B,q*phase*np.array([[c,-s],[s,c]]))
        count+=1
    print(count,'mixed replacement, partial dephasing and phase shift settings checked.')
    print('The replacement is freshly supplied. The memory passed to the next reader is the ladder alone.')

if __name__=='__main__':
    test()
