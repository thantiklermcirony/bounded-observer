"""Finite hopping bound and SU(2) all-link rotor. Python, NumPy and SciPy."""
from math import sqrt, pi, cos, factorial
from fractions import Fraction as F
import numpy as np
from scipy.sparse import csr_matrix, block_diag, eye, kron, diags, bmat
from scipy.sparse.linalg import expm_multiply


def limits(n,L,alpha,gamma,q,energy,J,slip=0):
    f=alpha*(n*n-1)/(2*n)+gamma*q*q
    gap=alpha*n*L
    xi=8*energy/(n*n*gap)
    r=1/(n*n)
    # Cancellation-free lower root for 1-m.
    d=2*(1-r)**2/(2*(1-r)+xi+sqrt(xi*xi+4*xi*r*(1-r)))
    assert abs((1-d-r)**2-xi*(1-d)*d)<1.e-12
    margin=d*d/(n-1)
    K=4*L*f
    scale=K+2*sqrt(K*energy)
    T=(pi/2+slip)/J
    p=cos(slip)**(2*(2*L+2))
    required=12*scale*(pi/2+slip)/(p*margin)
    controlled=p*margin-12*T*scale
    return d,margin,scale,required,controlled


def certify():
    # Four-link example. e<=6, alpha=1, gamma=1/12.
    # Conservative exact arithmetic inequalities using pi < 22/7.
    slip=F(1,10)
    p=(1-slip**2/2)**20
    print('L4, alpha 1, gamma 1/12, |Jt-pi/2| <= 0.1')
    print('n e J lower_1_minus_r margin commutator J_threshold signed_bound')
    for n in [2,3]:
        for e in [1,6,50]:
            J={1:5000,6:20000,50:1000000}[e]
            vals=limits(n,4,1,1/12,n-1,e,J,.1)
            print(n,e,J,' '.join('%.7g'%x for x in vals))
            assert vals[-1]>0
        # Prove d > d0 and R < R0 without evaluating any square root.
        d0={2:F(1,5),3:F(2,5)}[n]
        R0={2:F(32),3:F(53)}[n]
        f=F(n*n-1,2*n)+F((n-1)**2,12)
        assert d0<1-F(1,n*n)
        assert (1-d0-F(1,n*n))**2>F(8*6,n**3*4)*(1-d0)*d0
        K=16*f
        assert R0>K and (R0-K)**2 > 4*K*6
        lower=p*d0**2/(n-1)-12*(F(11,7)+slip)*R0/20000
        assert lower>F(4 if n==2 else 19,1000)
        print('rational lower bound at e<=6, J=20000: %.8f'%float(lower))


def verify_group():
    rng=np.random.default_rng(624)
    for n in [2,3]:
        z=np.exp(1j*rng.uniform(-pi,pi,(n,512)))
        a=np.mean(z,axis=0)
        b=np.mean(z*z,axis=0)
        r,s,f=abs(a)**2,abs(b)**2,abs(b-a*a)**2
        score=1+4*r-8*r*r+3*s-5*f
        if n==3:
            disc=abs((z[0]-z[1])*(z[1]-z[2])*(z[2]-z[0]))**2
            np.testing.assert_allclose(score,(1-r)**2/2+disc/54,rtol=0,atol=2.e-14)
        else:
            np.testing.assert_allclose(score,-(1-r)**2,rtol=0,atol=2.e-14)
    print('PASS phase identities for 1024 spectra')


