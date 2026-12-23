"""R66 one-site cone, number/gradient gates and the cost of a local winding phase.
Requires Python 3.12, NumPy, assertions on. Dimensionless units.
"""
from math import sqrt, pi, expm1, sin, cos, log2
import numpy as np

if not __debug__:
    raise RuntimeError('Run with assertions enabled')

def near(x,y,tol=2.e-12):
    assert abs(x-y)<=tol,(x,y)


def circuit():
    # Seven sites plus an inaccessible reference. Law-independent entangled input.
    n=8
    k=np.arange(1,2**n+1,dtype=float)
    inp=(np.cos(k*k/37.)+1j*np.sin(k*k*k/370.)).reshape((2,)*n)
    inp=inp/np.linalg.norm(inp)
    # Five layers of disjoint two-site controls. A layer beginning at 1 leaves 0 alone.
    layers=[[(s,s+1) for s in range(t%2,6,2)] for t in range(5)]
    cone={0}
    needed=set()
    for t in reversed(range(len(layers))):
        prior=set(cone)
        for pair in layers[t]:
            if prior.intersection(pair):
                needed.add((t,pair))
                cone.update(pair)
        assert max(cone)<=len(layers)-t
    total=sum(len(g) for g in layers)
    assert len(needed)<total and 6 not in cone
    occupation=np.array([0.,0.,1.,1.])
    def run(law,trim,offset=0.):
        y=inp.copy()
        budgets=[]
        for t,layer in enumerate(layers):
            for pair in layer:
                if trim and (t,pair) not in needed:
                    continue
                u=0.041+0.003*(pair[0]+2*t)
                x=np.moveaxis(y,pair,(0,1)).reshape(4,-1)
                if (t,pair) in needed:
                    budgets.append(u*np.linalg.norm(x[2:])**2)
                D=np.exp(-1j*law*u*(occupation+offset))
                # A real product rotation followed by an entangling permutation.
                angle=0.7+u
                c,s=cos(angle),sin(angle)
                B=np.array([[c,-s],[s,c]])
                C=np.kron(B,B.T)[[0,1,3,2]]
                z=C@(D[:,None]*x)
                y=np.moveaxis(z.reshape(inp.shape),(0,1),pair)
        v=y.reshape(2,-1)
        return y.ravel(),v@v.conj().T,np.array(budgets)
    flat,ref,E0=run(0,True)
    for label in (-1,0,1):
        x,rho,ener=run(label,True)
        _,full,all_en=run(label,False)
        _,shift,_=run(label,True,329.)
        assert np.linalg.norm(full-rho)<1e-12
        assert np.linalg.norm(ener-all_en)<1e-12
        assert np.linalg.norm(shift-rho)<1e-12
        bound=np.sqrt(E0*ener).sum()
        distance=np.linalg.norm(x-flat)
        assert distance**2<=2*bound+1.e-13
        assert np.linalg.norm(rho-ref,'nuc')/2<=distance+1.e-13
        if label:
            for q in (1.,1.25,1.5,1.75,2.):
                th=np.array([.041+.003*(p[0]+2*t) for t,p in sorted(needed)])
                S=th.sum()
                e=np.maximum(E0,ener)/th  # projectors have identical moments
                low=th*np.sqrt(e)*S**((q-2)/2)
                high=2*th*e*S**(q-1)
                assert distance<=low.sum()+sqrt(high.sum())+1e-12
    print('Backward cone:',len(needed),'of',total,'gates,',len(cone),'of 7 sites.')
    print('Three laws: one-site density, input energies, common shifts and overlap bounds passed.')


def oscillator():
    print('N^q moment = 1. Columns give advantage / dose^(q/2).')
    print('  n     q=1       q=3/2      q=2     gradient / dose')
    for power in (4,8,12,16,20):
        n=2**power
        delta=2*pi/(3*n)
        scales=[]
        for q in (1.,1.5,2.):
            p=np.array([0.,1/(2*n**q),1/(2*(2*n)**q)])
            p[0]=1-p.sum()
            near(p[1]*n**q+p[2]*(2*n)**q,1.)
            labels=np.array([-1,0,1])
            states=np.sqrt(p)*np.exp(-1j*delta*np.outer(labels,[0,n,2*n]))
            read=np.exp(-2j*pi/3*np.outer(labels,np.arange(3)))/sqrt(3)
            probs=np.abs(read.conj()@states.T)**2
            assert np.max(abs(probs.sum(axis=0)-1))<2e-15
            adv=np.trace(probs)/3-1/3
            a,b,c=np.sqrt(p)
            near(adv,2*(a*b+b*c+c*a)/3)
            scale=adv/(delta**(q/2))
            assert 0.2<scale<1
            scales.append(scale)
        grad=sqrt(-expm1(-2*delta**2))/(3*delta)
        assert .45<grad<.48
        print('%7d'%n+'  '+ '  '.join('%.6f'%s for s in scales+[grad]))

