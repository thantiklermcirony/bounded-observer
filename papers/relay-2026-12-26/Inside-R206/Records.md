# How many particles does it take to leave a record?

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [Interactive test](index.html) · [Field theories](Models.md) · [Local operations](Local.md) · [Checks](Checks.md)

One particle passes through blank readers. Can the collision itself write a bit into every reader while preserving the source? Would that determine the interaction?

## 1 · The experiment

Use one space and one time dimension, with light speed and reduced Planck constant one. A particle has energy and momentum $m(\cosh u,\sinh u)$ and velocity $\tanh u$. Rapidity differences are invariant under a common boost. Use two internal labels $0,1$ of the same mass. For separation $r=|u-v|$, each pair multiplies the ordered wave function by a phase, $d(r)$ for equal labels and $c(r)$ for unequal ones. The smooth phases in [these models](Models.md) obey $d(0)=c(0)=-1$ and

```math
 c(r)/d(r)=\exp(i t_a(r)),\qquad t_a(r)=2\arctan(\sinh r/a),\quad 0<a\le1 .
```

The common phase contains a second parameter $b$.

* A single source particle carries an equally likely classical bit in its label. Its incoming wave packet is independent of the bit. The source and all other incoming systems are in a product state across that cut.
* Source and readers occupy disjoint rapidity intervals in $[0,R]$, $R>0$. Each reader has exactly $k\ge1$ particles. Coherent combinations of the internal labels are allowed. The converse permits initially correlated readers with auxiliary memory independent of the bit.
* Scattering is one pass, with no additional operation between preparation and readout. Each reader answers from its own outgoing subsystem, excluding the source. No comparison of answers before decoding is allowed.
* The construction uses independent readers. The [local realization](Local.md) approximates preparation and readout in bounded regions with full local field access. The converse concerns the assigned asymptotic subsystems. It does not bound arbitrary measurements of intervening field regions.

This is a test of one function of an observer. It does not model an autonomous controller or spontaneous formation of the apparatus.

## 2 · Sharp threshold

For any fixed finite number $N$ of readers, the infimum of the largest individual equal-prior error is

```math
 p_*(a,R,k)=\frac{1-\sin(\min\{k\,t_a(R),\pi/2\})}{2}.
```

Arbitrarily accurate agreement of **all** answers with the source, for each bit, is possible precisely when

```math
 \boxed{R\ge R_*(a,k)=\mathrm{arsinh}\!\left(a\tan\frac{\pi}{4k}\right)} .
```

Equality is a limit of increasingly narrow, disjoint packets. For $k=1$ the relative speed at threshold is $a/\sqrt{1+a^2}$. For $a=1$ this is about $0.7071$ in light-speed units. With two particles per reader the speed threshold falls to about $0.3827$. The price includes preparing two particles coherently and resolving many close velocities.

### Necessity

Condition on the incoming source rapidity $x$. Tracing out the source mixes over $x$ with the same distribution under both bits. Interactions among readers are common to the two experiments and commute with the source phases. Apply them first, leaving a bit-independent reduced state at the chosen reader. Conditional phase factors on other readers can then be discarded by partial trace. This argument covers initial correlations between readers.

Compare the two phase operations on this reader. Their relative unitary is diagonal. On a configuration with rapidities $y_j$ and labels $l_j$ its multiplier, up to reversing all signs, is

$$
 \exp\left(i\sum_{j=1}^k(-1)^{l_j}t_a(|x-y_j|)\right).
$$

Below threshold every such angle is in $[-k t_a(R),k t_a(R)]$, within the right half circle. For any purification of the initial reader state, the two conditional output vectors therefore have overlap with real part at least $\cos(k t_a(R))$.

For unit vectors of overlap $z$ the largest possible difference of probabilities for any binary effect is $\sqrt{1-|z|^2}$. Diagonalize the difference of the two rank-one projectors on their span. The trace vanishes and the trace of the square is $2(1-|z|^2)$, giving the two opposite eigenvalues, or zero for coincident rays. The optimal effect selects the positive spectrum. Restricting to the reader cannot increase the difference, and mixing over $x$ cannot increase a uniform bound. Thus the difference is at most $\sin(k t_a(R))$. Equal-prior success is at most one half plus half that difference. Above threshold the zero lower bound on error is automatic.

The resource here is a finite arc of relative phases. A common phase cannot increase that arc. [Arc.lean](Arc.lean) checks the finite sum, overlap and decision inequalities. The spectral integration and purification steps are on paper.

### Sufficiency

Put $`r_0=\min(R,R_*)`$. Take the source close to $r_0$ and all the readers near zero. In each reader put one particle in each of $k$ disjoint subintervals of rapidity. Assign the same momentum profiles in both terms of the blank state