def electric(n,J,t,gamma=F(1,12)):
    # Two radial modes u, v at every port, times a first-outcome bit.
    # The final indicator can be pulled off the last port exactly.
    # Polynomial arithmetic in rescaled coordinates, exact rational comparison.
    from math import lcm
    L,N=4,10
    x=F(1,n*n)
    charge=gamma*(n-1)**2
    f=F(n*n-1,2*n)+charge
    b=F(n*n-2,n)+4*charge
    J,t=F(J),F(t)
    norm=t*(N*J+L*max(f,n,b+1))
    m=4*int(norm+1)+50
    tail=norm**(m+1)/factorial(m+1)
    assert tail< F(1,10**18)
    result=[]
    for flag in (0,1):
        matrix=[]
        for j in range(N+1):
            if j<=L:
                a=(L-j)*n
                first=(j*f,-a*x)
                second=(0,j*f+a)
            else:
                k=min(L,j-L-1)
                c=(L-k)*f+k*b
                first=(c,F(k,n))
                second=(k*n,c)
            for bit in (0,1):
                for slot,row in enumerate([first,second]):
                    start=4*j+2*bit
                    line={start:row[0],start+1:row[1]}
                    for h,r in ((j-1,j),(j+1,N-j)):
                        if r==0:
                            continue
                        d=4*h+2*bit
                        val=-J*r
                        if flag and min(j,h)==L and slot==1:
                            # Gate (I-P) on the same bit and P from the other bit.
                            line[d]=-val
                            opposite=4*h+2*(1-bit)
                            line[opposite]=line[opposite+1]=val
                        else:
                            line[d+slot]=val
                    matrix.append([(i,t*z) for i,z in line.items() if z])
        den=lcm(*(z.denominator for row in matrix for i,z in row))
        A=[[(i,int(den*z)) for i,z in row] for row in matrix]
        # Horner evaluation of exp(-itH)e_0 through order m.
        init=[1]+[0]*(len(A)-1)
        re,im=init,[0]*len(A)
        scale=1
        def apply(vec):
            return [sum(z*vec[i] for i,z in row) for row in A]
        for k in range(m,0,-1):
            scale*=k*den
            re,im=apply(im),[-z for z in apply(re)]
            re[0]+=scale
        def dot(i,j):
            return F(re[i]*re[j]+im[i]*im[j],scale**2)
        weight=[]
        ok=[]
        for i in (-4,-2):
            uu,uv,vv=dot(i,i),dot(i,i+1),dot(i+1,i+1)
            weight.append(uu+x*(2*uv+vv))
            ok.append(2*x*(uu+x*vv))
        if flag:
            result.append(weight[0]-5*ok[0]+5*weight[1]-8*ok[1])
        else:
            assert weight[1]==ok[1]==0
            result.extend([weight[0]-3*ok[0],3*ok[0]])
    D,T=result[0],sum(result[1:])
    return T,D,8*tail*(2+tail)


def sharper():
    print('Full group L4, alpha=1, gamma=1/12, constant field launch')
    print('n J t eta T_electric D_electric signed_T_bound signed_D_bound')
    for n,J,t,eta in ((2,10,F(4,25),1),(3,10,F(4,25),1),(2,F(3,4),F(16,3),F(3,100))):
        T,D,err=electric(n,J,t)
        signed=2*n-5
        Tbound=signed*T-err-12*(t*eta)**2
        Dbound=signed*D-err-3*(t*eta)**2
        if J==10:
            assert Tbound>F(334 if n==2 else 308,1000)
            assert Dbound>F(418 if n==2 else 224,1000)
        else:
            assert T-err-12*(t*eta)**2>F(168,1000)
            assert Dbound>F(65,100)
        print(n,J,t,eta,' '.join('%.8f'%float(v) for v in [T,D,Tbound,Dbound]))
    print('PASS rational Taylor and magnetic bounds, including wrong sign for T on late readout')


