[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Probe.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Make the pointer out of the same matter

[Guide](README.md) · [Combined theorem](../../collection/Inside-Cycles/Cycle.lean#L182) · [Three-carrier algebra](../../collection/Inside-Cycles/Cycle.lean#L106) · [Source identity](../../collection/Inside-Cycles/Cycle.lean#L45) · [Calculation](../../collection/Inside-Cycles/probe.py) · [Results](../../collection/Inside-Cycles/probe.txt)

The usual picture begins with a system and a separate measuring bit. Can we build that bit using just the kinds of parts that we already gave the system? **Three additional pairs suffice in this model.** Two comparisons at the end tell us whether the pointer changed. We can account for every run, including the ones in which the apparatus never responds.

There is a trap here. An apparatus built from the same matter can already contain the answer. We will give the source and the pointer separate dimensions $n,m\ge2$ until the last step. This lets us test the hypothesis that the two are equal.

## 1. A pointer from exchanges

The source consists of [two globally neutral pairs](Boundary.md#3-a-response-forced-by-the-state-constraint), in any neutral state. Let $S$ exchange the like outer modes and let $P,Q$ be the two singlet projectors involving their common opposite partner. The fourth mode is untouched. Define

$$
G=S(P+Q-I).
$$

This is Hermitian since exchange interchanges $P$ and $Q$. On every neutral source vector $G=I/n$. The equality is checked by [InsideCycle.four](../../collection/Inside-Cycles/Cycle.lean#L45), with a harmless reversal of the names of the two charges.

For a pointer take three more carriers, each initially in a singlet with its own conjugate. Label swaps of the three carriers $M=(12)$ and $T=(23)$. Let $\bar M$ be the corresponding swap on the conjugates. Put

$$
F=T-MTM,\quad X=F/\sqrt3,\qquad E=(2I-MT-TM)/3 .
$$

Then $MF=-FM$, $X^2=E$, $E^2=E$ and $XE=EX=X$. These follow by expanding permutations, as checked on every input tensor by [Probe.algebra](../../collection/Inside-Cycles/Cycle.lean#L106). On the range of $E$ the two operators $M,X$ act as anticommuting binary observables. On the rest $X$ vanishes. With only two like labels, the algebra from swaps of those labels is spanned by a single swap and identity and is commutative. Thus three is minimal for a noncommuting pointer **within this one-sided permutation construction**. Exchange encoding itself has precedent in [DiVincenzo et al.](https://arxiv.org/abs/quant-ph/0005116).

The initial three singlets have matrix of amplitudes $I/\sqrt{m^3}$ between the carriers and the conjugates. Their carrier marginal is maximally mixed. Both three-cycles have trace $m$, since only configurations with all labels equal are fixed. Hence the responding fraction is

```math
w_m=\frac{\mathrm{tr}\,E}{m^3}=\frac23(1-1/m^2).
```

[Probe.size](../../collection/Inside-Cycles/Cycle.lean#L131) checks the diagonal sum. At least half of the initial weight responds. Nothing has been postselected.

## 2. A time-independent experiment

During the observation interval, use the single Hamiltonian $H=gG\otimes X$ in units $\hbar=1$. On the neutral source this gives the identity on the source and the following rotation on the pointer carriers, for $\tau=gt$ and $\theta=\tau/n$,

```math
D(\theta)=I+(\cos\theta-1)E-i\sin\theta\,X .
```

Every source vector returns for every stopping time. This holds with an untouched external reference. Both $G$ and $X$ are invariant under their respective frame rotations. The price is the **product interaction**. Expanding it gives terms involving up to three source modes and two pointer modes at once. The construction assumes that this coupling exists. It also uses three initially matched singlets and access to final swap tests. It no longer requires a separate two-level material species or a final source correction.

Measure the commuting signs of $M$ and $\bar M$ at the end. They would certainly agree at time zero. For the evolved matrix of amplitudes $D/\sqrt{m^3}$ the disagreement part is $(D-MDM)/(2\sqrt{m^3})$. It equals $`-i\sin\theta\,X/\sqrt{m^3}`$. Equivalently [Probe.change](../../collection/Inside-Cycles/Cycle.lean#L113) gives each off-diagonal block with respect to the two signs. The squared norm yields

$$
\boxed{a(\tau)=\Pr(M\ne\bar M)=\frac23(1-1/m^2)\sin^2(\tau/n).}
$$

**Shared dimension prediction.** Set $m=n$. At $\tau=\pi/2$ the mismatch probabilities for $n=2,3,4$ are $1/4,\ 4/27,\ 5(2-\sqrt2)/32$. All three use the same operators with the same numerical coefficients. A different duration can alias the frequency. For example $3\pi$ gives zero for three colours.

## 3. Separate the instrument from the source

Use fresh preparations at a duration and twice that duration, with no intervening measurement on the doubled run. Write $a=a(\tau)$ and $b=a(2\tau)$. At $a>0$,

$$
w_m=\frac{4a^2}{4a-b},\qquad
\frac1{m^2}=1-\frac{6a^2}{4a-b}.
$$

This follows from $\sin^2(2\theta)=4\sin^2\theta(1-\sin^2\theta)$. **The double-exposure estimate measures the pointer dimension.** It would work with a source of another dimension or with the generator $I\otimes X$ alone. Calling this a measurement of the source would be circular.

Run a reference exposure with $gI\otimes X$ for the same duration and denote its mismatch by $c=w_m\sin^2\tau$. If the two strengths really match and $0<\tau\le\pi/2$ has been ensured independently, then

$$
n=\frac{\arcsin\sqrt{c/w_m}}{\arcsin\sqrt{a/w_m}}.
$$

Compare this with the independent estimate of $m$ and the [crossed singlet probability](../Inside-Matter/Reader.md) on the source. Outside the unaliased interval there is still a necessary relation $T_n(1-2a/w_m)=1-2c/w_m$ for the Chebyshev polynomial $T_n$. Multiple integers may fit. An independent upper bound on exposure or several settings can be essential.

**Controls.** Replacing $X$ by $M$ makes the signs agree at every time. Setting $G=I$ makes source and reference rates coincide. If one pulse has an unknown angle with random $A=\sin^2\theta$, and in the double run that same random angle is exactly doubled in distribution, the inferred responding fraction becomes $w_m(\mathbb E A)^2/\mathbb E[A^2]\le w_m$. The equality needs constant $A$ when the denominator is positive. Independent noise during the two halves gives a different formula. Small nonzero $a$ makes the inversion fragile. Fit probabilities jointly with their uncertainties before interpreting apparent integer values.

## 4. How many parts must one interaction touch?

**Conditional minimum.** The five-mode support in section 2 is sharp for the following question. Keep the instrument dimension $m$ fixed. Can a Hamiltonian make the instrument's state depend on the source dimension $n$ while leaving every neutral source wave intact at *every instant*? Count the maximum number of elementary matter factors on which any one summand acts. The total apparatus can contain more parts.

Use two neutral source pairs in one frame and a separately neutral instrument in an independent frame. Allow Hermitian sums of products of invariant operators on the two sides. Both frames act on their own carriers and conjugates as above. On a pair use the fixed basis consisting of identity and like swap, or identity and **normalized** unlike singlet projector. Require the coefficients of cross interactions in these units, and the bare instrument Hamiltonian, to be independent of the unknown source dimension. The same initial pure instrument is used across possible sources. An instrument can include other spectator labels with no frame action, but this support count assumes there is no separate neutral control degree of freedom available for coupling. Each active elementary factor is a carrier or a conjugate.

**Proof.** A one-factor invariant is scalar because the fundamental representation and its conjugate are irreducible. A nontrivial product coupling therefore uses at least two factors on each side. If support is at most four the only possible split is two and two, apart from terms acting on one side. Absorb all scalar identities into the one-sided terms, with the same dimension-independent calibration for instrument terms. The two-factor commutants are the ones in [Balance](Balance.md#2-solve-for-the-generator).

The neutral source space has dimension two. Its two perfect matchings span it with overlap $1/n$ by direct contraction, and the dimension follows from the symmetric and alternating decomposition on the two carriers. On this space every like swap has trace zero since it interchanges the matchings. Every unlike singlet projector has trace one since fixing one singlet forces the single remaining pair to be a singlet. So the normalized partial trace of the Hamiltonian over the neutral source is

$
\frac12\operatorname{Tr}_{\rm source} H_n = B_m + c_n I.
$

Here $B_m$ is independent of $n$ and the scalar $c_n$ comes from the source alone. If the evolution preserves every source wave, including its coherence with a spectator, linearity on superpositions requires $U_n(t)(f\otimes\phi_0)=f\otimes\phi_n(t)$ with a common instrument vector, absorbing any common phase. Differentiate this identity for each vector of an orthonormal source basis, take its source component and average. The result is $i\dot\phi_n=(B_m+c_n I)\phi_n$. The instrument density matrix is independent of $n$. The argument also allows a common time-dependent schedule with the same restrictions. Unobserved source phases have no effect.

The fifth factor supplies exactly what the trace argument lacked. The three-factor source operator $G$ has normalized trace $1/n$ and acts as a scalar on the source. Coupling it to a two-factor pointer term yields the response above. For example [InsideCycle.direct](../../collection/Inside-Cycles/Cycle.lean#L156) proves on the original placement $U$ that

$
(i_0 I+aP+bQ+cS+dSK)U=hU
\quad\Longleftrightarrow\quad
h=i_0+a+d/n,\qquad c+b/n=0 .
$

At $d=0$ the response coefficient is independent of $n$. At $d=1$ with all other coefficients zero it is $1/n$. This is the direct action on a fixed placement. The more general support bound uses the preceding partial-trace proof on paper.

**Ways around the bound.** The controlled decoder in [Signed](Signed.md) allows a temporary change of the source. Restoration only at a final time is a weaker requirement. A shared frame can admit a nontrivial interaction between a single mode of each side. A neutral bit supplied independently changes the support count. Allowing explicitly size-dependent coefficients, even by changing the normalization of the elementary pair operators, can encode the answer in the instrument. Finally, if $m$ is guaranteed to equal $n$, one can simply measure the instrument. None of those cases tests the independent source question above.

## 5. A smaller instrument with a different readout

Two matched pointer pairs suffice if the final question may be an unlike singlet test. Let $M$ swap the two like pointer carriers, use $gG\otimes M$ and write $u$ for the initial pointer matching, $v=Mu$ for the other. Evolving gives $`\cos\theta\,u-i\sin\theta\,v`$. The original-bond test has probability one on $u$ and $1/m^2$ on $v$. Its failure probability is therefore

$
a_2(\tau)=(1-1/m^2)\sin^2(\tau/n).
$

Section 3 works again with $w_m=1-1/m^2$. Both designs attain the five-factor bound. This one uses four pairs in all and reads across the two sides of the instrument. A single balanced pointer pair in its own neutral sector has just one state and cannot store a distinguishable result while staying in that sector. The three-pair version makes both readout signs like swaps. Neither minimum covers arbitrary encodings of matter.

## 6. What this closes

The [calculation](../../collection/Inside-Cycles/probe.py) constructs the source on all four factors, checks the full neutral basis, exponentiates the apparatus in each occupied source energy block and computes the two mismatch probabilities by projection. It checks the calibration, the inactive states, a commuting control and a drifting angle for $n=m=2$ through 5. It also tests all 16 separate choices of source and pointer dimensions in that range using the reduced signal, for both instruments. It checks all six normalized pair traces on the source for each of the four dimensions. At $n=2,m=3$ and $\tau=1.13$, the doubled run gives $b=0.48471787$ and the reference gives the same number, while $a=0.16987858$. The two inversions return 2 and 3 separately. The Lean theorem includes the source scalar and the permutation and amplitude identities. The product Hamiltonian, exponential interpretation, probability conversion, exposure calibration and feasibility remain paper steps or assumptions.

This supplies a material carrier for an internal record. A persistent observer still needs a means of starting and stopping, reading the two signs, preserving the record and preparing another instrument. A frequency measured against a reference can test whether apparatus and sample share one internal dimension. Nothing here forces a given world to provide the coupling or to select a particular dimension.
