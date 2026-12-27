# A clock that keeps a copy

Daniel John Murray · Bounded Observer · R293 · 27 December 2026 UTC

[Guide](README.md) · [Counting the tape](Tape.md) · [Comparing explanations](Echo.md) · [Clock](room.py) · [Marker](tag.py)

A clock can show its starting time again while every record inside it has changed. What happens when the clock has to run the experiment backwards as well? We will count the source, two readings, a final yes or no, and the extra device that can remember that answer. The construction uses a single static generator. Its energy range can be minimized exactly.

## 1. The reversible experiment

The [two-reading construction](tape.py) uses a 28-dimensional private register and two two-level signals. One fixed tick with two clock positions acts on $2\cdot28\cdot4=224$ dimensions. It returns the clock after two ticks and leaves the two-reading history available. Taking the tick again need not preserve it.

Put the source and test inside as well. For each of the 196 distinct product rays $v_j$ from the [finite panel](Tape.md), a separate program $j$ prepares $v_j$ from a blank pair. A test on any returned pair flips a lamp bit on the subspace $|v_j\rangle\langle v_j|$. The program is unchanged. Fixed programs are tested separately. Coherent superpositions across programs can change a signal's rank against the rest of the room.

The program count has a converse for an exact universal tester on arbitrary returned inputs. For different rays $v_i,v_j$, choose a unit vector orthogonal to $v_j$ with nonzero overlap with $v_i$. Feeding that vector to program $j$ and $v_i$ to program $i$ gives opposite certain answers. Their outputs are orthogonal. Unitarity then forces orthogonal pure programs. This argument would not price a test required to work only on specially prepared inputs.

There are now $196\cdot28\cdot4\cdot2=43{,}904$ dimensions per clock position. Let $A$ prepare and perform the first reading. Let $B$ perform the second and write the lamp. Readings are implemented coherently, with orthogonal records available. Nothing else sees them during reversal. Two positions suffice for a forward calculation. Use four for a full reversal, with successive gates

$$
 A,\quad B,\quad B^\dagger,\quad A^\dagger .
$$

This takes 175,616 dimensions. At the halfway point the pass probability is $p=4/9$ on each test and the 28 labels encode the correct conditional maps. At the end every register is restored. [The replay](room.txt) checks all 5,488 labeled branches. Reversal uses both returned signals again. A reset protocol denied access to the signals has different constraints.

## 2. When something remembers

Include a blank two-level marker, bringing the dimension to 351,232. Immediately before reversing, a unitary $M$ leaves each lamp eigenstate $b$ and all other registers intact and sends the marker blank to a unit vector $w_b$. The third gate is now $B^\dagger M$. The marker receives no further operation that lap. Write

$$
 z=\langle w_0,w_1\rangle,\qquad d=\sqrt{1-|z|^2}.
$$

Here $d$ is the trace distance of the two pure marker states, equal to the best difference of yes probabilities on those states. Diagonalizing their difference of projectors on their span gives eigenvalues $\pm d$. To test memory independently, use calibrated lamp eigenstates.

Projecting the returned room, except the marker, onto its initial state gives marker amplitude $(1-p)w_0+p w_1$. Indeed each lamp branch contributes its own probability after applying the inverse and taking the overlap. Thus the probability $R$ of that reset satisfies

```math
 R=\frac{41+40\mathrm{Re}\,z}{81},\qquad
 \left(\frac{81R-41}{40}\right)^2+d^2+(\mathrm{Im}\,z)^2=1 .
```

The clock position itself returns with certainty. For this inverse a perfect copy gives $R=41/81$. Real nonnegative $z$ maximizes reset at fixed $d$. A phase alone can mimic a perfect record on the reset test. At $z=i$ both marker rays coincide and $R=41/81$. At $z=-1$ the same ray gives $R=1/81$.

