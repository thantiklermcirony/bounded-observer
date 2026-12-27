"""Infer both plateau masses from temporal and label derivatives of late spacings."""
from past import factor,arrival,slope
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
import numpy as np

def observe(z,A,B,duration,kind):
    # Forward calculation of the rest-labelled radial congruence at a fixed final radius.
    c=np.sqrt(2*A)
    r=2*B
    def energy(z):
        def rhs(u,state):
            y,p=state
            x=u*u*(3-2*u) if kind==1 else u**3*(10-15*u+6*u*u)
            M=A+(B-A)*x
            return [duration*z*z*(1-2*M*z*z/y-p**-2)/2,-duration*M*p*z**4/y**2]
        y,p=solve_ivp(rhs,(0,1),[1,1/(1+c*z)],rtol=1.e-12,atol=1.e-14,
                      method="DOP853",max_step=.04).y[:,-1]
        return ((1-2*B*z*z/y)*p+1/p)/2
    def s(z):return slope(z,A,B,duration,kind)
    def label(f):
        h=z*.002
        derivative=(f(z-2*h)-8*f(z-h)+8*f(z+h)-f(z+2*h))/(12*h)
        return -.5*c*z**4*(1+c*z)*derivative
    E,S=energy(z),s(z)
    EL,SL=label(energy),label(s)
    V=np.sqrt(E*E-1+2*B/r)
    J=S*V/E
    temporal=B/(r*r*V)-E*EL/(V*V*S)
    along=S*temporal-(E/(V*V)-1/E)*EL-SL/S
    return np.array([J,temporal,along])

def recover(data):
    J,temporal,along=data
    s=along/temporal
    mass=(J/s)**3/(4*temporal)
    mu=brentq(lambda x:factor(x)-s,.02,60.)
    return np.array([mu*mass,mass,s])

def main():
    print('Each estimate uses spacing, proper-time growth and label slope.')
    print('A B duration       naive      inferred A     inferred B     inferred slope')
    for A,B in [(6.,4.),(3.,4.),(4.,4.),(12.,4.)]:
        for duration,kind in [(40,1),(120,2)]:
            outputs=[]
            for R in (25600,102400,409600):
                data=observe(R**-.5,A,B,duration,kind)
                outputs.append(recover(data))
            first=2*outputs[1]-outputs[0]
            if abs(first[0]/A-1)>=.002:print(' Earlier pair missed 0.2 percent target. Old estimate %.6f'%first[0])
            pair=2*outputs[2]-outputs[1]
            old,new,s=pair
            naive=data[0]**3/(4*data[2])
            print('%2d %2d %4d %15.7f %14.7f %14.7f %16.9f'%(A,B,duration,naive,old,new,s))
            assert abs(new/B-1)<.001 and abs(old/A-1)<.002
            # Rescaling labels by 0.9 changes the inferred past, not the present.
            altered=recover(data/np.array([.9,1.,.9]))
            assert abs(altered[1]-outputs[2][1])<1.e-10
            assert abs(altered[0]-outputs[2][0])>.1
    print('Final pair uses R=102400 and 409600, known ratio 4. No measurement noise.')
    print('Rescaling the early labels spoils the old mass, preserving the present estimate.')
if __name__=='__main__':main()