def price():
    A=2*pi/3
    u=A/sqrt(3)
    b,d,c,e=-2*A/3,-A/3,(-2-2*u)/3,(u-2)/3
    def gap(t):
        return t-(A+b*np.cos(t)+c*np.sin(t)+d*np.cos(2*t)+e*np.sin(2*t))
    def derivative(t):
        return 1+b*np.sin(t)-c*np.cos(t)+2*d*np.sin(2*t)-2*e*np.cos(2*t)
    for r in (0,1,2):
        near(gap(A*r),0)
        near(derivative(A*r),3. if r==0 else 0.)
    z=np.linspace(0,2*pi,120001)
    assert np.min(gap(z))>-4.e-15
    assert np.max(np.abs(derivative(z)-(1+2*np.cos(z))*(
        1+2*e-2*e*np.cos(z)+b*np.sin(z))))<4e-15
    print('Three phase price 2 pi / 3 = %.10f. Checked derivative factorization and contact nodes.'%A)
    # A fixed input qutrit fans out by controlled additions. Logical codewords
    # stay constant as a whole during all number exposures.
    for dimension in (1,2,3,4):
        for side in range(2,11):
            for dwell in (1,side):
                M=side**dimension*dwell
                delta=A/M
                psi=np.exp(-1j*delta*M*np.outer([-1,0,1],[0,1,2]))/sqrt(3)
                assert np.linalg.norm(psi@psi.conj().T-np.eye(3))<1.e-14
                assert (2*dimension*(side-1)+dwell)<=(2*dimension+1)*side
    print('72 cubic code settings in dimensions 1 through 4 reached three orthogonal states.')

def local():
    print('Local Gaussian test. Columns are epsilon, fixed-volume gap / epsilon^2,')
    print('expanded gap / epsilon^4, expanded centered lower bound / epsilon^4.')
    for j in range(2,10):
        eps=2.**(-j)
        results=[]
        for vol in (1.,1/eps):
            variance=1/(4*vol**2)     # <P^2>=1, local [S,P]=i/vol
            gap=eps**2*expm1(2*variance)/4
            centered=eps**2/(48*vol**2)
            # Exact variance of sinh(S)^2 under centered Gaussian S.
            spread=eps**2*expm1(4*variance)/(4*sqrt(2))
            assert centered<spread
            assert gap>=eps**2/(8*vol**2)
            # At the origin the interval length is maximized over the choice of shift.
            r=1/(32*vol**2)
            assert 2*np.arcsinh(sqrt(2*r))*vol<=.5+1.e-15
            results.append(gap)
        if j%2==0:
            print('%.8f  %.8f  %.8f  %.8f'%(eps,results[0]/eps**2,
                                               results[1]/eps**4,centered/eps**4))
    near(log2(results[0]/(eps**2*expm1(.5)/4)),0.)

def winding_tails():
    print('Two separated winding packets, v = t = 1, trace distances divided by')
    print('the constant, 1/log, epsilon and epsilon^2 scales respectively.')
    w=.08
    s=np.linspace(-w,w,2049)
    mass=np.cos(pi*s/(2*w))**2
    mass/=mass.sum()
    for j in [4,8,12,16,20]:
        eps=2.**(-j)
        k=eps**2/2
        center=np.arcsinh(sqrt(pi/k))
        low=k*np.sinh(s)**2
        high=(sqrt(pi)*np.cosh(s)+sqrt(pi+k)*np.sinh(s))**2
        assert max(low)<.01 and max(abs(high-pi))<.6
        scales=[.5,1/center**2,eps**2,eps**4]
        rows=[]
        # 1-|overlap|^2 via a difference norm, without cancellation.
        for p in scales:
            u,v=np.expm1(-1j*low),np.expm1(-1j*high)
            avg=(1-p)*(mass@u)+p*(mass@v)
            var=(1-p)*(mass@(abs(u-avg)**2))+p*(mass@(abs(v-avg)**2))
            assert var>p*(1-p)*3
            rows.append(sqrt(var))
        columns=[rows[0],rows[1]*j*np.log(2.),rows[2]/eps,rows[3]/eps**2]
        assert all(.75<x<2.1 for x in columns)
        print('2^-%2d   '%j+'   '.join('%.6f'%z for z in columns))

if __name__=='__main__':
    circuit()
    oscillator()
    price()
    local()
    winding_tails()
    print('Examples are model checks. The bounds for all states are proved analytically.')
