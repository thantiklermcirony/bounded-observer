# When one clock reading certifies an entire quantum memory

Daniel John Murray · Bounded Observer programme · R90 · Local research manuscript

[Overview](../README.md) · [Interactive example](../Demo/index.html) · [Proof in Lean](Recovery.lean) · [Replay](results.txt) · [Precision limit](../Blind/README.md) · [Stable recovery](../Robust/README.md)

## Abstract

Suppose a quantum device preserves the ability to tell which energy was supplied, but could have lost the relative phases between energies. Can we certify recovery of an arbitrary superposition using just one additional binary reading? For a finite ladder of $h+1$ occupied energies, one fixed yes-or-no detector suffices at launch and $\lceil h/2\rceil$ suitable further phases. This refers to **exact probabilities** from calibrated inputs. Fewer phases including launch cannot give the same guarantee. At the binomial clock of [R89](../../R89/Clock/README.md), a counterexample can destroy a perfectly distinguishable pair completely. We give the conditions, a decoder and a sharp example of the consequences of finite precision.

## 1 · The question the observer can ask

Write the known clock inputs as

$$
|\psi_z\rangle=\sum_{k=0}^h\sqrt{b_k}z^k|k\rangle,\qquad
|z|=1,\quad b_k>0,\quad \sum b_k=1,\quad w=\psi_1 .
$$

For time evolution at equally spaced energies, $z=e^{-i\omega t}$ after removing a common phase. Write $a(z)=\langle w|\psi_z\rangle=\sum b_k z^k$. The ideal yes probability for a return to the launch state is $|a(z)|^2$. For $b_k=2^{-h}\binom hk$ this is $\cos^{2h}(\omega t/2)$.

Between input and observation there is a fixed finite quantum channel $\Lambda(X)=\sum_r V_r X V_r^\dagger$ with $\sum_r V_r^\dagger V_r=I$. Any number of inaccessible registers may be traced out. We assume that different energy basis inputs leave **perfectly distinguishable output labels**. Equivalently,

$$
\langle V_r j|V_s k\rangle=0\quad(j\ne k)
$$

for every pair of Kraus indices $r,s$, writing $V_s k$ for $V_s|k\rangle$. Indeed the support of the output on label $k$ is the span of these vectors. This permits dephasing and copying the energy label into an unobserved environment. Distinct mean energies, known classical labels in a separate notebook or a merely approximate label test are insufficient. A separate label measurement is allowed on other trials. It is never inserted into the coherence trial.

Use one fixed effect $0\le E\le I$ on the output. At each $z$ in a finite set $T$ containing 1 require

```math
q(z)=\mathrm{Tr}\, E\Lambda(|\psi_z\rangle\langle\psi_z|)=|a(z)|^2 .
```

These are unconditional probabilities. Loss and rejected runs must be counted. The input family, the label property and the absence of side information are premises. This is not device-independent tomography.

## 2 · Recovery theorem

**If $|T\cup\bar T|>h$, the channel has a deterministic quantum decoder on its entire input space.** The decoder works on any state, even one entangled with an untouched system. Here $\bar T$ denotes entrywise conjugation. The converse is existential. A reversible channel admits a passing effect by decoding and testing $w$. A particular incorrectly installed detector could still fail.

Form matrices $W$ and $X_z$ with columns $V_r w$ and $V_r\psi_z$. Both have squared Hilbert–Schmidt norm one. Define

$$
D_{k,rs}=\langle V_r k|V_s k\rangle,\qquad
C=W^\dagger W=\sum_k b_k D_k .
$$

Each $D_k$ is a positive matrix of trace one. These matrices describe the complementary channel on the energy labels, up to transpose. The matrices need not have full rank.

**Step 1.** At launch $q(1)=1$ forces $(I-E)^{1/2}W=0$ and $E^{1/2}W=W$. At every tested phase,

```math
\|E^{1/2}X_z-a(z)W\|_2^2=q(z)-|a(z)|^2=0.
```

We used $\mathrm{Tr}(W^\dagger X_z)=a(z)$, which follows from trace preservation. The squared norm identity also implies $q(z)\ge|a(z)|^2$ at every untested phase if launch is perfect.

**Step 2.** Multiply by $W^\dagger$ on the left. Orthogonality of output labels removes all cross-energy terms. The result is a matrix polynomial identity at the tested points,

$$
M(z)=W^\dagger X_z-a(z)C
=\sum_{k=0}^h b_k(D_k-C) z^k=0 .
$$

