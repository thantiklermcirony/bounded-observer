[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Boundary.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a three-mode reader see a constraint on the whole system?

[Guide](README.md) · [Single theorem](../../collection/Inside-Cycles/Cycle.lean#L182) · [Thermal calculation](Neutral.md) · [Test the predictions](../../collection/00-CYCLES.html) · [Direct computation](../../collection/Inside-Cycles/meter.py) · [Results](../../collection/Inside-Cycles/meter.txt)

**With two pairs the answer is independent of which neutral state was prepared.** A sum of two unlike-pair comparisons, centered at one and followed by a like swap, acts as exactly $1/n$ on the entire neutral space. A pointer can couple to that scalar without learning the unknown state. With more pairs, the very same three-mode operator has additional eigenvalues. Which of them the observer samples becomes a question of dynamics.

## 1. Test the boundary of the system

Use $N$ labelled carriers and $N$ labelled conjugates at a common station. A pair here counts one of each. No assignment of partners is assumed. The colour count $n$ is the dimension of the internal space. Let $P_{i\bar j}$ be the normalized singlet projector for an unlike pair and $S_{ik}$ exchange a like pair. There is a **single** $U(n)$ action, with no independent spatial frames or omitted flux. In this balanced product the central phase cancels. This is a finite representation model. It supplies no local spacetime gauge field.

For matrix units $E_{ab}$ define total charges

$$
\Delta_{ab}=\sum_i E_{ab}^{(i)}-\sum_{\bar j} E_{ba}^{(\bar j)}.
$$

A wave $f$ is neutral if every $\Delta_{ab}f=0$. This is equivalent to invariance under the common group. Differentiate the group action and use the complex span of its generators for one direction. Exponentiating the generators gives the converse. A neutral mixed preparation means support on this invariant **subspace**. A density matrix can commute with the group and still have charged support.

[Neutral.bridge](../../collection/Inside-Cycles/Neutral.lean#L55) asserts on every such wave

$$
n K_i f=J_i f,\qquad K_i=\sum_{\bar j}P_{i\bar j}-I,\qquad J_i=\sum_{k\ne i}S_{ik}.
$$

Contract $\Delta_{ab}$ with a reversed matrix unit at $i$ and sum over both labels. The term at $i$ contributes $nI$, the others on its side give swaps, and each unlike term gives $-nP$. There is a mirror equation for the conjugates. The algebra is the usual quadratic charge construction on mixed tensors, with the [swap and contraction representation](https://arxiv.org/pdf/1405.2971#page=24).

Now drop the neutrality assumption, keep unit norm, and sum over both sides. There are $N(N-1)$ unordered like pairs across the two sides and $N^2$ unlike pairs. The exact diagnostic is

```math
\boxed{\mathcal D=2Nn+2\sum_{\rm like}\langle S\rangle
-2n\sum_{\rm unlike}\langle P\rangle
=\sum_{a,b}\|\Delta_{ab} f\|^2.}
```

[Boundary.total](../../collection/Inside-Cycles/ChargeTest.lean#L114) checks the operator equality and [Boundary.test](../../collection/Inside-Cycles/ChargeTest.lean#L138) checks nonnegativity and the converse at zero. Linearity extends the expectation to mixed states, with the same criterion on their support. The measurements can be made on separate, identically prepared copies. They need not commute.

If $N\ge2$ and $u,w$ are the mean like-swap and unlike-singlet readings, a trusted neutral input gives $n=(N-1)u/(Nw-1)$ when the denominator is nonzero. When numerator and denominator both vanish, this procedure has no information. An $n$ chosen to zero the residual cannot then serve as an independent test. Use a separate measurement or prior specification of $n$.

## 2. How close is close enough?

A finite sample cannot establish exact zero. For $n\ge2,N\ge1$ let $\Pi$ project on the neutral space. There is a sharp stability inequality for any state $\rho$,

$$
\boxed{\mathrm{Tr}[(I-\Pi)\rho]\le \mathcal D/(2n).}
$$

**Proof on paper.** Let $D=\sum_{a,b}\Delta_{ba}\Delta_{ab}$. The commutator of two charges is $\delta_{bc}\Delta_{ad}-\delta_{ad}\Delta_{cb}$ for ordered indices $ab,cd$, by the matrix units. Applying the product rule shows $[D,\Delta_{cd}]=0$ because the two sums cancel pairwise. In a nonzero eigenspace of $D$ of positive eigenvalue choose a joint eigenvector of the diagonal charges with lexicographically greatest weight $\lambda$. The entries are integers summing to zero, from counts in each basis configuration. Each $\Delta_{ab}$ with $`a<b`$ kills this vector since it would increase the weight. Therefore $`\|\Delta_{ba}f\|^2=\lambda_a-\lambda_b`$ for this unit vector. The weight decreases weakly and the eigenvalue is

```math
\sum_i\lambda_i^2+\sum_{a<b}(\lambda_a-\lambda_b)
=\sum_i\lambda_i^2+2\sum_{k=1}^{n-1}\sum_{i\le k}\lambda_i.
```

A zero weight would give zero eigenvalue. Otherwise each proper prefix sum is a positive integer by ordering and the zero total, and the sum of squares is at least two. The eigenvalue is at least $2n$. To attain it take the matrix unit $E_{1n}$ on one carrier–conjugate pair under the identification with matrices and a singlet on each remaining pair. The sum of double commutators on a single matrix $A$ is $2n A-2\mathrm{tr}(A)I$. The spectral inequality follows. The [direct check](../../collection/Inside-Cycles/meter.txt) includes this saturating example.

For a bounded invariant observable of norm at most one, charged weight $\epsilon$ can change its expectation from that of the normalized neutral projection by at most $2\epsilon$, since off-block terms vanish. This controls charge leakage only. For example, if valid simultaneous error bars on $u,w$ have radii $e_u,e_w$, use the upper limit $\widehat{\mathcal D}+2N(N-1)e_u+2nN^2 e_w$ in the inequality. A negative upper limit flags inconsistency. Small errors can be expensive at large $N$. This test says nothing about which neutral states are occupied.

## 3. A response forced by the state constraint

At $N=2$ a given carrier has just two unlike comparisons and one like swap. Hence $K_i=P_{i\bar1}+P_{i\bar2}-I$ and $J_i=S_{12}$. The swap squares to identity. The two possible like swaps have identical action there. [InsideCycle.four](../../collection/Inside-Cycles/Cycle.lean#L45) verifies

$$
\boxed{S_{\bar1\bar2}K_i f=f/n\quad\text{for every neutral }f.}
$$

Here $S_{12}$ acts on the two *like* carriers, one of which is outside the two bonds. For the three-active-mode reader the decoder must instead swap the two unlike partners of $i$ with **each other**. To see why this works, add the two carrier equations and then the two conjugate equations. Their left sides are the same double sum minus $2I$, so $2S_{12} f=2S_{\bar1\bar2} f$. Both swaps preserve neutrality. Consequently the partner swap times $K_i$ has the same scalar action. Reverse all charges to put the active modes in the order used in [Balance](Balance.md). [InsideCycle.equalSwaps](../../collection/Inside-Cycles/Cycle.lean#L16) checks this equality. The [numerical check](../../collection/Inside-Cycles/meter.py) tests the decoded operator on the whole invariant basis.

The corresponding conditional exchange converts $gK_i\otimes Z$ to $gS_{\bar1\bar2}K_i\otimes Z$. Thus the probe evolves at $g/n$ and returns the entire source at every time for any neutral input, even with external correlations. This derivation requires the specified coupling and control. A zero Hamiltonian preserves neutrality as well.

## 4. Change which states the observer can reach

Use the [full neutral Gibbs ensemble](Neutral.md) with the same $g$ and temperature for a run at $N=2$ and a run at $N=4$. Let $s=g/(k_BT)>0$ and let $v=-m_2(s)=\tanh(s/n)$ be the magnitude of the baseline. The decoded pointer is a $\pm1$ reading with mean $m_N$. The first run eliminates the unknown thermal scale from the second prediction. It does not establish that the second run has reached the prescribed equilibrium.

Set $r=\sqrt{1-v^2}$. Substituting $`s=n\mathrm{atanh}\,v`$ into the trace formula, the neutral dimensions, code dimensions and swap traces $(D,2d,F)$ give

| Count | $(D,2d,F)$ at four pairs | Predicted $m_4$ | Positive when |
|---|---|---|---|
| 2 | $(14,10,4)$ | $(8v-10vr)/(10r+4(1+v^2))$ | $v>3/5$ |
| 3 | $(23,12,1)$ | $v(13v^2-9)/(23+21v^2)$ | $v>3/\sqrt{13}$ |
| $n\ge4$ | $(24,12,0)$ | $`-v/(1+r\cosh(n\mathrm{atanh}\,v))`$ | Never |

At $v=0.80$, these give $+0.12739,-0.01493,-0.03162$ for $n=2,3,4$ respectively. Holding the system in the two placements instead gives $-0.80$ throughout. The [collision model](Mixing.md) demonstrates one mechanism that changes the populations, and identifies an insufficient bath. The [configuration check](../../collection/Inside-Cycles/meter.py) builds an orthonormal span of all matched tensors in up to 65,536 configurations and exponentiates the restricted Hamiltonian. It calculates the charge norm independently of pair readings.

**Practical contrast.** At $n=2$ and $s=2\log 3$, fix four pairs and start with a known product of singlets containing the active bond. Compare (i) equilibration confined to those placements and (ii) contact permitting exchanges with spectators. Freeze the contacts, keep the same Hamiltonian and decode. The respective ideal means are $-4/5$ and $+20/157$. Add two-pair controls, an unconnected spectator control and an independent neutrality check. Charge-neutral inputs can fail to equilibrate, so check populations and convergence against preparation duration before interpreting the contrast. Turning on interactions can also shift the energies. The model assumes the stated final Hamiltonian and no change of $s$.

## 5. A finite decision with an abstention rule

Here is an optional classification design under exact model assumptions. A pilot can tune the baseline toward $0.97$. Discard that data and freeze the setting. Take fresh independent runs for each size of system, measuring the same bounded pointer. Denote sample means by hats and put $\widehat v=-\widehat m_2$.

1. If $\widehat v<0.95$, abstain.
2. Otherwise report $n=2$ if $\widehat m_4>0.25$, $n=3$ if $0.025<\widehat m_4\le0.25$, and $n\ge4$ otherwise.

If both means are within $0.02$ of their targets, acceptance implies $v\ge0.93$. Then $r<0.368$. For $n=2$ the four-pair mean exceeds $0.93(8-3.68)/(8+3.68)>0.34$. For $n=3$ it lies between $0.93(13\cdot0.93^2-9)/44>0.047$ and $4/23<0.18$. Larger counts have negative mean. Thus the decision is correct even at the allowed error limits. **These are thresholds for classifying within the model.** Data far off every predicted curve should trigger a model check.

For 22,500 independent readings per setting, the two-sided Hoeffding bound for variables in $[-1,1]$ and a union bound give

$$
\Pr(\text{accept and report a wrong class})
\le4\exp[-22500(0.02)^2/2]<0.045.
$$

This is an unconditional error bound. It gives no lower bound on acceptance, no conditional guarantee after repeated attempts, and no allowance for systematic bias, imperfect mixing or correlated shots. With deterministic error bounds $b<0.02$ per mean, replace $0.02$ in the exponent by $0.02-b$ or increase the sample size accordingly. In a single comparison $s$ must match between runs. Across proposed values of $n$, a fixed $v$ requires different $s$. The [large-system theorem](Scaling.md) instead fixes $s$.

The proposed tests distinguish preparations and probe models compatible with ordinary quantum mechanics. They do not distinguish the whole Bounded Observer programme from every other account of those equations. The spectral gap, finite design and physical predictions are paper results. The finite charge criterion and decoded two-pair operator are mechanized.
