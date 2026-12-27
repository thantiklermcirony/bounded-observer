"""Near the common speed. Independent angle, time and finite-walk calculations."""
from math import pi,sqrt
import numpy as np
from scipy.special import airy
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from spectrum import grid,probs,finite,branch,edge

def invariants(M):
    return np.array([.25*(M[1,1]-M[0,1]**2/M[0,0]),(4/3)*M[0,0]])

def time_gram(end=np.inf,sigma=0.):
    # x = k/L^3, p = 2/(3x)^(1/3). The two columns are f, -d_a f_a.
    p0=(8/(3*end))**(1/3)
    def integrand(p):
        y=p-16*sigma/(3*p*p)
        ai,dai=airy(y)[:2]
        row=np.array([ai,-ai-p*dai])
        return 9/4*p**4*np.outer(row,row)
    if not sigma:return quad_vec(integrand,p0,24,epsabs=1.e-13,epsrel=1.e-12)[0]
    assert end<np.inf and p0<14
    return quad_vec(integrand,p0,24,epsabs=1.e-13,epsrel=1.e-12)[0]

def scaled_spectrum(sigma,n=480):
    """Integrate over Im U=y. Outside the propagating arc Re U grows."""
    bound=sqrt(max(0,16*sigma/3))
    u,d=grid(n)
    M=np.zeros((2,2))
    for arc in (True,False):
        if arc and not bound:continue
        if arc:
            y=bound*u
            weight=d*bound
            a=0*y
            J=2*sigma-3*y*y/8
            t=2*sigma*y-y**3/8
        else:
            y=bound+32*u*u
            weight=d*64*u
            a=np.sqrt(np.maximum(0,3*y*y-16*sigma))
            J=3*y*y-4*sigma
            t=y**3-4*sigma*y
        U=a+1j*y
        assert np.max(abs(U**3/8+2*sigma*U-1j*t))<1e-9
        row=np.column_stack((np.ones(len(U)),U))
        M+=2/pi*(row.conj().T@((np.exp(-2*a)*weight*J)[:,None]*row)).real
    return M

def gate(frac,i):
    target=invariants(time_gram())[i]*frac
    return brentq(lambda t:invariants(time_gram(t))[i]-target,.03,100.)

def large_window(L,c,x,n=600):
    # Direct inversion of the exact finite-depth symbol at k nearest x L^3.
    j=2*round((x*L**3-L)/2)+L
    x=j/L**3
    u,d=grid(n)
    k0=edge(c)
    result=np.zeros(2)
    for arc in (True,False):
        if arc and not k0:continue
        if arc:k,wt=k0*u,d*k0
        else:
            span=18/L
            k,wt=k0+span*u**2,d*2*span*u
        v,theta,w,J=branch(c,k,arc)
        phase=j*theta-L*k
        h=np.exp(-2*L*v+1j*phase)*wt*J*L**3/pi
        result+=np.array([h.sum().real,(h*(sqrt(3)*w-1)*L).sum().real])
    p=2/(3*x)**(1/3)
    sig=(c-.5)*L**2
    ai,dai=airy(p*(1-2*sig*x))[:2]
    return result,3*p**4/8*np.array([ai,-ai-p*dai])

def main():
    M=time_gram()
    expected=np.array([[1.,1.5],[1.5,4.]])/(2*pi*sqrt(3))
    assert np.max(abs(M-expected))<1.e-12
    print('Critical lifetime scaled matrix')
    print('%.9f  %.9f  %.9f'%(M[0,0],M[0,1],M[1,1]))
    for a in (.5,.9,.95):
        print('Share %.2f   scaled ticks T/L^3   worst %.8f   best %.8f'%(a,2*gate(a,0),2*gate(a,1)))
    print('At T=2 L^3, share of optimal lifetime probability, first worst then best')
    for L in (2,4,6,8,10):
        Y=finite(L,.5,2*L**3)
        ratio=np.linalg.eigvalsh(Y.T@Y)/probs(.5,L)
        print('%3d %.8f %.8f'%(L,*ratio))
    limit=invariants(time_gram(1))/invariants(M)
    print('lim %.8f %.8f'%tuple(limit))
    assert max(abs(ratio-limit))<.03
    print('Scaled maximum-speed offset, predicted lower and upper, finite depth 512')
    errors=[]
    for sig in (-.25,-.05,0.,.05,.25,1.):
        G=scaled_spectrum(sig)
        p=invariants(G)
        if sig==0:assert np.max(abs(M-G))<1e-11
        L=512
        f=probs(.5+sig/L**2,L,768)*[L**5,L**3]
        print('%6.2f  %.9f  %.9f   %.9f  %.9f'%(sig,*p,*f))
        assert max(abs(f/p-1))<.015
        # Compare actual Airy integrals and independent finite-depth Fourier coefficients.
        for x in (.25,.5,1.,2.):
            r,a=large_window(128,.5+sig/128**2,x,2600)
            assert max(abs(r-a))<.026
        # Direct finite walk and clipping to its first 2 L^3 ticks.
        B=invariants(time_gram(1.,sig))
        L=9
        Y=finite(L,.5+sig/L**2,2*L**3)
        f=np.linalg.eigvalsh(Y.T@Y)*[L**5,L**3]
        errors.append(max(abs(f/B-1)))
    print('Depth 9, largest finite-window relative deviation from leading terms %.4f'%max(errors))
    assert max(errors)<.19
    print('All critical and near-critical checks passed. Integer ticks use k=T/2.')
if __name__=='__main__':main()
