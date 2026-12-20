"""Simultaneous dynamical solution and a local chart of time-tagged records.
The spacelike polygon is prescribed in flat 1+1 spacetime. Its nodes alternate
cell centres and independent faces. Neither its metric nor gravity is solved here.
"""
import numpy as np
from current_check import right,left,fields,responses,gradient,energies,arithmetic,currents


def face_matrix(shifts,h):
    """Re-average a C^2 reconstruction over displaced cells. Periodic.
    Input columns are cell averages. Displacements are from reference faces.
    """
    d=np.asarray(shifts)/h
    n=len(d)
    if max(abs(d))>=.45: raise ValueError("Outside the chosen chart")
    I=np.eye(n)
    F=(I+np.roll(I,-1,axis=0))/2
    L=np.roll(F,1,axis=0)
    # Primitive in cell u, use the side of the face actually entered.
    def area(j,u):
        j=j%n
        S=u**4*(2.5+u*(-3+u))
        P=u**4*(35+u*(-84+u*(70-20*u)))
        return u*L[j]+S*(F[j]-L[j])+P*(I[j]-(L[j]+F[j])/2)
    # Integrated change to each original cell's right boundary.
    J=np.array([area(i+1,e) if e>=0 else area(i,1+e)-I[i] for i,e in enumerate(d)])
    return (I+J-np.roll(J,1,axis=0))/(1+d-left(d))[:,None]


def rhs(Y,h):
    # Vectorized derivatives. Also accumulate each endpoint contribution to
    # the outgoing and incoming bond momentum over that endpoint's clock.
    phi,p,_,_=np.split(Y,4,axis=-1)
    q,w,X=fields(np.concatenate([phi,p],axis=-1),h)
    if np.min(q.real)<=0: raise ArithmeticError("Density chart exited")
    _,v,A=responses(q,X)
    BI=A*w
    BL=A*left(w)
    b=BI+right(BL)
    return np.concatenate([v,b-left(b),BI,BL],axis=-1)


def trajectories(z,times,h,nstep):
    # Last two axes are sample time and variables, initial data can be batched.
    n=z.shape[-1]//2
    shape=z.shape[:-1]+(len(times),4*n)
    state=np.zeros(shape,dtype=np.result_type(z,times,float))
    state[...,:2*n]=np.expand_dims(z,-2)
    dt=times[:,None]/nstep
    for _ in range(nstep):
        a=rhs(state,h)
        b=rhs(state+a*dt/2,h)
        c=rhs(state+b*dt/2,h)
        d=rhs(state+c*dt,h)
        state+=dt*(a+2*b+2*c+d)/6
    return state


def timed(z,T,h,steps):
    n=len(T)
    if np.max(abs(T))==0: return z.copy()
    out=trajectories(z,T,h,steps)
    phi,_,Ri,Li=np.split(out,4,axis=-1)
    diag=lambda a: np.diagonal(a,axis1=-2,axis2=-1)
    bond=diag(Ri)+right(diag(Li))
    p=z[...,n:]+bond-left(bond)
    return np.concatenate([diag(phi),p],axis=-1)


def record(z,Y,h,steps=12):
    T,X=Y[0,::2],Y[1,1::2]
    b=face_matrix(X,h)
    ff,pp=np.split(timed(z,T,h,steps),2,axis=-1)
    return np.concatenate([ff@b.T,pp@np.linalg.inv(b)],axis=-1)


def inverse(readings,Y,h,steps=12):
    # Independently recover a common equal-time state by local Newton inversion.
    z=readings.copy()
    for _ in range(12):
        delta=readings-record(z,Y,h,steps)
        if np.max(abs(delta))<5.e-14: return z
        jac=gradient(lambda zz:record(zz,Y,h,steps),z)
        z+=np.linalg.solve(jac,delta)
    raise ArithmeticError("No inverse found in this neighbourhood")


def direction(Y,lapse,h,tangent=None):
    # Y stores time and displacement from a uniform half-mesh. Stencils
    # on both sorts of nodes, evaluated from measured centre-to-centre
    # or face-to-face chords. They are independent embedding coordinates.
    if tangent is None: tangent=np.zeros_like(lapse)
    a=right(Y[0])-left(Y[0])
    b=h+right(Y[1])-left(Y[1])
    if np.any(b<=abs(a)) or np.any(h/2+right(Y[1])-Y[1]<=abs(right(Y[0])-Y[0])):
        raise ValueError("Nonspacelike geometry")
    return np.array([b*lapse+a*tangent,a*lapse+b*tangent])/np.sqrt(b*b-a*a)


def smear(N):
    out=np.empty(2*len(N))
    out[::2]=N
    out[1::2]=(N+right(N))/2
    return out


def vector(grad):
    a,b=np.split(grad,2)
    return np.r_[b,-a]