The coefficients are Hermitian, so $M(\bar z)=M(z)^\dagger$. This gives the extra roots without observing the returning clock. Every entry has degree at most $h$. More than $h$ roots force all entries to vanish identically. Thus $D_k=C$ for every $k$.

**Step 3.** The last identity is precisely $V_r^\dagger V_s=C_{rs}I$. A decoder is immediate. On the span of the output vectors use

```math
V_s|k\rangle\longmapsto |k\rangle\otimes\sqrt C\,|s\rangle .
```

All inner products agree by the two proven orthogonality relations. This defines an isometry on the span even when the columns are dependent. Trace out the second factor. For each matrix unit $|k\rangle\langle j|$, the decoded coefficient is $`\mathrm{Tr}\,C=1`$. On the orthogonal complement return any fixed state, after separating that complement by a projection. This is a trace-preserving recovery on the full output.

The final criterion is the established quantum error correction condition. [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034) For the connection between complementary observations and recovery see [Renes](https://arxiv.org/abs/1003.1150). The derivation here addresses the number and location of known clock preparations for this particular binary test. We make no claim of literature priority.

## 3 · Why these phases, and why that many?

Take $z_j=\exp(2\pi i j/(h+1))$ for $0\le j\le\lceil h/2\rceil$. Together with conjugates these cover the full set of $h+1$ roots of unity, including any unpaired real root. For $h=16$, the nine settings are launch and eight points on the outward half of the clock. One may reverse the sign of all phases. Other choices work exactly if the root count holds. Clustering the phases can greatly worsen error sensitivity.

If $|T\cup\bar T|\le h$, choose a nonzero real polynomial $P$ of degree at most $h$ vanishing on this entire set. Scale its real coefficients to write $P(z)=\sum b_k d_k z^k$ with $|d_k|\le1$. We have $\sum b_k d_k=0$ since launch is included. Use two Kraus operators with orthogonal output tags,

```math
V_\pm |k\rangle=\sqrt{(1\pm d_k)/2}\,|k,\pm\rangle .
```

The environment holds a copy of the tag. The output still distinguishes every $k$. Project in each tag onto the corresponding normalized launch vector $\sqrt2 V_\pm w$. The yes probability is

$$
q(z)=\tfrac12|a(z)+P(z)|^2+\tfrac12|a(z)-P(z)|^2=|a(z)|^2+|P(z)|^2 .
$$

The device passes every specified test. Choose two indices $j,k$ with $d_j\ne d_k$. The states $(|j\rangle\pm|k\rangle)/\sqrt2$ start at trace distance one. The output distance is the overlap of two distinct classical binary laws,

$$
\tfrac12\sum_{\sigma=\pm1}\sqrt{(1+\sigma d_j)(1+\sigma d_k)}<1 .
$$

No decoder can increase trace distance. This proves necessity for the guarantee within the stated class.

**Stronger failure for binomial weights.** Take the monic polynomial with roots $T\cup\bar T$, and pad to degree $h$ with additional roots at $-1$. Its constant coefficient is $-1$ because 1 occurs exactly once and all non-real roots come in conjugate pairs. Its leading coefficient is 1. Each coefficient has magnitude at most $\binom hk$ by multiplying unit-modulus roots. Divide the polynomial by $2^h$. The corresponding $d_0=-1$ and $d_h=1$ cause the two endpoint superpositions with opposite relative signs to give **identical output states**. This works for every insufficient set containing launch.

## 4 · What the observer has actually learned

Recoverability means that the information is available before the binary measurement is performed. It does not mean that one answer contains the state or that a destructive measurement can subsequently be undone. A black box that first measures the energy and saves only the result retains all the labels and fails the interference test. A different box can have a noisy output while a recovery operation restores every input.

For a physical reference, the output can include the clock itself and the reference after averaging over a common time shift. The total-energy sector then behaves as an additional record. If that sector reveals which clock energy was supplied, the exact guarantee fails. [The physical implication](../Orbit/README.md) explains why independently supplied clocks and a joint fixed-energy preparation behave differently.

[Lean](Recovery.lean) checks the finite-array argument, from normalized overlaps and label-resolved Gram identities to constant Kraus products. [A second Lean file](../Blind/Blind.lean) checks the unit-root coefficient bound and the precision obstruction. The channel reduction, decoder and physical interpretation are written mathematics. [Numerical and exact algebraic checks](check.py) include eight passing settings, an unseen ninth, and all 289 recovered matrix units of an example. For the consequences of approximate tests see [the sharp error exponents](../Robust/README.md) and [the one-part-per-billion example](../Blind/README.md).
