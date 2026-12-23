"""Build and replay four 2-qubit OpenQASM 2 circuits for the R49 emulator.

    python -B circuits.py          # read and test the existing files
    python -B circuits.py --write  # regenerate the four .qasm files, then test

No backend connection. The NumPy parser accepts just the generated gate set.
The order used for the internal matrices is |arm,mediator>, i.e. q[0],q[1].
"""
import argparse
from collections import Counter
import math
from pathlib import Path
import re
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
N, M, STEPS = 64, 4, 8
HEADER = ['OPENQASM 2.0;', 'include "qelib1.inc";', 'qreg q[2];', 'creg c[1];']
MEAS = 'measure q[0] -> c[0];'
ANGLES = (('x', 0.), ('y', math.pi/2))
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1., -1.])
H = np.array([[1., 1.], [1., -1.]])/math.sqrt(2)
CX = np.eye(4, dtype=complex)[[0, 1, 3, 2]]


def step_angles(i, j):
    """One block is diag(U0,Uj). Factor out the same U0 on both arms.

    V=Uj U0^dagger=Rz(a) Ry(b) Rz(c). For A=Rz(a)Ry(b/2),
    B=Ry(-b/2)Rz(-(a+c)/2), C=Rz((c-a)/2), ABC=I and AXBXC=V.
    Chronological circuit order is C U0, CX, B, CX, A.
    """
    z = 1-(i+.5)/16
    v, beta = j/N, 1-3/N
    base = (1+z)**2+12*M*z/N+19*M*z*z/N**2
    root = math.sqrt(base)
    longitudinal = root+beta*z*z*v/root
    transverse = v*z*math.sqrt(2-beta**2*z*z/base)
    h = math.hypot(longitudinal, transverse)
    u = 4*N/(16*z*z)
    g = math.sin(u*h)/h
    # V's upper row. Right multiplication by U0^dagger contributes
    # opposite phases to the two columns. Preserve the SU(2) sign.
    phase = complex(math.cos(u*root), math.sin(u*root))
    v00 = complex(math.cos(u*h), -g*longitudinal)*phase
    v01 = -1j*g*transverse*phase.conjugate()
    alpha = math.atan2(v00.imag, v00.real)
    gamma = math.atan2(-v01.imag, -v01.real)
    a, c = -alpha-gamma, -alpha+gamma
    half_b = math.atan2(abs(v01), abs(v00))
    first = math.remainder(2*u*root+(c-a)/2, 4*math.pi)
    return first, -(a+c)/2, -half_b, half_b, a


def emit(j, chi):
    lines = HEADER + [
        f'// N=64, m=4, eta=1, j={j:+d}. Arm q[0], mediator q[1].',
        'h q[0];'
    ]
    for i in range(STEPS):
        a,b,c,d,e = step_angles(i,j)
        lines.extend([
            f'// Step {i+1}, z={1-(i+.5)/16:.5f}',
            f'rz({a:.17f}) q[1];',
            'cx q[0],q[1];',
            f'rz({b:.17f}) q[1];',
            f'ry({c:.17f}) q[1];',
            'cx q[0],q[1];',
            f'ry({d:.17f}) q[1];',
            f'rz({e:.17f}) q[1];'
        ])
    lines.extend([f'u1({chi:.17f}) q[0];','h q[0];',MEAS])
    return '\n'.join(lines)+'\n'


def parse(path):
    """Read the actual files, rejecting unsupported instructions or operands."""
    lines = [s.split('//',1)[0].strip() for s in path.read_text(encoding='ascii').splitlines()]
    lines = [s for s in lines if s]
    assert lines[:4] == HEADER and lines[-1] == MEAS
    out = []
    for line in lines[4:-1]:
        if line == 'h q[0];':
            out.append(('h',0,0.))
        elif line == 'cx q[0],q[1];':
            out.append(('cx',0,0.))
        else:
            m = re.fullmatch(r'(u1|ry|rz)\((-?\d+\.\d+)\) q\[([01])\];',line)
            assert m, line
            name,angle,qubit = m.groups()
            out.append((name,int(qubit),float(angle)))
    return out


def gate(instruction, rz_as_u1):
    name,qubit,angle = instruction
    if name == 'cx':
        return CX
    if name == 'h':
        mat = H
    elif name == 'ry':
        c,s = np.cos(angle/2),np.sin(angle/2)
        mat = np.array([[c,-s],[s,c]])
    elif name == 'u1' or (name=='rz' and rz_as_u1):
        mat = np.diag([1.,np.exp(1j*angle)])
    else:
        assert name == 'rz'
        mat = np.diag(np.exp(1j*np.array([-.5,.5])*angle))
    return np.kron(mat,I) if qubit == 0 else np.kron(I,mat)


