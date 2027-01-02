# Three quanta keep a sign readable when the origin is unknown

**R591 · Exact ideal readout, a visibility bound and a resource tradeoff**

[Local Aer replay](signs.py) · [Output](signs.txt) · [QASM](read-sign.qasm) · [Field calculation](modes.py) · [Four-mode geometry](Beams.md) · [Lean algebra](Relative.lean)

If two hands move together, their difference can remain readable even after the clock face has been removed. Here the two hands are waves of the same field. Both change phase under a shift of the spacetime origin. A single measurement can read their **relative** sign exactly on the specified states. A separate control shows how to lose it. This is an ideal finite-mode result. The reader still needs access to both pairs of modes.

## The four modes and the code

Take one block of the [beam construction](Beams.md). Its distinct future null covectors $p,q,r,s$ satisfy $p-q=r-s=v$ and the two reference energies equal their corresponding signal energies. Write
$$
 |i,j\rangle=|i,1-i,j,N-j\rangle_{p,q,r,s},\qquad h=i+j .
$$
There is one signal quantum and $N$ reference quanta. The total four-momentum is proportional to $q+Ns+h v$, so a common translation gives the same phase to the whole sector $h$. Set
$$
 |\sigma;h\rangle=(|0,h\rangle+i\sigma|1,h-1\rangle)/\sqrt2,\qquad
 |\Psi_\sigma\rangle=\sum_{h=1}^N (-i)^{h-1}f_h|\sigma;h\rangle
$$
for a sign $\sigma=\pm1$ and nonnegative real $f_h$ with $\sum f_h^2=1$. The signs have identical joint occupation statistics, including energy and momentum. The reference alone has identical reduced density for the two signs, since they differ by a unitary on the signal alone.

In each occupied sector the two sign states are orthogonal. The two projectors summed over sectors therefore read the sign perfectly under **any** unknown common translation, even a mixture of translations. This also works coherently on superpositions, storing the logical sign in a blank register. Reading a superposition entangles it with the register.

For $N=2$ use equal weights. The nonzero coefficients in the order $(0,1),(1,0),(0,2),(1,1)$ are
$$
 (1,\ i\sigma,\ -i,\ \sigma)/2.
$$
Let $J=a_p^\dagger a_q$ and $K=a_r^\dagger a_s$. Then
$$
 \langle J\rangle=\sigma/4,\qquad \langle K\rangle=i/\sqrt2,
 \qquad D=\frac{J^\dagger K-JK^\dagger}{i\sqrt2},
 \qquad D|\Psi_\sigma\rangle=\sigma|\Psi_\sigma\rangle .
$$
Indeed $J^\dagger K$ maps $|1,h-1\rangle$ to $`\sqrt2\,|0,h\rangle`$ for $h=1,2$ and vanishes on the other columns. Thus $D$ is the same Pauli Y in both two-dimensional sectors and zero at the edges. It commutes with the total four-momentum. [Beams](Beams.md) shows how the two transitions separate using the energy and transverse flux of the **compressed** stress in each block. The joint observable uses their product. Compressing a product of physical stresses can give something else.

There are two distinct readouts. Averaging over a full unknown common phase sets $\langle J\rangle=\langle K\rangle=0$ while leaving the sign perfectly readable by $D$. Independently averaging both phases erases all occupation coherences and gives identical density matrices, hence success only $1/2$ with equal priors. More generally a random relative phase with first circular moment $c$ after common phase averaging gives optimal success $(1+|c|)/2$, since the two off-diagonals in each normalized sector differ by magnitude $|c|$. The optimum assumes the argument of $c$ is available for the measurement. A fixed Y readout uses its real part. These are distinct predictions in a controlled dephasing experiment.

## The stress columns survive in prepared coordinates

The entrance states deliberately retain coherence **between** the two sectors as well. In the normalization of Beams, divide the mean normal-ordered stress by $\hbar/(V\epsilon)$. Its value in a prepared phase convention is

```math
 \sum_{k=p,q,r,s} n_k kk/k_0+
 \frac{(\sigma/2) B(p,q)\cos(v\cdot y)-\sqrt2\,B(r,s)\sin(v\cdot y)}
 {\sqrt{p_0q_0}},
 \qquad (n_p,n_q,n_r,n_s)=(1/2,1/2,1,1).
```