def X(z,fn):
    return vector(gradient(fn,z).reshape(-1))


def commutator(z,Y,h,N,M,eps,steps=8):
    # Signed finite differences of the records from the two normal orders.
    # V(N) evaluated on a displaced surface, and likewise V(M).
    U,V=smear(N),smear(M)
    total=np.zeros_like(z)
    space=np.zeros_like(Y)
    for i in (-1,1):
        for j in (-1,1):
            m=Y+eps*i*direction(Y,V,h)
            n=Y+eps*j*direction(Y,U,h)
            mn=m+eps*j*direction(m,U,h)
            nm=n+eps*i*direction(n,V,h)
            total+=i*j*(record(z,mn,h,steps)-record(z,nm,h,steps))
            space+=i*j*(mn-nm)
    return total/(4*eps**2),space/(4*eps**2)


def path(readings,path,h):
    z=readings
    for a,b in zip(path,path[1:]):
        z=record(inverse(z,a,h),b,h)
    return z


def main():
    n=8
    h=1/n
    null=np.zeros((2,2*n))
    idx=np.arange(n)
    q=np.array([.4,.2,.6,.3,.5,.7,.3,.4])
    data=[("single",h*np.r_[0.,.2,.2,np.zeros(5),q]),
          ("double",h*np.r_[0.,.2,.4,np.zeros(5),q]),
          ("rough",h*np.r_[.17*(-1.)**idx,.4+.2*(-1.)**idx])]
    N,M=np.eye(n)[0],np.eye(n)[1]
    print("Initial slice. Errors are infinity norms of state velocities.")
    for name,z in data:
        if name=='rough': N,M=(idx%2==0)*1.,(idx%2==1)*1.
        wedge=N*right(M)-M*right(N)
        old=X(z,lambda zz:currents(zz,h)@wedge)
        D=X(z,lambda zz:arithmetic(zz,h)@wedge)
        full=np.zeros(2*n)
        full[1::2]=wedge/h
        full[::2]=(wedge+left(wedge))/(2*h)
        # Check the first-order single normal derivative independently.
        e=h*1.e-5
        ref=X(z,lambda zz:energies(zz,h)@N)
        delta=e*direction(null,smear(N),h)
        estimate=(record(z,delta,h)-record(z,-delta,h))/(2*e)
        assert max(abs(ref-estimate))<1.e-8
        # Evolve raw canonical variables at a common aligned time.
        same=np.zeros_like(null)
        same[0,:]=.03*h
        raw=trajectories(z,np.array([.03*h]),h,12)[0,:2*n]
        err=max(abs(raw-record(z,same,h)))
        assert err<1e-12
        print(f"{name} single-lapse error={max(abs(ref-estimate)):.3g} aligned={err:.3g} frozen mismatch={max(abs(D-old)):.8g}")
        errors=[]
        for scale in (.04,.02,.01,.005,.0025):
            eps=h*scale
            estimated,g=commutator(z,null,h,N,M,eps)
            errors.append(max(abs(estimated-D)))
            print(f" eps/h={scale:6.4f} face error={max(abs(g[1]-full)):.3e}  record error={errors[-1]:.3e}")
        assert errors[-1] < max(abs(D))*2.e-4 and errors[-1]<errors[0]/50
    # Paths with the same initial and final geometry need not use the same
    # intermediate events. A raw, simultaneous canonical assumption is tested.
    z=data[1][1]
    r=np.arange(2*n)
    a=.034*h*np.array([np.sin(.7*r),np.cos(1.3*r)])
    b=.047*h*np.array([np.cos(.9*r),np.sin(.85*r)])
    c=.03*h*np.array([np.sin(.75*r+.7),np.cos(.6*r)])
    y=a+b+c
    for point in (a,b,c,a+b,b+c,y): direction(point,np.ones(2*n),h)
    one=path(z,[null,a,a+b,y],h)
    two=path(z,[null,c,b+c,y],h)
    returned=path(one,[y,c,null],h)
    jac=gradient(lambda zz:record(zz,y,h),z)
    J=np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])
    poisson=jac@J@jac.T
    area=abs(one[n:].sum()-z[n:].sum())
    print(f"Path discrepancy={max(abs(one-two)):.3g} round trip={max(abs(returned-z)):.3g} total p error={area:.3g}")
    print(f"Endpoint Jacobian condition={np.linalg.cond(jac):.6f} canonical defect={np.max(abs(poisson-J)):.7g}")
    print(f"Endpoint difference from refined integration={max(abs(one-record(z,y,h,24))):.3g}")
    assert max(abs(one-two))<1e-11 and max(abs(returned-z))<1e-11 and area<1e-12
    assert np.max(abs(poisson-J))>1.e-10
    # Checkerboard lapses would make all centre shifts vanish.
    print("PASS  First derivatives, original geometry target, distinct paths and noncanonical warning.")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    main()
