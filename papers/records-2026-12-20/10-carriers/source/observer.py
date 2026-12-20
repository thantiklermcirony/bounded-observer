"""A reversible finite observer on a resonant recoil sector.

Free energy, total momentum and net charge are diagonal.  The work
store has zero momentum.  Each row is an ideal model calculation.
The last case uses an incoming slow particle as well as a fast one.
That scattering is a control, distinct from emission into vacuum.
"""
import csv
import math
import numpy as np


# Channel 0 = incoming A, 1 = outgoing B, 2 = empty spectator
# with zero energy. Work bit, memory and display follow the channel.
SHAPE = (3, 2, 2, 2)
SIZE = math.prod(SHAPE)
LABEL, WORK, MEMORY, DISPLAY = np.indices(SHAPE).reshape(4, -1)
EMITTED = LABEL == 1
X = np.eye(2)[::-1]
I = np.eye(SIZE)
IN = I[:, 0].astype(complex)
OUT = np.ravel_multi_index((1, 1, 0, 0), SHAPE)


def models():
    def fast(p):
        return math.hypot(2., p)

    def slow(p):
        return math.hypot(1., .8*p)

    yield "neutral", fast(18), fast(16)+slow(2), 18, 16+2
    yield "opposite_charges", fast(18), fast(14)+2*slow(2), 18, 14+2+2
    yield "elastic_control", fast(18)+slow(4), fast(16)+slow(6), 18+4, 16+6


def check(x,y=0.):
    assert np.max(np.abs(x-y)) < 2.e-12


def step(U, V):
    write = I[:, np.ravel_multi_index(
        (LABEL, WORK, MEMORY ^ EMITTED, DISPLAY), SHAPE)]
    show = I[:, np.ravel_multi_index(
        (LABEL, WORK, MEMORY, DISPLAY ^ MEMORY), SHAPE)]
    gates = [U,write,show,show,write,V]
    T = np.zeros((6,SIZE,6,SIZE),complex)
    for j,g in enumerate(gates):
        T[(j+1)%6,:,j,:] = g
    return T.reshape(6*SIZE,6*SIZE), gates


def trial(name,ea,eb,pa,pb,theta):
    gap = ea-eb
    assert gap>0 and pa==pb
    # Net charge of the fast particle is 1. The emitted particle
    # is either neutral or accompanied by its opposite charge.
    charge = np.array([1,1,0])[LABEL]
    energy = np.array([ea,eb,0.])[LABEL]+gap*WORK
    momentum = np.array([pa,pb,0.])[LABEL]
    # Rotate only the resonant channels A0 and B1. Other channels,
    # including either work bit in the vacuum, do not mix.
    U = np.eye(6,dtype=complex)
    U[np.ix_([0,3],[0,3])] = math.cos(theta)*np.eye(2)-1j*math.sin(theta)*X
    U = np.kron(U,np.eye(4))
    T,gates = step(U,U.conj().T)
    check(T.conj().T@T,np.eye(6*SIZE))
    check(np.linalg.matrix_power(T,6),np.eye(6*SIZE))
    for a in (charge, energy, momentum):
        d = np.tile(a,6)
        check(T*d[None,:],d[:,None]*T)
    check(U[:,LABEL==2],I[:,LABEL==2])
    stages = [IN]
    for g in gates:
        stages.append(g@stages[-1])
    omega = np.concatenate(stages[:6])/math.sqrt(6)
    stationary = np.linalg.norm(T@omega-omega)
    check(stationary)
    check((np.tile(energy,6)-ea)*omega)
    p = np.abs(stages[3])**2
    check(p[(EMITTED!=MEMORY)|(MEMORY!=DISPLAY)])
    s = math.sin(theta)**2
    check(p@WORK,s)
    check(p@DISPLAY,s)
    check(stages[6],IN)

    # Preserve an external copy of the display at tick 3 by appending
    # a fresh, orthogonal tag for each possible output.
    tagged = stages[3][:,None]*np.eye(2)[DISPLAY]
    for g in gates[3:]:
        tagged = g@tagged
    retained = np.sum(np.abs(tagged)**2,axis=1)
    check(retained[(MEMORY+DISPLAY)!=0])
    check(retained[0],s**2+(1-s)**2)
    check(retained[OUT],2*s*(1-s))
    check(retained@energy,ea)

    # Even without undoing U, the entire register resets as an operator
    # identity at the clock boundary. This covers arbitrary entangled
    # inputs. Check 31 consecutive cycles on a changing signal as well.
    _,changing = step(U,I)
    cycle = np.eye(SIZE,dtype=complex)
    for g in changing:
        cycle = g@cycle
    check(cycle,U)
    state = IN.copy()
    for j in range(1,32):
        for k,g in enumerate(changing):
            state = g@state
            if k==2:
                check(state[(EMITTED!=MEMORY)|(MEMORY!=DISPLAY)])
                check(abs(state[EMITTED])@abs(state[EMITTED]),math.sin(j*theta)**2)
        check(state[(MEMORY+DISPLAY)!=0])
    return [name,theta,gap,p@DISPLAY,gap*(p@WORK),stationary,
            abs(stages[6][0])**2,retained[0],gap*(retained@WORK),abs(state[OUT])**2]


def run():
    rows=[]
    for model in models():
        for theta in (0.,math.pi/8,math.pi/4,math.sqrt(2),math.pi/2):
            row = trial(*model,theta)
            rows.append(row)
            if theta==math.pi/4:
                print("%s gap %.12f closed return %.8f tagged return %.8f"%
                      (row[0],row[2],row[6],row[7]))
    with open("observer.csv","w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["model","theta","gap","display_one","peak_mean_work",
                         "stationary_error","closed_return","tagged_return",
                         "tagged_mean_work","changing_B_after_31"])
        writer.writerows(rows)
    print("PASS  15 clock models with 144 states, 15 retained tags and 465 changing cycles.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
