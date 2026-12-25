# Does equilibrium select the interaction sign?

**R166 · Orientation of energy from the populations that normalization discards**

[Overview](README.md) · [Signed exchange identities](Source.md) · [Lean scalar results](Orientation.lean) · [Example](passive.py) · [Results](passive.txt)

**A source can settle a sign ambiguity that survives every uniform return.** On a known spin register with the two profiles of R165, the ordinary source and the virtually balanced version of the same source can play different roles. The balanced one identifies a short list of candidate dynamics. Comparing against the original source measures which levels actually carry the weight. If every ambiguous group has a nonuniform marginal, the remaining freedom is at most one simultaneous reversal. A single directed energy inequality then suffices to select the drift up to energy zero. A positive-temperature Gibbs source suffices without specifying its temperature.

The energy inequality is a physical input. The experiment cannot supply that orientation from an entirely uncharacterized source. We give an exact obstruction and a finite two-spin experiment.

## 1. Assumptions and result

Fix the labelled finite spin register, calibrated axes and additive controls

$$
K,\qquad K+F,\qquad K+R,\qquad
F=\sum_{j=1}^n X_j,\quad R=\sum_{j=1}^n j Z_j.
$$

The time-independent Hermitian drift $K$ is unknown. Compare a history $U$ of total duration $T$ with the baseline arm at the same time. Use the relative word $W=e^{iTK}U$. Assume the controls, time access and independent source $\rho$ and Lüders exchange resources required in [Source](Source.md). For the general theorem histories are known as ideal functions. Retain the unmodified source for the population test.

Use the [R165 identification result](Prior.md) as a stated premise. For completeness the exact input we need is as follows. Expand the traceless drift in nonidentity Pauli strings. Join sites that occur in the same nonzero term and let $C$ run through connected components. Distinct groups have factorized propagators. Uniform returns $|\tau(W)|^2$ leave precisely one independent sign for **all even-support coefficients together** in each group containing any such term. Odd terms stay fixed. Writing $K_C$ for the traceless drift on that group, its alternative is

```math
K_C^\#=-J_C K_C J_C^{-1},
```

where $J_C$ is complex conjugation followed by $Y$ at every site of $C$. This sends each Pauli to its negative and reverses $i$. It leaves the field additions unchanged as Hamiltonian additions. Relative words transform as $`W_C^\#=J_C W_C J_C^{-1}`$. This equivalence acts on separate propagator factors. We never apply a partial antiunitary to an entangled state.

**Selection theorem.** Call components containing an even term active. Suppose every active marginal $\rho_C$ differs from the uniform state. The three comparisons in Section 3 leave at most the simultaneous reversal of all active groups. If every admissible model obeys

$$
\sum_{C\ \mathrm{active}}\mathrm{Tr}(\rho_C K_C)<0,
$$

the drift is fixed up to a scalar, conditional on the R165 premise. The source need not factor across groups or have full rank. With no active groups there is no sign question.

A sufficient condition is that each active marginal is passive and nonuniform. Here passivity means no unitary cycle lowers mean energy. In a common eigenbasis of a passive state and the Hamiltonian the populations decrease weakly with increasing energy. Commutation follows by differentiating the energy under arbitrary unitary variations at the minimum. Exchanging any two populations gives the ordering. For dimension $d$, energies $E_i$ and probabilities $a_i$,

```math
\sum_i a_i E_i-\frac1d\sum_i E_i
=\frac1d\sum_{i<j}(a_i-a_j)(E_i-E_j)<0
```