This tradeoff concerns the specified inverse. A different device, access to the copy during reversal, uncontrolled dephasing or an actual mid-run readout can change it. Compare the general distinction between path information and interference in [Englert's analysis](https://doi.org/10.1103/PhysRevLett.77.2154).

## 3. The spectral cost of one lap

There are $N\ge4$ equally spaced clock positions in cyclic order, $N$ even. Equal spacing refers to time $T$ per tick. Each position has the same finite internal dimension, with no other sectors outside the clock. A single time-independent Hermitian $H$ advances **every** state by the specified unitary gate on each link, in time $T$. Its only spatial restriction in this ordering is a zero block between opposite positions. At four positions that leaves on-site and nearest-neighbor blocks. There is no assumed metric in physical space. Couplings within each permitted block are unrestricted.

Write $B_H=\lambda_{\max}(H)-\lambda_{\min}(H)$, $\Gamma=B_H T/\hbar$, and let $a$ be the length in radians of the shortest closed circular arc containing the eigenvalues of the one-lap product. A single eigenvalue gives $a=0$.

**Width theorem.** A generator exists exactly when each distinct eigenvalue of the lap has even multiplicity. In that case the attained minimum is

$$
 \boxed{N\Gamma_{\min}=2\pi(N+2)+a}.
$$

This extends the plain-shift result of R291 to the width of an arbitrary lap under this range restriction. It does not cover stronger range restrictions when $N>4$.

### Lower bound

Let $W$ be the tick. Since $H$ commutes with $W^N$, split into sectors for each lap eigenvalue $e^{-i\phi}$. Transport an initial eigenbasis around the clock, absorbing the common phase $e^{-i\phi/N}$ uniformly. This is a block-diagonal change of basis by position. It preserves every forbidden coupling. In this sector the tick is that scalar times a shift with unchanged internal label.

In turns per tick, $HT/(2\pi\hbar)$ commutes with the shift and has Fourier blocks

```math
 E_j=\frac{j+\phi/(2\pi)}N I+D_j,\qquad 0\le j<N .
```

Each Hermitian $D_j$ has integer spectrum by exponentiation. The opposite block vanishes exactly when $\sum_j(-1)^j E_j=0$. Since $\sum_j(-1)^j j=-N/2$, we get

$$
 \sum_j(-1)^jD_j=I/2 .
$$

Taking traces forces even multiplicity. At least three $D_j$ are nonscalar. With at most two, move the integer scalar terms to the right. The remaining two signed matrices would sum to a half-integer scalar, so would commute and have integer sums on joint eigenvectors. The cases of one or zero are included by using zero terms.

Each nonscalar block spans at least a turn. The minima of three such blocks are distinct modulo one and separated on the line by at least $1/N$. Each sector therefore spans at least $1+2/N$ turns. If the overall lowest level in radians per tick is $l$, every sector minimum lies between $l$ and $l+\Gamma-2\pi(1+2/N)$. Multiplying all those minima by $N$ gives representatives of **all** lap phases modulo $2\pi$. The interval containing them must have length at least $a$.

### Construction

Lift all phases into one shortest arc. For each pair of internal levels in a sector, let $P_0,P_1,P_2$ project onto real unit vectors at angles $0,2\pi/3,4\pi/3$. They sum to $3I/2$. Set

$$
 D_0=P_0,\quad D_1=I-P_2,\quad D_2=P_1,\quad D_j=0\ (j\ge3).
$$

The alternating sum is $I/2$. With the common phase offset removed, the smallest and largest levels are 0 and $1+2/N$ turns. Add the offsets and undo the position-wise changes of basis. This achieves the theorem, including every prescribed gate. If unrestricted internal enlargement is allowed, one spare two-level register doubles every multiplicity.

## 4. The copy and the width have a common optimum

In our four-step experiment the lap product is conjugate to $M$. For a fixed complex overlap $z$,

```math
 \boxed{\Gamma_{\min}=3\pi+\tfrac14\arccos(\mathrm{Re}\,z)
 =3\pi+\tfrac14\arccos((81R-41)/40)} .
```

For fixed distinguishability alone the minimum is $3\pi+\tfrac14\arcsin d$. These are optimizations over the copying unitary and static generator. A particular implementation could have a wider spectrum or inadmissible multiplicities.

For the lower bound, if the arc length $a\le\pi$, center the arc by a single common phase. The real part of the overlap of any unit input with its image is at least $\cos(a/2)$ by spectral averaging. Apply this separately to the two definite lamps and a blank marker. Treat the complex marker space as a real unit sphere using the real part of the inner product. The two phase-adjusted marker vectors are each within angle $a/2$ of the blank. The triangle inequality gives $`\arccos(\mathrm{Re}\,z)\le a`$. For larger arcs the inequality is automatic.

For equality set $`\alpha=\arccos(\mathrm{Re}\,z)`$. With blank $b=(1,0)^T$, choose a real Hermitian involution

```math
 S=\begin{pmatrix}u&\sqrt{1-u^2}\\ \sqrt{1-u^2}&-u\end{pmatrix},\quad
 u=\mathrm{Im}\,z/\sin\alpha .
```

At $\alpha=0,\pi$ take $u=0$. The two marker gates $e^{\mp i\alpha S/2}$ give overlap $z$. The lap has the required arc and even multiplicities. For a perfect copy the minimum width per tick increases from $3\pi$ to $25\pi/8$, a relative increase of $1/24$ at the same tick time. This measures a spectral range. Neither thermal work nor energy dissipated per bit was calculated.

[The implementation](tag.py) takes the position just after the lamp as position zero. Put $L=M^{1/4}$ using these signed angles. Starting with the shift carrying $L$ on every link, conjugate by the position blocks

$$
 I,\qquad B^\dagger L^3,\qquad A^\dagger B^\dagger L^2,\qquad B^\dagger L .
$$

The links become $B^\dagger M,A^\dagger,A,B$ in that order. The two-level factor for the three real projectors is record parity. It commutes with the marker operation before conjugation. Only a 32-dimensional matrix needs exponentiating. The program verifies the full action by applying the basis changes, including on complex superpositions, and then checking each program's reset. The [six cases](tag.txt) include the phase-only control.

## 5. What an experiment could reject

Prepare the same fixed program independently 200 times. Calibrate the pass probability $4/9$, the inverse and marker orthogonality independently. On the main runs test the complete reset projector on everything except the retained marker, without ever reading the midway lamp. Under the exact model the number of resets is binomial with success probability $41/81$. At least **119** resets is a one-sided rejection at 1%. The exact tail is about 0.0071734, versus 0.0105588 at 118. [The code](tag.py) sums rational binomial terms.

This cutoff assumes exact calibrations and a preselected test. If $p$ or marker distinguishability is uncertain, maximize $(1-p)^2+p^2+2p(1-p)\sqrt{1-d^2}$ over an independent confidence set first and account for its error probability. Failures of the reset detector and drift also need control. No such experiment has been performed. A failure challenges the combined apparatus model. Passing does not identify the underlying generator, its locality or the truth of a universal theory.

For related work on optimizing implementations of measurements see [Time-Energy Costs of Quantum Measurements](https://arxiv.org/abs/1402.5025). The all-state cyclic clock and its absent opposite block are explicit extra constraints here. No priority claim is made.
