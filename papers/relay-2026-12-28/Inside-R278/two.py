"""Unannounced choice of two Bell bases. The standard table is at least one quarter."""
from bell import *
def choice(p):
    assert .25<=p<=1
    if p<=5/8:return 1/sqrt(6),1/sqrt(6)
    y=2*sqrt(1-p)/3
    return min(4*sqrt(p*(1-p))/3,(sqrt(3-9*y*y)-y)/2),y
def scores(p):
    x,y=choice(p)
    return 1-(3*x*x+6*y*y)/4,(1+(x+2*y)**2)/4
def value(p):return min(scores(p))
def prog(p):
    x,y=choice(p)
    g=4*sqrt(p*(1-p))/3;Y=2*sqrt(1-p)/3
    z=np.r_[sqrt(p),np.repeat(sqrt((1-p)/3),3)]
    v=np.r_[sqrt(1-p),np.repeat(-sqrt(p/3),3)]
    M=[np.eye(4,dtype=complex)]+[np.zeros((4,4),complex) for _ in range(3)]
    if p==1:return M
    # a=1,2,3 maps to b=2,3,1. Guess c=a xor b from s_b.
    for a,b in [(1,2),(2,3),(3,1)]:
        c=a^b
        sb=z.copy()
        for k in range(1,4):
            if k!=b:sb[k]*=-1
        w=(sb-z*(z@sb)-g*v)/(sqrt(2)*Y)
        close(norm(w),1.)
        m=v*x/(sqrt(3)*g)+w*sqrt(2/3)*y/Y
        M[c]=outer(m)
        M[0]-=M[c]
    assert np.linalg.eigvalsh(M[0])[0]>-1e-10
    close(M[0]@z,z)
    return M
def test(p):
    M=prog(p)
    G=sum(np.kron(np.kron(I,s[i]),outer(ket(4,i))) for i in range(4))
    Q=dag(G)@sum(np.kron(outer(phi(s[i])),M[i]) for i in range(4))@G
    expand_effect(Q)
    z=source(p)
    close(score(Q,z),1)
    r=[sum(score(Q,np.kron(A,np.eye(4))@z) for A in actions(U))/4 for U in (I,C)]
    close(r,scores(p))
    assert value(p)<=.625000001
if __name__=='__main__':
    for p in np.linspace(.25,1,151):test(p)
    print('151 implemented decoders and both dephasings matched.')
    for p in [.25,.625,.7,.75,.769926592738,.8,.95,1.]:
        a,b=scores(p)
        print(f'{p:.6f}   first {a:.8f}   second {b:.8f}   worst {min(a,b):.8f}')
