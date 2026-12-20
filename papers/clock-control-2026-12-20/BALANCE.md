# What an energy record misses

**Bounded Observer · Research draft · 20 December 2026** · [A different route to linear gravity](LightTest.md)

[Seven-page PDF](What-an-Energy-Record-Misses.pdf) · [Exact counts](ticks.txt) · [Reproduce](ticks.py) · [Circuit proof](Balance.lean) · [Gravity proof](Pressure.lean) · [Proof audit](Proof-audit.txt) · [Earlier gap control](README.md)

## 1. The question and the verdict

Can the least entropy needed to separate two regions always be read from the energy inside? Give the reader every local energy expectation from preparation onward, together with the dynamics and the geometry. The following pair of histories still requires one further distinction.

**[F] Energy alone determines the minimum in every finite local model.** A reversible phase at one site changes the answer after three ticks. Exchanging that phase for its conjugate leaves the specified energy record unchanged at every tick. One preparation raises the minimum above its reference value. The other lowers it. The distinction also appears for arbitrarily small changes.

| Phase on site 17 | Left | Gap | Right | Minimum entropy, nats |
| --- | ---: | ---: | ---: | ---: |
| (3 − 4i)/5 | 977 | 114 | 989 | 0.691311275 |
| 1, reference | 960 | 160 | 960 | 0.690185676 |
| (3 + 4i)/5 | 945 | 274 | 861 | 0.678261317 |

Divide counts by 2,080. The two pulsed states each have energy 1/65. The reference has zero. This is an exact model comparison. The energy values are expectations over repeated preparations. A history here does not include joint measurement statistics, phase records or measurement back action.

**An information bound.** Any single prediction from the common record has absolute error at least half the entropy separation on one of the pair, about 0.006525 nats. For tolerance strictly below that half-separation, the possible output intervals are disjoint. Any extra record guaranteeing that tolerance must distinguish the preparations. With equal priors this requires one bit of information about the sign. A retained sign bit suffices for this known pair. An individual occupation measurement need not supply it.

## 2. A finite web with a conserved local quantity

Take 26 sites in a path, numbered 0 to 25. Group them as left 0–11, gap 12–13 and right 14–25. There is one excitation. The normalized reference u has equal amplitude on every site. This is a sector restriction. Each site can be realized as a two-state system. The gates below extend by the identity on zero and double occupation in each pair.

Let P project onto the differences of the disjoint pairs (0,1), (2,3), …, (24,25). Let Q do the same for (1,2), (3,4), …, (23,24). A difference projector sends (a,b) to (a−b,b−a)/2. One tick applies two layers,

```math
U=(I+(i-1)Q)(I+(i-1)P).
```

Each layer preserves the sum mode and multiplies the difference mode by i. It is unitary and a signal can travel at most two sites per tick. Only adjacency and the specified update enter the construction.

Choose the following conserved positive operator as the model energy, with D=P−Q.

```math
H=D^2=P+Q-PQ-QP=(U-U^\dagger)/(2i).
```

The last equality follows by expansion, so H commutes with U. Its local terms are the positive operators obtained by projecting D onto each output site and squaring the amplitude. Thus the local readings are the squared magnitudes of the entries of Dψ. Each uses at most three consecutive sites. If Dψ=0 then Pψ=Qψ belongs to both difference spaces. The unmatched endpoint forces that vector to vanish and alternation carries zero down the row. The kernel of H is therefore precisely the uniform mode in this sector. H is a chosen conserved observable. No continuous time generator or identification with relativistic stress is assumed.

Apply a phase z of unit modulus to site 17. After k ticks the state is

```math
\psi_k(z)=u+(z-1)U^k e_{17}/\sqrt{26}.
```

Since Du=0, every local energy is proportional to the same factor |z−1|². The entire sequence agrees for z and its complex conjugate. More generally any linear channel killing the reference has this property for its output power. Every positive decomposition of H has it too, since the zero reference expectation forces each positive summand to annihilate u. A site occupation can see the cross term with u and can therefore distinguish the phases in expectation.

## 3. The minimum can be evaluated exactly