Here $B$ is the canonical massless interference tensor. Fixed particle numbers in each pair kill other cross terms. The reference is confined to the sine quadrature and a constant. The signal cosine has half the contrast of the pure one-quantum signal with a known phase. The six coefficients in every direction remain independent. [The field test](modes.txt) calculates the one-body matrices by annihilating the occupied Fock states and compares the resulting field derivatives against this formula at 360 settings.

Take the product over 60 disjoint blocks. **180 quanta suffice** with mean total energy $(777009/2)\hbar/\epsilon$ in the given mode menu. The readout is exact in the model. The comparison design in [Beams](Beams.md) uses separate signal and reference preparations with 1,920 quanta for about 99.9085% conclusive recovery of all signs in its specified collective protocol. The smaller code requires entangling the two mode pairs in each block, and it gives different field amplitudes. Neither construction is a resource bound on arbitrary measurements. The growing-volume cost and the distinction between stress expectation and stress fluctuations still apply.

## A sharp price of retaining both readings

Restrict to pure sign codes with one signal quantum, $N$ reference quanta in the partner pair, identical joint occupation distributions for the two signs, and perfect sign readout after a uniform common phase average. Define signal visibility as $2|\langle J\rangle|$. Then
$$
 2|\langle J\rangle|\ \le\ \cos\frac{\pi}{N+1}.
$$
The edge sectors $h=0,N+1$ are one dimensional. Any common weight there prevents perfect discrimination. In each interior sector of weight $f_h^2$ the two sign vectors must be orthogonal. Since their coordinate magnitudes agree, both amplitudes within the sector have magnitude $f_h/\sqrt2$. Thus $2|\langle J\rangle|\le\sum_{h=1}^{N-1} f_h f_{h+1}$. This is the Rayleigh quotient of the path matrix with off-diagonal entries $1/2$. Its sine eigenvectors give eigenvalues $\cos(k\pi/(N+1))$ for $k=1,\ldots,N$. Our phases align every summand, and $f_h=\sqrt{2/(N+1)}\sin(h\pi/(N+1))$ attains the largest value.

Consequently one reference quantum allows an invariant bit with **zero** signal visibility. Two are the minimum for a perfect invariant bit and simultaneously nonzero one-body signal in this class. They reach visibility $1/2$. This proof does not apply to unequal distributions, a hidden copy, more modes, or an external standard. For $N=0$ perfect invariant discrimination under the stated restrictions is impossible. For $N=1$ through 64 the script independently diagonalizes the path matrices.

## How the four-qubit test works

Encode $i$ on qubit 0 and $j$ on qubits 1 and 2, least significant first. The unused fourth reference value pads the Hilbert space. Add $i$ to the reference modulo four. At $h=1,2$ only, apply the inverse phase gate followed by a Hadamard to $i$, then subtract its new value from the sector label. The decoder preserves $i+j$ on every basis column, including the padding. Copy the computational result to a degenerate meter on qubit 3 **only when qubit 2 is zero**, then apply the inverse decoder. For a decoded one, the reference index is $h-1$, so the guard accepts $h=1,2$ and leaves the top sector and padded slots unchanged. A fixed sign state is restored and the sign remains on the meter.

The first draft copied qubit 0 unconditionally. It passed the 776 code-state checks but incorrectly flipped the meter on the physical edge $|1,2\rangle$ and a padding state. The retained failing control reproduces these four differing columns across both meter inputs. The corrected reader is tested against the full 16 by 16 interaction matrix of [the travelling model](Quantum.md), extended by identity on padding.

[The exported circuit](read-sign.qasm) and its original both pass local, noiseless, level-2 Aer simulation. The check tests full unitaries, sector preservation, the measured observable, and all 776 combinations of version, sign, initial meter and phase setting relative to a common global phase. [Lean](Relative.lean) covers the two-sector eigenvector identities, orthogonality, equal-weight lemma, two-reference visibility bound and a scalar polarization identity.

The circuit verifies the **net** operation. Its elementary gates need not conserve energy individually. An autonomous local interaction implementing the reader with its own clock and driving energy is still required. In particular the invariant sign does not restore the missing oscillatory mean stress after averaging over origins. [The local quantum construction](Quantum.md) addresses the distinct question of how much of a stress jet can be generated in a finite subspace.
