# What does it cost to hide the reversal?

**R358 · An exact entropy deficit for an enlarged reader**

[Common qubit model](Loop.md) · [Sharp error](Square.md) · [Earlier orientation test](../Inside-R339/Order.md) · [Lean components](Sector.lean) · [Report](Sector-log.txt) · [Matrix checks](sector.py) · [Results](sector.txt)

The four-link contradiction asks which assumption might give way. Suppose the reader contains many copies of a two-state system. Most copies give one convention for the three questions. A few read the first answer backwards. A link could preferentially populate these copies. How much concentration would be necessary?

**If just one copy in sixteen uses the opposite convention, an exact fit to the incompatible square costs at least four bits of entropy deficit on one of the four links.** This is attainable. Allowing five percentage points of error reduces the minimum to about 2.16 bits. The cost refers to a specified output state relative to uniform population. It is neither heat dissipated per measurement nor an unconditional price of observation.

## 1. The extension of the model

Keep the unknown qubit sources and early loss of [Loop](Loop.md). Enlarge the output of each link to the full receiving apparatus in the following specific model. The three binary tests at each reader are fixed, sharp, mutually anticommuting observables $\gamma_1,\gamma_2,\gamma_3$ with squares equal to identity. The link can deliver any state, including coherence between sectors. It cannot change the tests or reveal the sender through an additional route.

The central involution $J=-i\gamma_1\gamma_2\gamma_3$ splits the apparatus into opposite orientations. Indeed, diagonalize $\gamma_3$ and use $\gamma_1$ to identify its two eigenspaces. In this basis $\gamma_3=Z\otimes I$ and $\gamma_1=X\otimes I$. Anticommutation and squaring to identity force $\gamma_2=Y\otimes J'$ for a Hermitian involution $J'$. A relabelling of axes can put the reversed sign on the first coordinate. These are copies of the two Pauli conventions. Cross-sector coherences never enter the three answers. This is precisely the ambiguity isolated by [R339](../Inside-R339/Order.md), now used for an inference about transmission.

Choose the more numerous orientation as positive, breaking ties arbitrarily. Write $\delta$ for the fraction of the full dimension occupied by the other sector. The two sectors have even dimensions. If $D$ and the earlier calibrated exchange probability $p_{\rm sym}$ are available under R339's experimental assumptions, that test gives

$$
\delta=\frac{1-\sqrt{1-2(D-1)p_{\rm sym}/D}}{2}.
$$

This is a fraction of the **available directions**. It need not equal the actual probability of visiting them.

## 2. State and cost being compared

Factor each link into its success filter and a trace-preserving channel $\Psi_e$ from the qubit into the enlarged reader as in [Loop](Loop.md). Put $\rho_e=\Psi_e(I/2)$. For a nonsingular filter this is the output on an input chosen to be uniform **after** filtering. Without loss it is the ordinary response to a maximally mixed input. With loss it may require the additional input proportional to $F^{-2}$ before the filter. Four unknown buttons need not prepare this input. Under a perfect incompatible target, full output volume forces the filtered four inputs to be a tetrahedron since the effective response below still maps the Bloch ball into itself. In that case the equal mixture of the four per-label successful outputs already gives $\rho_e$.

Let $\alpha_e$ be the probability of the minority sector in $\rho_e$. The cost in bits on that edge is

$$
C_e=\log_2 D-S_2(\rho_e),
$$

where $S_2$ here denotes von Neumann entropy with logarithms in base two. The cost of the network is the largest $C_e$, not a sum across trials. It concerns how far this defined state must be from uniform. No temperature or nondegenerate energy spectrum is assumed.

## 3. How the wrong sign forces a large population

Discarding the sector coherences and tracing out the copy labels gives two completely positive qubit maps $\Psi_+,\Psi_-$. The sum preserves trace. In the conventions of the majority sector the effective qubit readout is

$$
\mathcal T=\Psi_+ + \mathcal R\circ\Psi_- ,
$$

where $\mathcal R$ reflects one Bloch axis. This is transposition up to rotations. The effective map is positive and trace preserving. Complete positivity is not assured. Write $T$ for its linear part, and $`\alpha=\mathrm{Tr}\,\Psi_-(I/2)`$.

