"""Static two-qubit frame helper and NumPy checks. First tensor factor is qargs[0]."""
from itertools import product
from math import sin
import numpy as np

labels = "ixzy"  # key = x_bit + 2*z_bit
pairs = list(product(labels, repeat=2))
negative = {"cx": {"xz","yy"}, "cz": {"xy","yx"}, "rzz": set()}


def frame(name, pair, theta=None):
    """Return commanded angle and the two output Paulis, up to global phase."""
    a, b = map(labels.index, pair)
    if name == "rzz":
        return (-theta if (a ^ b) & 1 else theta), pair
    if name == "cx":
        return None, (labels[a ^ (b & 2)], labels[b ^ (a & 1)])
    if name == "cz":
        return None, (labels[a ^ ((b & 1) << 1)], labels[b ^ ((a & 1) << 1)])
    raise ValueError(name)


def pauli_twirl_2q_circuit(qc, rng):
    """For static circuits with ordinary unconditional gates. Qiskit optional."""
    result = qc.copy_empty_like()
    for inst in qc.data:
        op, q = inst.operation, inst.qubits
        if op.name not in ("rzz","cx","cz"):
            result.append(op, q, inst.clbits)
            continue
        pre = pairs[int(rng.integers(16))]
        angle, post = frame(op.name, pre, op.params[0] if op.name=="rzz" else None)
        if "".join(pre) in negative[op.name]:
            result.global_phase += np.pi
        for p, wire in zip(pre, q):
            if p != "i":
                getattr(result,p)(wire)
        if op.name == "rzz":
            result.rzz(angle, *q)
        else:
            result.append(op,q,inst.clbits)
        for p, wire in zip(post, q):
            if p != "i":
                getattr(result,p)(wire)
    return result


def test():
    # Runner's original tables in the order read.
    old_rzz = "ii iz zi zz xx yy xy yx".split()
    old_cx = "iiii ixix iyzy izzz xixx xxxi xyyz xzyy yiyx yxyi yyxz yzxy zizi zxzx zyiy zziz".split()
    p = dict(i=np.eye(2),x=np.array([[0,1],[1,0]]),
             z=np.diag([1,-1]),y=np.array([[0,-1j],[1j,0]]))
    mat = lambda word: np.kron(p[word[0]],p[word[1]])
    I = np.eye(4)
    H = mat("zz")
    R = lambda angle: np.diag(np.exp(-.5j*angle*np.diag(H)))
    CX, CZ = I[[0,1,3,2]], np.diag([1,1,1,-1])
    superop = lambda u: np.kron(u.conj(),u)
    close = lambda a,b: np.allclose(a,b,atol=1e-13,rtol=0)
    assert len(set(old_cx)) == 16
    for row in old_cx:
        assert frame("cx",tuple(row[:2]))[1] == tuple(row[2:])
    assert all(close(mat(w)@H@mat(w),H) for w in old_rzz)
    assert len(old_rzz) == 8
    print("Runner CX table agrees on all 16 labels. Original RZZ commutants 8/8.")
    t, d = .7, .02
    mix = lambda e: (1-sin(e/2)**2)*superop(I)+sin(e/2)**2*superop(H)
    for name,U in [("cx",CX),("cz",CZ),("rzz",R(t))]:
        signs, channels, angles = [], [], []
        for pre in pairs:
            angle, post = frame(name,pre,t)
            P, Q = mat(pre),mat(post)
            G = R(angle) if name=="rzz" else U
            amp = np.trace(Q@G@P@U.conj().T)/4
            assert close(Q@G@P,amp*U) and abs(abs(amp)-1)<1e-13
            assert close((-1 if "".join(pre) in negative[name] else 1)*Q@G@P,U)
            signs.append("".join(pre) if amp.real<0 else "")
            channels.append(superop(Q@R(d)@G@P@U.conj().T))
            angles.append(angle)
        assert close(np.mean(channels,axis=0),mix(d))
        print(name, "16/16 ideal up to phase. Negative phases", [x for x in signs if x],
              "additive output ZZ error matches exact Pauli mixture")
        if name=="rzz":
            assert angles.count(t)==angles.count(-t)==8

    for name, words in [("old",old_rzz),("new",pairs)]:
        for kind, err in [("additive",lambda a:d),("fractional",lambda a:d*a)]:
            mats = []
            for pre in words:
                P = mat(pre)
                angle = t if name=="old" else frame("rzz",pre,t)[0]
                mats.append(superop(P@R(angle+err(angle))@P@R(-t)))
            channel = np.mean(mats,axis=0)
            target = mix(d) if name=="new" and kind=="additive" else superop(R(err(t)))
            assert close(channel,target)
            print(f"{name} {kind:10} residual coherence factor {channel[4,4]:.10f}")
    print(f"Corrected additive ZZ probability {sin(d/2)**2:.12f}")


if __name__ == "__main__":
    test()
