"""Deterministic small checks of Bridge.md. NumPy only.

B is the recently emitted qubit, D is decoded from earlier emission,
N is the proposed interior partner. Bell labels are I, Z, X, Y.
All basis changes are written explicitly. Floating-point illustrations.
"""

import numpy as np

eye = np.eye(2, dtype=complex)
pauli = [eye, np.diag([1, -1]), eye[::-1], np.array([[0, -1j], [1j, 0]])]
chi = 2*np.eye(4)-1
chi[0, :] = chi[:, 0] = 1
bell = np.stack([s.reshape(4)/np.sqrt(2) for s in pauli])
P = np.einsum("ia,ib->iab", bell, bell.conj())
U = np.stack([np.kron(s, s.conj()) for s in pauli])


def check(a, b):
    np.testing.assert_allclose(a, b, atol=3e-12, rtol=0)


def replay(code, tags):
    """Causal test from the actual four-wire projection followed by T.

    code has axes (BD, remaining exterior output, input). A pair BN and
    a pair DR suffice to generate it with a linear map T on N,R,input.
    """
    _, r, d = code.shape
    T = 2*code.reshape(2, 2, r, d).transpose(2, 0, 1, 3)  # out, N,R,input
    launch = np.einsum("bn,dr->bdnr", eye, eye)/2
    check(np.einsum("onrl,bdnr->bdol", T, launch).reshape(4, r, d), code)
    early = np.einsum("ibdxy,xynr->ibdnr", P.reshape(4, 2, 2, 2, 2), launch)
    both = np.einsum("jbnxy,ixdyr->ijbdnr", P.reshape(4, 2, 2, 2, 2), early)
    out = np.einsum("onrl,ijbdnr->ijbdol", T, both).reshape(4, 4, 4, r, d)
    fourier = np.einsum("jab,brl->jarl", U, code)
    check(out, chi[:, :, None, None, None]*fourier[None]/4)
    Z = np.einsum("ijarl,js->iarsl", out, tags)
    Y = np.einsum("iab,brl->iarl", P, code)
    check(Z.sum(axis=0), np.einsum("arl,s->arsl", code, tags[0]))
    f = chi@tags/4
    mu = np.sum(abs(f)**2, axis=1)
    check(mu.sum(), 1)
    old = np.einsum("iark,iarl->ikl", Y.conj(), Y)
    new = np.einsum("iarsk,iarsl->ikl", Z.conj(), Z)
    for i in range(4):
        check(new[i], sum(mu[a]*old[i ^ a] for a in range(4)))
    return old, new, mu, Y, Z


def accessible(code, keep_D):
    """Connected components of overlapping supports, for a one-column code."""
    assert code.shape[-1] == 1
    v = np.einsum("jab,br->jar", U, code[:, :, 0])
    if keep_D:
        v = v.reshape(4, 2, 2, -1).transpose(0, 1, 3, 2).reshape(4, -1, 2)
    else:
        v = v.reshape(4, -1, 1)
    overlaps = np.einsum("jra,krb->jkab", v.conj(), v)
    link = np.linalg.norm(overlaps, axis=(2, 3)) > 1e-10
    for k in range(4):
        link |= link[:, k, None] & link[None, k, :]
    return len(np.unique(link, axis=0))


def examples():
    # B,D,R order. The first state has a pure B and a DR pair.
    x = 1/np.sqrt(3)
    generic = np.array([np.sqrt((1+x)/2), np.exp(1j*np.pi/4)*np.sqrt((1-x)/2)])
    flat = np.kron(generic, bell[0]).reshape(4, 2, 1)
    ghz = (np.eye(8)[0]+np.eye(8)[7]).reshape(4, 2, 1)/np.sqrt(2)
    native = np.einsum("br,d->bdr", eye/np.sqrt(2), eye[0]).reshape(4, 2, 1)
    print("code             old Bell probabilities                  tags all / D protected")
    for label, c, answer in [("flat", flat, (4, 1)), ("correlated", ghz, (2, 2)),
                              ("native", native, (4, 4))]:
        old, _, _, _, _ = replay(c, np.eye(4))
        counts = accessible(c, False), accessible(c, True)
        assert counts == answer
        print(f"{label:14s}", " ".join(f"{q:.6f}" for q in old[:, 0, 0].real),
              "     ", *counts)
    tags = np.array([eye[0], eye[0], eye[1], eye[1]])
    old, new, _, Y, Z = replay(ghz, tags)
    check(old, new)
    # The physical tag uses B and R only. Check all four columns, not just norms.
    built = np.zeros_like(Z)
    for bd in range(4):
        for r in range(2):
            built[:, bd, r, (bd//2) ^ r, :] = Y[:, bd, r, :]
    check(built, Z)
    print("physical B,R parity tag matches every proposed branch")


def tradeoff():
    p = np.array([.95, 1/60, 1/60, 1/60])
    c = (bell.T * np.sqrt(p)[None, :])[:, :, None]
    old, new, _, _, _ = replay(c, np.eye(4))
    check(old[:, 0, 0], p)
    check(new[:, 0, 0], np.full(4, .25))
    difference = p[0]-p[1]
    print("TV tolerance   mu0           best calibration for this tolerance")
    for tol in (0., .01, .05, .35, .7):
        m = max(.25, 1-tol/difference)
        mu = np.array([m]+[(1-m)/3]*3)
        tags = chi*np.sqrt(mu)[None, :]
        _, new, measured_mu, _, _ = replay(c, tags)
        check(measured_mu, mu)
        check(np.sum(abs(p-new[:, 0, 0]))/2, tol)
        success = np.mean(abs(np.diag(tags @ (chi.T/2)))**2)
        check(success, np.sum(np.sqrt(mu))**2/4)
        print(f"{tol:.6f}       {m:.9f}   {success:.9f}")


if __name__ == "__main__":
    check(chi@chi.T, 4*np.eye(4))
    check(np.einsum("ij,jab->iab", chi, P), U)
    # Nonorthogonal complex tags on a two-dimensional code.
    rows, cols = np.indices((12, 2))
    trial = (np.cos(rows*(cols+1))+1j*np.sin((rows+1)*(cols+2)))
    frame = np.linalg.qr(trial)[0].reshape(4, 3, 2)
    j = np.arange(4)
    tags = np.stack([np.ones(4), np.exp(1j*j), np.exp(2j*j*j)], axis=1)/np.sqrt(3)
    replay(frame, tags)
    print("complex code and nonorthogonal tags verified")
    examples()
    tradeoff()