def target(i, j):
    """Independent direct exponentials of both two-by-two Hamiltonians."""
    z = (31-2*i)/32
    beta = 61/64
    A = (1+z)**2 + .75*z + (19/1024)*z**2
    out = np.zeros((4,4),complex)
    for arm,v in enumerate((0.,j/64)):
        ham = (np.sqrt(A)+beta*z*z*v/np.sqrt(A))*Z
        ham = ham + v*z*np.sqrt(2-(beta*z)**2/A)*X
        eig,vec = np.linalg.eigh(ham)
        block = (vec*np.exp((-16j/z**2)*eig))@vec.conj().T
        sl = slice(2*arm,2*arm+2)
        out[sl,sl] = block
    return out


def verify(path, j, chi):
    ops = parse(path)
    assert len(ops)==59
    assert Counter(op[0] for op in ops)==dict(h=2,ry=16,rz=24,cx=16,u1=1)
    assert ops[0]==ops[-1]==('h',0,0.)
    assert ops[-2]==('u1',0,chi)
    exact = np.eye(4,dtype=complex)
    steps = [target(i,j) for i in range(STEPS)]
    for step in steps:
        exact = step@exact
    zero,branch = exact[:2,0],exact[2:,2]
    coherence = np.vdot(branch,zero)
    expected = (1+np.real(np.exp(-1j*chi)*coherence))/2
    for rz_as_u1 in (False,True):
        # Some definitions of rz add a scalar phase. Each rz is unconditional
        # here. Permit only one global phase on the entire four-state space.
        matrices = [gate(op,rz_as_u1) for op in ops]
        acc = np.eye(4,dtype=complex)
        for i,step in enumerate(steps):
            block = np.eye(4,dtype=complex)
            for mat in matrices[1+7*i:1+7*(i+1)]:
                block = mat@block
            common = np.vdot(step,block)/4 if rz_as_u1 else 1
            assert abs(abs(common)-1)<2e-12
            assert np.max(abs(block-common*step))<2e-12
            acc = block@acc
        common = np.vdot(exact,acc)/4 if rz_as_u1 else 1
        assert np.max(abs(acc-common*exact))<2e-12
        psi = np.array([1.,0.,0.,0.],complex)
        for mat in matrices:
            psi = mat@psi
        assert abs(np.vdot(psi,psi)-1)<2e-12
        measured = float(np.vdot(psi[:2],psi[:2]).real)
        assert abs(measured-expected)<2e-12
    return measured,coherence,abs(branch[1])**2


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write',action='store_true',help='regenerate the four OpenQASM files before testing')
    args = cli.parse_args()
    print("OpenQASM 2 | N=64 m=4 eta=1 | eight midpoint blocks | no hardware data")
    print("Per circuit: 2 h, 24 rz, 16 ry, 16 cx, 1 u1, 1 arm measurement.")
    print("x is chi=0, y is chi=+pi/2. The zero-angle u1 is counted.")
    product = 1+0j
    for sign,j in [('plus',M),('minus',-M)]:
        probs=[]
        for suffix,chi in ANGLES:
            path = HERE/f'{sign}_{suffix}.qasm'
            if args.write:
                path.write_bytes(emit(j,chi).encode('ascii'))
            prob,coh,leak = verify(path,j,chi)
            probs.append(prob)
            print(f'{path.name:13s} j={j:+2d}  P(arm=0)={prob:.12f}')
        reconstructed = complex(2*probs[0]-1,2*probs[1]-1)
        assert abs(reconstructed-coh)<2e-12
        print(f'  u_{j:+d}={reconstructed.real:.12f}{reconstructed.imag:+.12f}i'
              f'  |u|={abs(coh):.12f}  P(mediator=1 | arm=1 before readout)={leak:.12f}')
        product *= reconstructed
    print(f'u_+ u_-={product.real:.12f}{product.imag:+.12f}i'
          f'  modulus={abs(product):.12f}  argument={np.angle(product):.12f} rad')
    print("All 32 parsed blocks, complete two-arm unitaries and four return probabilities")
    print("match direct matrix exponentials within 2e-12 under both rz phase conventions.")


if __name__ == '__main__':
    main()