Use the [entanglement of purification](https://arxiv.org/abs/quant-ph/0202044) E of the left and right regions after tracing out the gap. Minimize the entropy of the left region and its auxiliary system over all purifications. The two whole-gap assignments are allowed. The argument also holds for any restriction retaining both assignments. Logs are natural. Write h for binary entropy.

A local choice of basis in each region reduces the state to a single excitation with probabilities a,c,b on left, gap and right. Relative phases can be absorbed locally. Then

```math
E=h(\min(a,b)).
```

Here is the argument for a at most b. After tracing out the gap the state is supported on vacuum and the normalized left-right excitation. Regard these as a logical qubit. Its outputs on the left and right are amplitude damping channels with survival amplitudes equal to the square roots of a/(a+b) and b/(a+b). Applying further damping of amplitude √(a/b) to the right reproduces the left channel, including correlations with any auxiliary A. The case a=b=0 is trivial.

Conditional entropy therefore satisfies S(A|left) ≥ S(A|right) by data processing. Weak monotonicity makes their sum nonnegative, so S(A|left) ≥ 0. The entropy of left together with A is at least h(a). Giving the entire gap to the right attains equality. Exchange the labels for b smaller. See also the [earlier channel proof](../inside-2026-12-20/18-boundary/Clock.md) and the [symmetric-support result, Proposition 7](https://arxiv.org/pdf/quant-ph/0501090#page=5). No search over candidate divisions enters the table.

At the preparation and after one tick, the disturbance is confined to the right and both minima are unchanged. After two ticks it has entered the gap. Both runs have counts (960,180,940). After three ticks it first reaches the left. The nonzero entries of the propagated unit impulse, from site 11 through 22, are

```math
8U^3e_{17}=(i,-1,-5i,3,2i,2,2i,2,i,3,-i,-1)
```

on that support. Substitution gives the opening table. In particular the lower probabilities are 977/2080 and 861/2080 against 960/2080. Strict increase of h below one half fixes both signs without floating point estimates.

## 4. The failure survives infinitesimal changes

Set z=exp(−iθ). At tick three the left and right probability derivatives at zero are 1/104 and 1/26. These are twice the imaginary sums of the corresponding impulse entries divided by 26. At p=12/26 the derivative of h is log(7/6). The one-sided derivatives of E with respect to θ are therefore

```math
E'(0^+)=\log(7/6)/104,\qquad E'(0^-)=\log(7/6)/26 .
```

Both are positive. The unperturbed state is neither a maximum nor a minimum along this fixed-graph family. All energy expectations start quadratically in θ. A smooth function of any finite list of these readings has zero derivative. Even a smooth phase-sensitive correction added to E cannot remove the unequal slopes. Fixing either whole-gap assignment in advance, or averaging them with fixed probabilities, removes the corner but leaves a nonzero first derivative.

**What fixed volume can do.** A graph volume defined from the fixed sites or edges stays constant here. More generally let x and y be reflected source amplitudes. If a smooth scalar volume V is symmetric and regular at zero, its two partial derivatives there are equal and nonzero. The implicit function theorem gives an exact constant-volume path (s(t)+t,s(t)−t) with s(0)=s′(0)=0. The two sharp entropies then have opposite slopes of magnitude 3 log(7/6)/104. Their minimum has a downward corner. This obstructs differentiable stationarity and is compatible with a maximum on that narrower path. A new dynamical constraint coupling the geometry and the state could change which paths exist.

**What a probability clock can pay.** For positive multiplicities w with sum W let q=w/W. Elementary expansion gives

```math
S(p)+\sum_j p_j\log w_j=\log W-D_{\rm KL}(p\Vert q).
```

The right side is stationary at q for smooth normalized changes on fixed support. At either cut use w=(12,14) and p equal to its two outcome probabilities. This clock uses occupation, which sees the sign at first order. Following the cheaper cut makes the clock itself switch branches. The identity survives but it supplies no independent argument that a geometrical area or a measured stress performs that switch. The [relative entropy first law](https://arxiv.org/abs/1305.3182) concerns a fixed reference.

## 5. A number to test

In each phase setting measure the excitation's region after three ticks, estimate the left and right probabilities, then take the smaller. Subtract the value for (3 + 4i)/5 from the value for (3 − 4i)/5. The predicted difference is **29/520**, about **5.58 percentage points**. Equality of the minima would give zero. This is a proposed test of the specified circuit and state assumptions. No hardware run has been made.

For 25,000 independent trials per setting, a two-sided Hoeffding bound and a union bound over the four frequencies give probability at most 8 exp(−2 × 25,000 / 80²) < 0.0033 that any frequency misses by more than 1/80. Taking a minimum cannot enlarge the largest error. The contrast error is therefore at most 1/40 on that event of simultaneous accuracy. The intervals around zero and 29/520 are disjoint. A result more than 1/40 from the predicted value flags the implementation or assumptions for investigation. This budget covers sampling only. Check preparation, purity, loss, leakage, calibration and the energy observables independently. Approximate equality of measured energies alone cannot exclude an arbitrarily sensitive readout rule.

## 6. Can agreement and conservation force the geometry?

The following is a separate test using the project's [formal gravity definitions](../from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean). It does not identify the 26-site circuit with that geometry.

**[F] If every observer reads one conserved stress table, the two measures of the edge must agree at some positive rate.** Here the two measures are the first change in the mean log multiplicity and a particular geometric first variation at fixed volume. The [new proof](Pressure.lean) works within the existing definitions of permitted preparations. For the **same** geometry, enough moving observers to identify a unique symmetric table, and the same rest density, there are two settings.

| Clock table, diagonal entries | Conservation residual | Agreement |
| --- | ---: | --- |
| 6, 0, 0, 0 | 0 | Holds at rate π |
| 6, 2, 2, 2 | 0 | Fails at every positive rate |

**Why this works.** The library permits a preparation parameter s for each place and mover. Its edge slope is (4/9) s log 2 and its clock slope is the negative of this. For any prescribed symmetric field, choose s to be −9/(4 log 2) times the required clock slope. This implements the table under the library's clock definition. A constant field has zero discrete conservation residual. The ability to make this choice is the freedom the test exposes.

Use the library's existing agreeing example at rate π. The geometric tensor's first spatial diagonal entry is zero. Keep the geometry and change the preparation so every observer reads the second table. If agreement held at any positive rate η, the same entry would have to be (2π/η) × 2, which is strictly positive. Adjusting the coupling cannot cure the disagreement. Pressure here names the spatial entries of a formal tensor. Neither setting supplies a microscopic model of a fluid.

In this formalism an additional ruler agreement law gives an Einstein-form equation for a table at first order near the reference. To derive agreement instead, one would need a rule determining the preparation from the same dynamics that determines geometry. Declaring the table proportional to the geometric tensor makes the comparison hold by construction.

## 7. What would force a single coupling?

Try a stronger premise. Every location uses the same function F of the local matter table alone. Its output is the geometric tensor already defined by the gravity model. Work with changes about a reference so F(0)=0. Require symmetric real four-by-four inputs to give symmetric outputs. Here is the key extra physical test.

**Universal balance test.** Take four symmetric tables A,B,C,D for neighbours of a centre whose perturbation is zero. Write a subscript for a whole row. Require the following implication for *every* such choice.

```math
A_0=B_1+C_2+D_3 \quad\Longrightarrow\quad F(A)_0=F(B)_1+F(C)_2+F(D)_3.
```

This uses the signs (−,+,+,+) in the existing discrete conservation rule. It can be read as a test on changes with constant first differences. For instance, the affine field at integer position x with value x₀A+x₁B+x₂C+x₃D has zero signed divergence whenever the left equality holds. It may grow without bound. This construction does not prove that all such changes can be prepared in a physical system.

**Conditional theorem.** If the output's 00 entry varies continuously when just the input's 00 entry varies, then a single real number κ satisfies F(S)=κS for every symmetric input S. The test permits κ=0 and either sign. The [Lean proof](Locality.lean) does not assume additivity, rotational symmetry or a particular functional form.

1. Every vector can be placed in any chosen row of a symmetric matrix by copying it into the corresponding column. With only two nonzero tables in the test, equal selected rows must produce equal output rows. Hence every output row uses a common function K of its own input row.
2. Put v and w in two spatial rows and v+w in the time row. The test gives K(v+w)=K(v)+K(w).
3. Give row i an arbitrary vector v, copy it to column i and set everything else to zero. For j different from i, row j then has just vⱼ in column i. Symmetry of the output forces component j of K(v) to equal component i of K on this one-entry vector. Exchanging indices shows that every component uses the same scalar function f.
4. The scalar function is additive by step 2 and continuous by the one calibration. Hence f(t)=κt with κ=f(1). Conversely any such multiplication passes the balance test.

**Connection to gravity.** If the clock table T and the model's geometric tensor G actually obey this pointwise rule, the conclusion is G=κT. One positive calibration then gives the project's first-order ruler agreement at η=2π/κ. The last implication is checked in [Pressure.from_local_response](Pressure.lean). It uses the project's specified clock normalization and geometry. The pressure counterexample in section 6 shows why agreement and conservation in one history alone are insufficient.

The hypothesis can fail. If the output at a site also uses a neighbouring table, a fixed translation of the entire field preserves discrete conservation on a translation-invariant grid yet need not be proportional to the input at the original site. A response depending on the past, a hidden local field or a smaller set of possible perturbations also lies outside the proof. Establishing why the local stress table suffices is now the central physical question.

**Follow-up on memory.** [What a moving boundary can measure](FRONTS.md) removes the pointwise assumption for uniform responses on a finite set of prepared inputs. A one-tick delay preserves the common multiplier there and changes the response on every moving front in the test. Both alternatives can be produced by the geometric operator on open boxes. [Illustrated comparison](Moving-Boundaries.pdf).

## 8. What remains conditional

This example rejects a universal inference from finite local evolution, a conserved positive energy and a fixed graph to the proposed balance. It supplies no prediction that separates a gravitational theory from Einstein's equation. [Jacobson's equilibrium argument](https://arxiv.org/abs/1505.04753) imposes a small-ball vacuum hypothesis, with a first-order result for conformal fields and further conditions in the nonconformal case. A one-particle path with a chosen discrete update does not establish those hypotheses.

A narrower proposal must specify a physical state space, the allowed changes, the measurement defining stress and the geometry's response independently of the entropy being fitted. Its immediate test is whether a symmetry or constraint excludes the phase pair, or an independently measured term distinguishes the two histories by the requisite amount. A rule requiring the disturbance to remain inside throughout excludes the third tick. A restriction to a relativistic vacuum needs a separate derivation.

**Reproduction and scope.** Run Python with assertions enabled on [ticks.py](ticks.py) in this folder. It uses only the standard library. Compare [ticks.txt](ticks.txt). The [circuit proof](Balance.lean) checks the pair operations, the six-layer integer calculation, both counts, the entropy ordering, the power identity and calculus implications. The identification of the physical model, the channel argument and the interpretation of the energy are written reasoning. The [pressure proof](Pressure.lean) imports the project's gravity library. The [audit](Proof-audit.txt) also includes the earlier gap control. Independent review is open.