After assigning sender orientations and majority reader orientations, an inconsistent cycle must have at least one mismatched edge. Suppose every cell differs from its signed-permutation target by at most $\eta<1/(3\sqrt3)$ in probability. The [square proof](Square.md) gives the target determinant sign and full rank on each link, independently of complete positivity. Therefore the mismatched link has $\det T<0$. The singular-value estimate on the same page, with $`\epsilon=2\sqrt3\,\eta`$, requires

$$
3(1-\epsilon)\le \sum_i s_i(T).
$$

The channel upper bound now changes. Rotate to the all-negative form as in Loop. In the normalized Bell test the ordinary sector contributes nonnegative overlap. The other sector has a positive Choi matrix of trace $\alpha$ prior to its reflection. Taking the transpose on the output moves to the Bell projector in the trace pairing. A partially transposed normalized Bell projector is the swap divided by two, up to local unitaries. Its least eigenvalue is $-1/2$. Neither rotations nor a change of transposed axis changes this bound. Hence

```math
\frac{1-\sum_i s_i(T)}4\ge-\frac\alpha2,\qquad
\boxed{\alpha\ge1-3\sqrt3\,\eta}.
```

This does not require sector weights to be independent of the input. At zero error the designated link must populate the minority sector with certainty. A zero mean probability for the majority on the maximally mixed input forces its positive effect to vanish on every input. An arbitrarily small sector can therefore overturn a calibration based only on the fraction of available states.

## 4. Exact minimum of the largest deficit

Take a finite graph with at least one negative target cycle. Suppose each reader has the same minority fraction $0<\delta\le1/2$. For $0\le\eta\le1/(3\sqrt3)$ put

```math
a=\max(\delta,1-3\sqrt3\,\eta),\qquad
d(p\Vert q)=p\log_2(p/q)+(1-p)\log_2((1-p)/(1-q)).
```

Use the continuous endpoint values. **Over all realizations in this enlarged model within the stated error the minimum of $\max_e C_e$ is exactly $d(a\Vert\delta)$.** If $\delta=0$, the original threshold applies. If tolerances differ, the edge inequality in section 3 still applies using the largest error on any negative cycle considered separately.

For the lower bound, average over independent unitaries in the two sectors, including the relative phase. This preserves the sector masses, erases the coherences and produces uniform states within each sector. Entropy cannot fall by concavity. The entropy deficit of the result is $d(\alpha\Vert\delta)$. This is increasing for $\alpha\ge\delta$ by differentiation. Section 3 now proves the lower bound when $a>\delta$, and nonnegativity suffices otherwise.

For attainment, use the same tetrahedral source and the same two Pauli conventions throughout. Put $`q=1-2\sqrt3\,\eta`$. Aim for each requested orthogonal transformation with its contrast multiplied by $q$. In the sector where the desired transformation is proper it can have unit contrast. In the other sector it can have contrast $1/3$ by the physical negative scaling in Loop. Choose the sector by a fixed probability independent of the input. Mix uniformly over copies there. For each link apply an additional uniform depolarization if its available contrast exceeds $q$.

* With an improper target in the majority convention use minority mass $a$. The available contrast is $(1-a)/3+a\ge q$.
* With a proper target in that convention use mass $b=\min(\delta,1-a)$. The available contrast is $1-b+b/3\ge q$. If $b=\delta$ its deficit vanishes. Otherwise $a>1-\delta$ and $d(a\Vert\delta)-d(1-a\Vert\delta)=(2a-1)\log_2((1-\delta)/\delta)\ge0$.

All maps preserve the maximally mixed qubit within each populated copy. Thus for that input the only deficit is the sector imbalance, and the optimum is achieved. These constructions can use no loss. Section 5 treats different fractions and different link strengths.

| Allowed probability error | Required mass on some mismatched edge, at least | Optimal maximum deficit for one reversed copy in sixteen |
|---|---:|---:|
| 0 | 100% | 4.000 bits |
| 0.01 | 94.80% | 3.502 bits |
| 0.05 | 74.01% | 2.159 bits |
| 0.10 | 48.03% | 0.971 bits |
| 0.15 | 22.05% | 0.194 bits |

