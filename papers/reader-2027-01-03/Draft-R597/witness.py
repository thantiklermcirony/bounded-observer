"""Independent rational check of the launch tidal inverse and pressure witness."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

h,s,k,K,b=Q(9,8),Q(3,4),2,Q(1,3),Q(45,64)
m,c=Q(999,1024),Q(3,8)
E0,N0=-h*s,Q(799,384)
betas=[-1,Q(-1,2),Q(-1,3),0,Q(1,2),1]
def material(D,a):
    z=max(0,D-c)
    return D*(m+a*z*z),2*a*D*D*z

def launch(D,a,beta):
    rho,p=material(D,a)
    C=h+K*(rho-1)/(2*h)
    B=[h+s,h-s,C]
    th=sum(B)
    # Eight streams at z=0, holding the coordinate momenta fixed.
    P=[p,p,p+b]
    dP=[Q(0)]*2 # only their difference is used, omit the common reader term
    for x,y,z in product((-1,1),repeat=3):
        w=(1+beta*x*y*z)*Q(1,2)
        for j in range(3):P[j]+=w/2
        dL=[-2*B[0],-2*B[1]]
        dp=[k*y*z*Q(1,2),-k*x*z*Q(1,2)]
        for i,pi in enumerate((x,y)):
            # Momentum measure dilutes at rate -th. dE/dt = -th/2 at launch.
            dP[i]+=w*((dL[i]+2*pi*dp[i]-th)/2+th/8)
    assert (dP[0]-dP[1])/2==2*k*beta-4*s
    total=8+b+rho
    assert th**2-sum(t*t for t in B)==2*K*total
    dB=[-th*x+K*(y+(total-sum(P))/2) for x,y in zip(B,P)]
    N=E=Ed=Q(0)
    for i,sign in enumerate((1,-1)):
        # Projection along each transverse eigenaxis. Differentiate both
        # Gauss and normal curvature. Trace-only time derivatives cancel in Ed.
        Ric3dot=sign*4*k*k*s
        ddB=-sum(dB)*B[i]-th*dB[i]-Ric3dot+K*dP[i]
        R0=dB[i]+B[i]**2
        R3=-C*B[i]
        dR0=ddB+2*B[i]*dB[i]
        dR3=-dB[2]*B[i]-C*dB[i]-Ric3dot
        N-=(R0+R3)/2
        E+=sign*(R0+R3)/4
        Ed+=sign*(dR0+dR3)/4
    assert E==-s*C and N==K*(10+2*b+rho+p)/2
    assert Ed==s*(2*th*C-4*k*k-K*(5+b+(rho-p)/2))+K*k*beta
    return E,N,Ed

def root(q):
    t=Q(isqrt(q.numerator),isqrt(q.denominator))
    assert t*t==q
    return t

def inverse(E,N,Ed):
    d=E-E0
    rho,p=1-9*d,Q(5,64)+6*(N-N0)+9*d
    beta=Q(3,2)*(Ed+Q(4017,512)+Q(27,4)*d-Q(8,3)*d*d-Q(3,4)*(N-N0))
    D=(2*rho-p+root((2*rho-p)**2+8*m*p*c))/(4*m)
    return D,p/(2*D*D*(D-c)) if D>c else None,beta

def magnetic():
    # Input slope A_z, exact derivatives at t=0. Work in a transverse
    # shear eigenframe. Use Codazzi in components before taking a half-difference.
    for j in [1,2,4,8,31]:
        drho=Q(25,64)*j
        C_z=K*drho/(2*h)
        # Fixed D. d_t(e B_i) from the spatial derivative of the ADM equations.
        dP=Q(5,4)*j
        r=[-C_z*B+K*(drho-dP)/2 for B in (h+s,h-s)]
        assert (r[0]-r[1])/2==-Q(25,576)*j
        # Compensated launch. Here the output is the t^2 coefficient.
        dD=-Q(25,69)*j
        assert drho+Q(69,64)*dD==0
        dP+=Q(9,32)*dD
        assert dP==Q(845,736)*j
        q_z=-K*dP/2
        # Dropped common scalar term from the second derivative of the ADM source.
        eB=[(-3*q_z*B-3*h*q_z)/2 for B in (h+s,h-s)]
        # D_i K_3i = (B3-B_i) L_ii, spatial principal axes.
        normal=[(h-B)*q_z/2 for B in (h+s,h-s)]
        H=(eB[0]-normal[0]-eB[1]+normal[1])/2
        assert H==-s*q_z==Q(845,5888)*j
    print('Magnetic Weyl / A_z. Fixed-D t coefficient -25/576. Compensated t^2 coefficient 845/5888.')

def main():
    active=off=count=0
    for beta in betas:
        print('beta',beta,'E N E_dot',*launch(1,Q(1,16),beta))
        for D in map(lambda x: Q(x,8),range(2,11)):
            for a in (0,Q(1,128),Q(1,32),Q(1,16),Q(3,32),Q(1,8)):
                obs=launch(D,a,beta)
                assert abs(obs[0]-E0)<Q(1,8)
                assert inverse(*obs)==(D,a if D>c else None,beta)
                if D>c:active+=1
                else:
                    assert obs==launch(D,0,beta)
                    off+=1
                count+=1
    print('Exact launch and bias checks',count)
    print('Full inversion in active region',active)
    print('Coefficient invisible at or below cutoff',off)
    err=Q(1,200)
    tol=(1+Q(27,4)+Q(8,3)*(Q(1,4)+err)+Q(3,4))*err
    gap=K*k*min(b-a for a,b in zip(betas,betas[1:]))
    assert 2*tol<gap
    print('Score error bound',tol,'minimum gap',gap)
    magnetic()
if __name__=='__main__':main()