$$
 |+\rangle=(|0\rangle^{\otimes k}+|1\rangle^{\otimes k})/\sqrt2 .
$$

The ordering of disjoint supports identifies the tensor slots even for identical bosons. Symmetrize normally in Fock space. Group the $k$ subintervals for each reader within one connected interval disjoint from all the others. Each blank is independent of the source and every other reader. For $k>1$ the particles **inside** a reader are initially entangled.

At the limiting rapidities every reader-reader factor, including within a reader, equals $-1$ regardless of labels. These factors give a single overall sign. The source label remains fixed. Up to overall phases the reader states for bit 0 and bit 1 are respectively

```math
 (|0^k\rangle+e^{i\theta}|1^k\rangle)/\sqrt2,\qquad
 (|0^k\rangle+e^{-i\theta}|1^k\rangle)/\sqrt2,\qquad
 \theta=k\,t_a(r_0)\le\pi/2 .
```

The global target is their product over readers, tensored with the original source. Measure in the basis $(|0^k\rangle\pm i|1^k\rangle)/\sqrt2$ of the two alternatives. Decode the plus sign as 0. Each conditional probability of a correct answer is $(1+\sin\theta)/2$, which attains the converse in the limit. When $\theta=\pi/2$ the records are orthogonal. For a source in superposition this process gives entanglement with the records, never independent copies of an unknown qubit.

## 3 · Finite packets and simultaneous success

There is no need for any two actual rapidities to coincide. Choose $`0<h<r_0/3`$. Put the $M=Nk$ disjoint reader packets inside $(0,h)$ and the source inside $(r_0-h,r_0)$. A Lipschitz bound for both phase functions on $[0,R]$ is $L=2/a+4/b$ for the [specified family](Models.md). Every pair factor differs from its target by at most $2Lh$. Telescoping the $\binom{M+1}{2}$ unit factors, the outgoing wave function differs from the ideal product in vector norm by at most

$$
 \Delta=M(M+1)Lh .
$$

The pointwise estimate holds for every combination of occupied labels. Integrating its square against the normalized input proves the norm statement. It controls the source packet as well as all readers. Each measurement error can change by at most $\Delta$, by the pure-state discrimination bound. At threshold or above, the **joint** probability of any incorrect bit including the source is at most $\Delta^2$ for ideal packet readouts. Apply the square root of the failure effect to the vector difference. The ideal target has zero failure. No independence of errors was used.

For actual finite preparations and bounded local readouts let the incoming state error in norm be at most $\eta$ and the chosen local effects have total failure at most $\rho$ on the ideal target. Then the failure probability is at most $(\sqrt\rho+\eta+\Delta)^2$ by [Local §6](Local.md). For any finite $N$ and target error $\epsilon>0$, make each of the three contributions at most $\sqrt\epsilon/3$, first choosing $h$ and then finite preparation and readout regions. The regions for different readers can be mutually spacelike. For the specified ideal asymptotic input, diagonal scattering preserves the source label and the distribution of individual momenta exactly. A finite preparation error permits leakage out of the intended particle sector and gives only approximate preservation.

## 4 · What the energy count means

With a ceiling $R$ on rapidities in this frame, the smallest fixed number of particles per reader permitting arbitrarily reliable records is

$$
 k_{\min}=\left\lceil\frac{\pi}{4\arctan(\sinh R/a)}\right\rceil .
$$

If readers may have different fixed counts, every one needs at least this many in any sequence with maximum marginal error tending to zero, eventually. Otherwise a smaller count incurs the strictly positive bound of §2. Every particle costs at least its rest energy $m$. The construction approaches that lower bound per reader particle because their rapidities approach zero. The one source costs at most $m\cosh R$. Thus for $N\to\infty$ and vanishing joint error, the infimum asymptotic energy in the incoming particles **per reader** is $m k_{\min}$ in this frame.

This is total particle energy including rest mass in this designated fixed-count task. It excludes the cost of timing, preparation, readout, operation and reset. Narrowing the packets increases the space and time needed for separation. The result gives no finite density of permanent records at fixed time. [The scalar alternative](Pairs.md) shows how changing the accessible degrees of freedom changes the resource law.

## 5 · The selection result

At one particle per reader the critical relative rapidity determines $`a=\sinh R_*`$ in this family. The entire curve, including every subthreshold error, leaves $b$ undetermined. In fact [the stronger ambiguity](Models.md) persists for arbitrary measurements of outgoing internal labels after discarding momentum coherences. An additional phase comparison recovers $b$. This separates three questions. Can nature produce a record? How expensive is the record in moving particles? Which interaction occurred? The answers have different information content.