when both lists are nonconstant and oppositely ordered. Degeneracies leave at least one unequal-population pair with unequal energies. For a global Gibbs state at strictly positive finite inverse temperature, the factorized Hamiltonian gives such a Gibbs marginal on each active component. For background see [Koukoulekidis et al.](https://arxiv.org/abs/1912.07968).

## 2. Isolating a group with the two existing controls

We use limits of legal schedules. No time or pulse-count bound is claimed. Consider the closure of all **pairs** of laboratory and baseline propagators. Positive times suffice to include inverses in the closure, since positive integer powers of a finite unitary return arbitrarily close to identity by compactness, applied to the pair together. The product and commutator formulas for matrix exponentials then give exponentials of real linear combinations and brackets. Subtracting the baseline generator gives $(iF,0)$ and $(iR,0)$ up to sign. Repeated even brackets with $iR$ weight the $X_j$ by successive powers of $j^2$ times nonzero common constants. The distinct weights give individual $X_j$ by Vandermonde inversion, and commutators yield all single-site axes on the first arm alone.

These local controls already imply that the smallest common invariant space of the available settings containing any nonzero source is the full register. Indeed it is invariant for their differences and brackets, hence under all one-site matrices and their products. Thus the uniform source in [Source](Source.md) is available in the ideal experiment even if the original input is pure.

Conjugate the simultaneous drift by first-arm Pauli products. Each Pauli string has a distinct sign character under these conjugations. Averaging with a nontrivial character isolates its term on that arm alone and cancels the other arm. This follows by pairing opposite signs for every mismatched character. Local rotations now supply arbitrary Pauli axes on each available support.

For clarity, the support argument for universality is included here. The even-interaction criterion has precedent in [Bremner et al.](https://arxiv.org/abs/quant-ph/0307148).

* On an available support take two strings differing on an odd subset. Their commutator gives a string on that subset, since matching factors cancel and an odd number of mismatches makes the strings anticommute.
* From any even support obtain a pair on any chosen two sites. Use the odd subset omitting the first chosen site and commute its string with the original string, differing on just the second chosen site in the overlap.
* A touching odd support with new sites can be joined using an existing pair with one endpoint in that support. If the other endpoint is outside, one mismatch gives their even union. If both are inside, match the second and mismatch the first to get the odd support with the second endpoint removed. Either way the even support joins every new site to the existing connected graph of pairs.
* Along two adjacent pairs a mismatch gives a triple. Commuting that triple with the first pair, matching the common site and mismatching the outer one, gives the missing pair. Thus all pairs occur throughout the component. Repeatedly adjoining a new site by a mismatching pair gives every larger support.

The first-arm algebra therefore contains the full special unitary algebra on each active group separately. Each corresponding relative unitary, and any product of them, is a limit of schedules. Overall phases never matter. When comparing two candidate drifts, schedule by schedule the mirror rule of Section 1 tells us exactly which relative words occur in the alternative. Thus we may use those limits to test equivalence without assuming the unknown sign in the experiment.

## 3. Keeping three readings from the same apparatus

Let $z=\tau(W)$ and $w=\mathrm{Tr}(\rho W)$. Compare two balanced inputs, two ordinary inputs, and one of each. Section 2 of [Source](Source.md) gives

$$
p=|z|^2,\qquad f=|w|^2,\qquad h=\mathrm{Re}(w\bar z).
$$

First isolate any active group of dimension $d\ge4$. A reflection $W=I-2P$ on that group, for a rank-one projection $P$, gives

```math
h=(1-2/d)(1-2\mathrm{Tr}\,\rho_C P).
```

Multiply by a scalar to make determinant one if needed. The formula is injective in the population. Thus an unflipped rival has the same marginal and a flipped one has marginal $J_C\rho_C J_C^{-1}$, by testing all rank-one projections. In particular the mean energy on that component reverses with the sign choice. This also proves selection component by component if a strict negative mean is known individually. A finite set of projectors spans the Hermitian matrices, for instance the basis projections and the real and imaginary pair superpositions.

### Why the signs must reverse together

One scalar from all three readings cancels correlations that could otherwise complicate the inference.

$$
pf-h^2=\big[\mathrm{Im}(w\bar z)\big]^2 .
$$

For a traceless Hermitian $A$ on one active component and $W=e^{itA}$, divide by $t^2$ and take $t\to0$. The limit is $`(\mathrm{Tr}\,\rho_C A)^2`$ because $z'(0)=0$. For two distinct active components take $W=e^{itA}\otimes e^{itB}$ with identity elsewhere. The limit is $(a+b)^2$ for $`a=\mathrm{Tr}\,\rho_C A`$ and $`b=\mathrm{Tr}\,\rho_{C'}B`$. This uses only first derivatives inside the square. Arbitrary initial correlations are allowed.

Each nonuniform marginal admits a traceless $A$ with $a\ne0$. In the mirrored experiment $e^{itA}$ becomes $e^{-itJ_C A J_C^{-1}}$, so the matched marginal gives $-a$. Reversing only one group would require $(a+b)^2=(a-b)^2$, impossible for $ab\ne0$. All active choices therefore agree up to one global reversal. That reversal negates the sum in Section 1, so the directed inequality excludes it. This proves the theorem.

The argument also explains a simpler diagnostic when two suitable levels have been isolated. For populations $a>b$ with $a+b<1$, the raw return for reflecting the less occupied level exceeds that for reflecting the more occupied level by $4(a-b)(1-a-b)$. If each squared return has error at most $e$, a gap above $2e$ suffices. [Orientation.lean](Orientation.lean) checks these scalar steps and the examples' arithmetic. The control and population arguments are written proofs.

### Why an orientation condition is needed

Simultaneously conjugate the initial state, all measurement projectors and all unitaries by the spin antiunitary on the whole register, acting on each copy in matching bases. The exchange projectors are invariant. The two control profiles retain their Hamiltonian form, while the drift is mirrored. Every joint probability remains real and unchanged. Conditioning future controls on prior signs preserves equality branch by branch. This also applies to the signed processing in [Source](Source.md). A positive-temperature Gibbs preparation goes to a population-inverted preparation for the reflected Hamiltonian. A directional condition on the source therefore supplies information outside these words. A maximally mixed source supplies no such information and loses every group sign independently.

## 4. Two spins and a precomputable test

Use units in which the field coefficients are as above. Take $`K_\pm=\pm g\, Z\otimes Z`$ with $g>0$. Prepare two independent copies equilibrated with the baseline at inverse temperature $\beta>0$, then isolate them. The source is $\rho_\pm=(I\mp t Z\otimes Z)/4$ with $t=\tanh(\beta g)$. For a chosen common history let $a,b$ be half the traces of the two diagonal blocks of $W_+$ on parity $+1,-1$. The mirror preserves parity, so

$$
f_\pm=\left|\frac{(1\mp t)a+(1\pm t)b}{2}\right|^2,\qquad
f_+-f_-=t(|b|^2-|a|^2).
$$

Every block is a compression of a unitary. The contrast for this comparison is bounded by $t$ over all schedules.

**One hold.** Apply $K+R$ for duration $\pi/6$ against $K$. Since $R$ commutes with $K$, $a=\cos(\pi/2)=0$ and $b=\cos(\pi/6)=\sqrt3/2$. Thus $f_\pm=3(1\pm t)^2/16$. Even without knowing $\beta g$, positive finite $\beta g$ puts the two predictions on opposite sides of $3/16$. The difference shrinks without limit as $t$ tends to zero.

**Three cycles reaching the contrast bound at one tuning.** Put

$$
r=\frac2\pi\arcsin(1/\sqrt3),\qquad
g=\frac{2r}{\sqrt{1-r^2}},\qquad u=\frac\pi{\sqrt{g^2+4}} .
$$

Each cycle adds $F$ for $u$, then $R$ for $\pi/6$. Work in the Bell basis ordered as $\Phi^+,\Phi^-,\Psi^+,\Psi^-$. The first and third states see $gZ+2X$ under $K_++F$ and evolve to minus themselves. The other two follow the baseline. In parity $p=\pm1$ the relative first block is $\mathrm{diag}(e^{i\phi_p},1)$ with $\phi_p=\pi+p\pi r$. The second is $\exp(-i q_p\pi X/6)$ with $q_+=3,q_-=-1$. Both completed holds commute with the baseline, so the relative cycle cubes directly. Removing the scalar phase, its two determinant-one blocks have half-traces $\cos(\phi_p/2)\cos(q_p\pi/6)$, respectively zero and $1/2$. Cubing maps half-trace $x$ to $4x^3-3x$. Thus $|a|=0$ and $|b|=1$.

At $\beta g=\log 3$ the predictions are as follows. The score is the **mean product of two signs**, each trial returning $+1$ or $-1$. The probability of a negative product is $(1-f)/2$.

| Schedule | Uniform score for both | $K_+$ score | $K_-$ score | Trials | Select $K_+$ at this many negative products or fewer |
| --- | ---: | ---: | ---: | ---: | ---: |
| One $R$ hold | 0.1875 | 0.6075 | 0.0075 | 128 | 44 |
| Three tuned cycles | 0.25 | 0.81 | 0.01 | 64 | 18 |

For independent trials and absolute error in the negative-product probability at most $0.01$, either wrong decision has probability below $`1\%`$. Threshold the mean score at the midpoint. The worst mean margins are $0.28$ and $0.38$ respectively. The one-sided bound $`\exp(-N\,\mathrm{margin}^2/2)`$ gives the claim. These are fixed designs for two specified hypotheses, without a guarantee against unknown source or calibration errors.

**One hold can be fooled by a passive source.** For $K_-$ assign the two ground levels weights $(0.9\pm\sqrt{0.6})/2$ and the excited levels $0.05$ each. These populations are passive but unequal inside the ground sector. The one-hold score becomes $0.6+3/400=243/400$, exactly the other Gibbs prediction. This does not defeat the full comparison theorem. It defeats replacing the Gibbs assumption by passivity in this short test.

These are predictions within finite quantum mechanics. They distinguish candidate dynamics reconstructed from the earlier data. A successful run would test the models and preparation together. It would not establish the One Law as a unique description of nature.