def basis(K):
    # l=0..K plus one extra shell for G^* C G.
    ell=np.r_[np.arange(K+2),np.arange(1,K+2)]
    M=2*K+16
    theta=pi*np.arange(1,M+1)/(M+1)
    x=np.cos(theta)
    t=np.sin(theta)
    w=2*t*t/(M+1)
    S=np.sin((1+np.arange(K+2)[:,None])*theta)/t
    # Triplet function t U'_ell / sqrt(ell(ell+2)).
    b=np.arange(1,K+2)[:,None]
    V=(x*S[1:]-(b+1)*np.cos((b+1)*theta))/(t*np.sqrt(b*(b+2)))
    np.testing.assert_allclose((S*w)@S.T,np.eye(len(S)),atol=3.e-12,rtol=0)
    np.testing.assert_allclose((V*w)@V.T,np.eye(len(V)),atol=3.e-12,rtol=0)
    Y=(V*(t*w))@S.T
    G=np.block([[(S*(x*w))@S.T,-Y.T],[Y,(V*(x*w))@V.T]])
    idx=ell<=K
    B=G[:,idx]
    dim=np.count_nonzero(idx)
    np.testing.assert_allclose(B.T@B,np.eye(dim),atol=3.e-12,rtol=0)
    C=ell*(ell+2)/4
    D=B.T@(C[:,None]*B)
    layers=ell[idx]
    d=abs(layers[:,None]-layers)
    assert np.max(abs(D[d!=0]))<5.e-9
    assert np.max(abs(G[idx,:][:,idx][d!=1]))<3.e-12
    D[d!=0]=0
    G=G[idx,:][:,idx]; G[d!=1]=0
    assert abs(D[0,0]-.75)<1.e-12
    C=diags(C[idx],format='csr')
    D=csr_matrix((D+D.T)/2)
    G=csr_matrix(G)
    P=diags(np.r_[np.ones(K+1),np.zeros(K)],format='csr')
    return C,D,G,P


def chain(K,L,eta,J,t=None):
    C,D,G,P=basis(K)
    d=C.shape[0]
    N=2*L+2
    I=eye(d,format='csr')
    pairI=eye(4,format='csr')
    gate=np.array([[0.,1.],[1.,0.]])
    even=[[1.,0.],[0.,1.]]
    h=eye(4*d,format='csr')
    read1=kron(np.kron(gate,even),P)+kron(pairI,I-P)
    read2=kron(np.kron(even,gate),P)+kron(pairI,I-P)
    rootcross=kron(pairI,G)
    A=(G+G.T)/2
    blocks=[]
    for j in range(N+1):
        k=(j%(L+1))%L
        E=(L-k)*C+k*D
        blocks.append(kron(pairI,E-eta*A))
    H0=block_diag(blocks,format='csr')
    # The common scalar eta I has been removed.
    hop=[[None]*(N+1) for _ in range(N+1)]
    ans=[]
    for flag in [False,True]:
        edges=([h]*(L-1)+[rootcross,read1 if flag else h]
               +[h]*(L-1)+[rootcross,read2])
        for k,e in enumerate(edges):
            hop[k+1][k]=-sqrt((k+1)*(N-k))*e
            hop[k][k+1]=hop[k+1][k].T
        Hhop=bmat(hop,format='csr')
        H=H0+J*Hhop
        init=np.zeros(H.shape[0]); init[0]=1
        scale=pi/(2*J) if t is None else t
        out=expm_multiply(-1j*scale*H,init)
        assert abs(np.linalg.norm(out)-1)<2.e-10
        assert abs(np.vdot(out,H@out))<1.e-8
        probs=np.sum(abs(out[-4*d:].reshape(4,d))**2,axis=1)
        coeff=[1,-4,5,-3] if flag else [0,3,0,3]
        ans.extend([sum(probs),probs@coeff])
    return ans[0],ans[2],ans[1]+ans[3]


def rotor():
    L=4; eta=1; N=2*L+2
    print('SU(2), L4, alpha=eta=1, constant initial gauge wavefunction')
    print('J cutoff Dyson_norm_tail terminal_plain terminal_interrupted raw_T')
    for J in [1,2,10,100,5000]:
        K=60
        size=(N*J+eta)*pi/(2*J)
        bound=2*size**(K+1)/factorial(K+1)/(1-size/(K+2))
        assert size<K+2 and bound<1.e-5
        values=chain(K,L,eta,J)
        print(J,K,'%.4g %.8f %.8f %.8f'%(bound,*values),flush=True)
        floor=limits(2,L,1,0,0,eta,J)[-1]
        assert -values[-1] + 12*bound+1.e-8 >= floor
    test=chain(4,L,0,2,t=0.8)
    exact=electric(2,2,F(4,5),gamma=0)[0]
    assert abs(test[-1]-float(exact))<1.e-11
    print('PASS independent SU(2) cross-check of two-mode reduction')
    print('PASS field norm, energy, and sign-bound checks')


if __name__=='__main__':
    certify()
    verify_group()
    sharper()
    rotor()