The population column rounds down. The [numerical check](sector.py) constructs 56 channels and tests the trace bound for 500 further coherent channels. [Lean](Sector.lean) covers the scalar consequences of the two inequalities, mixture coefficients and the occupancy comparison. The channel, integer-corner reduction and entropy argument have the scope stated here and in [Square](Square.md).

## 5. Exact network cost for unequal links

The bridge from the single-link inequality to a whole network has a simple form. Suppose each reader has a specified minority fraction $\delta_j$ between zero and one half, excluding zero here. Use a visibility $q_e=|v_e|^{1/3}$ on each link. The following result holds for the volumes alone or for the full conditional tables $q_e O_e S/\sqrt3$ of [Loop](Loop.md). Arbitrary tables with these volumes have the same lower bound. The constructive upper bound need not reproduce their extra entries.

A matched link has positive determinant in the source and majority reader conventions. Rotate $T$ now to the all-positive diagonal form. Its Bell overlap is at most $1-\alpha+\alpha/2$, since the two sectors have respective Choi traces $1-\alpha,\alpha$ and the largest eigenvalue of the partially transposed Bell projector is $1/2$. Hence $\sum s_i(T)\le3-2\alpha$. On either kind of link $3q_e\le\sum s_i(T)$ by the determinant bound on the endpoints and the arithmetic-geometric mean inequality. Thus matched links require $\alpha\le3(1-q_e)/2$ and mismatched links require $\alpha\ge(3q_e-1)/2$. A zero volume imposes no restriction.

Define two prices with $\delta=\delta_j$ at that link's reader,

$$
c_e^+=d(\min(\delta,3(1-q_e)/2)\Vert\delta),\qquad
c_e^-=d(\max(\delta,(3q_e-1)/2)\Vert\delta).
$$

Each is the least deficit for its sign relative to the chosen endpoint conventions, by the two explicit mixtures above. Always $c_e^+\le c_e^-$. An exact formula for the smallest possible **largest** deficit is

```math
\boxed{C_*=\max\left\{\max_e c_e^+,\quad
\max_{\text{negative cycles }L}\ \min_{e\in L} c_e^-\right\}.}
```

Count only cycles of nonzero edges, with value zero for the empty maximum. To prove necessity, every edge costs at least its matched price. Every negative cycle has to pay at least one mismatched price. For sufficiency give all links the displayed budget. Keep only edges whose mismatched price exceeds it. They contain no negative cycle, so their signs admit consistent endpoint choices. Use those choices everywhere. Every omitted link can afford either treatment, and the constructions use the same sources and readers throughout. For zero-volume edges send a uniform state. This proves the formula, including networks with overlapping cycles. [The interactive example](index.html) computes the four-link case. [The Lean graph proof](Price.lean) verifies the decision at a specified budget and the equivalence of consistent signs and no negative closed walk. [The network check](prices.py) compares a search over all sign assignments with an independent enumeration of negative cycles.

One can use the formula without literally listing cycles. Order the distinct prices, retain edges above a trial price and propagate signs to check for contradictions. The least price passing this test and covering every matched price is $`C_*`$. In particular, a tiny reversed sector need not be expensive if the route includes a sufficiently weak link.

## 6. What this means for one physical law

If the entire trace-preserving route consists of appending maximally mixed registers, a unitary and discarding a subsystem, its output on the maximally mixed input is uniform. Then $\alpha=\delta$ and the reversal cannot exceed visibility $(1+2\delta)/3$. A nonuniform resource somewhere becomes necessary for stronger reversal in this architecture. In the same setting, starting instead with an independent resource state, the input deficit including that resource is at least the output deficit. Unitaries preserve the total deficit. Discarding systems cannot increase it by subadditivity. Neither argument charges selections after the fact as free operations. Conditional channels, nonuniform energy references and shared side information need their own accounting.

This is a quantitative connection to [the resource theory of informational nonequilibrium](https://arxiv.org/abs/1309.6586). It gives a necessary cost in a stated finite system. It leaves open what produces the nonuniform state, how it is renewed, and why a real laboratory would have this sector structure. The word negentropy here means only the specified entropy deficit.
