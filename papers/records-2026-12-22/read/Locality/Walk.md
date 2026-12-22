[All studies](../../ORDER.md) · [Original source](../../collection/Locality/Walk.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A moving reader can make the change locally

[Guide](README.md) · [Earlier apparatus](../Collective/Device.md) · [What survives imperfect isolation](Leakage.md) · [Simulation](../../collection/Locality/walker.py) · [Independent enclosure](../../collection/Locality/certify.py)

The earlier apparatus allowed an operation to consult the source, memory, selector, noise and target together. Its clock used tuned couplings and a particular final time. Here one moving excitation interacts with **at most one stationary register on a crossing**. All kinetic links have equal strength. A score stays readable throughout a finite interval even if the reader's position is never measured.

**Result in the stated model.** With sensor error 20%, a single deliberately reversed prediction can distinguish the two mechanisms with accuracy above **73.64% everywhere from time 20 to 40**, using only the stationary score. Each mechanism has prior probability one half. This is a dimensionless calculation for a finite, prepared graph.

## 1. An explicit locality condition

Start with the [electric character states of the earlier reader](../Collective/Clock.md). An excitation of $D=\det V$ on one of a set of identical loops gives orthogonal, gauge-invariant states of equal electric energy. Take this energy as one. Eight stationary registers each have one excitation. A ninth excitation occupies one of 97 positions along a path. At a position it has 48 internal labels, encoded for instance by which of 48 equivalent loops is excited. The labels are three bits $y,z,q$ and a memory value $m$ from 0 to 5. The unused loop states and the graph are furnished. The kinetic interaction below is an additional input.

The stationary cells are a fair sign $H$, a fresh fair sign $C$, independent uniform five-way labels $E_1,E_2,F$, a write instruction $W$, a hidden selector $D_{\rm in}$ and the initially zero score $S$. All initial draws are independent. Bit values represent the two signs. The moving labels begin at zero. There is one cell per control. The selector is 0 for a fixed input and 1 for feedback.

The interaction graph has the path edges and, for each controlled edge, a connection from its two ends to the specified cell. The source is adjacent to crossings 1 and 9, the scorer to 3 and 12. This can be realized with a path passing back by a cell on a different track. No cell controls more than two edges. The writer has no edge to the source or scorer. This is graph locality on a prescribed incidence structure. It does not assert separation by nine straight-line lattice spacings, a derived spatial metric or a strict continuum light cone.

## 2. Twelve crossings

Each entry specifies the forward permutation. Backward hopping applies its inverse. A toggle adds the indicated bit modulo two. Five-way labels signal a noise event when zero. Let $[P]$ be the indicator of $P$.

| Link | Stationary cell | Operation |
|---:|---|---|
| 1 | $H$ | Toggle $y$ by $H$ |
| 2 | $E_1$ | Toggle $y$ by $[E_1=0]$ |
| 3 | $S$ | Toggle $S$ by $y$, storing the first reading |
| 4 | — | Add $y$ into $m$ modulo six |
| 5 | $W$ | Apply the selected memory permutation to $m$ |
| 6 | — | Toggle $q$ by $[m=1\ \text{or}\ 4]$ |
| 7 | $F$ | Toggle $q$ by $`[m\in\{0,1\}][F=0]`$ |
| 8 | $C$ | Toggle $q$ by $`[m\in\{2,5\}]C`$ |
| 9 | $H$ | Toggle $z$ by $H$, a second access to the same source |
| 10 | $D_{\rm in}$ | Swap $z,q$ if the selector is 1 |
| 11 | $E_2$ | Toggle $z$ by $[E_2=0]$ |
| 12 | $S$ | Toggle $S$ by $1-z$, leaving $[y=z]$ |
| 13–96 | — | Propagate with labels unchanged |

The keep instruction is the identity. Clear swaps $(0,2),(1,5)$. Opposite swaps $(0,4),(1,3)$. Same swaps $(0,3),(1,4)$. They act on $m$ only. The fresh sign in clear mode eliminates the operational effect of the earlier reading on the feedback gate. The two cleared labels remain distinguishable in a reversal.

In feedback mode, keep draws the next latent sign from the first-reading posterior. The opposite and same settings instead force the opposite or the same sign as $y$. In persistence mode the source always supplies $z$ regardless of $W$. Its value cannot be altered by this Hamiltonian since every projector onto $H$ commutes with every term. The scorer is never read by the write operation. These facts protect the chosen classical observables. They do not protect arbitrary superpositions of source values from phase changes.

The passage of one mobile carrier takes the place of a multi-register operation. A common initial program with different instruction values realizes each test. A supplied switch selects the dependency we want to identify. This construction verifies the possibility of isolation for those dependencies. It does not deduce the switches or the available interactions from gauge invariance.

## 3. A clock which need not be read

In units with $\hbar=1$, restrict to a single carrier and the prepared stationary excitations. With $U_j$ the permutation for link $j$, choose

$$
K=9I+2I-\sum_{j=1}^{96}\big(|j\rangle\langle j-1|\otimes U_j+
|j-1\rangle\langle j|\otimes U_j^\dagger\big).
$$

Each hop can be expressed as annihilating one internal mode on the departing vertex and creating a mode at the receiving vertex, with a local control or a toggle of $S$. For example a stationary control with value $a$ and permutation $\sigma_a$ contributes a sum of $|j,\sigma_a(b)\rangle\langle j-1,b|\otimes |a\rangle\langle a|$ over $a,b$. Such matrix units preserve the prepared gauge-invariant subspace. They are effective interactions among labelled modes. The cost of manufacturing the modes is outside the nine excitation energies.

Write $V_0=I$, $V_j=U_j\cdots U_1$. Conjugation by the position-dependent change of basis $\sum_j|j\rangle\langle j|\otimes V_j$ removes the permutations. This is the [Feynman cursor construction](https://arxiv.org/abs/quant-ph/0610130). The scalar part is a path adjacency matrix with uniform hopping and a constant diagonal of 11. The total operator is positive and the initial energy expectation is 11 for any input. It has no timed switches.

Drop the common phase and put $\theta_l=l\pi/98$. The position amplitude at conformal time $\eta$ starting at zero is

```math
\psi_j(\eta)=\frac{2}{98}\sum_{l=1}^{97}
\sin\theta_l\,\sin((j+1)\theta_l)\,\exp(2i\eta\cos\theta_l).
```

The conditional data at position $j$ are exactly $V_j$ applied to the initial data. A backwards crossing undoes the forward crossing. This holds in superposition. Tracing out position yields a mixture with weights $|\psi_j|^2$, independent of the instruction and selector.

Let $F(\eta)$ be the probability of positions 12 and beyond and $G(\eta)$ the probability of positions 3 through 11. The score is zero before link 3, a fair bit through the intermediate positions, and the comparison thereafter. For final match probability $p$,

$$
\Pr(S=1\mid\eta)=F(\eta)p+G(\eta)/2 .
$$

The two selectors therefore have a gap $0.48F$ in the opposite setting and equal-prior accuracy $1/2+0.24F$. The optimal rule calls persistence for $S=1$. No postselection or second measurement of position is used. The same rule works for any unknown time mixture supported in the stated window and independent of the selector.

| Conformal time | $F$ | Accuracy |
|---:|---:|---:|
| 5 | 0.007006 | 50.17% |
| 10 | 0.895986 | 71.50% |
| 20 | 0.985298 | 73.65% |
| 30 | 0.996149 | 73.91% |
| 40 | 0.998568 | 73.97% |
| 97 | 0.585454 | 64.05% |

The final row illustrates return from the wall with a sufficiently long clock. It lies beyond the horizon in the particular expanding example below. The score is not permanent.

## 4. Check the whole window, including times between samples

[The direct check](../../collection/Locality/walker.py) runs all 4,000 prepared histories, checks 294,912 local inverse cases and compares the three older instructions against the [prior apparatus](../../collection/Collective/register.py). Eight cases also use a direct matrix exponential on all 2,400 states of a shorter 25-position path at fixed stationary controls, including the moving labels and live score. The reduced 97-position calculation uses the sine formula. [Numerical results](../../collection/Locality/walker.txt) give the probabilities.

For an independent bound set $\psi_j=i^j u_j$ after removing the common phase. The real equation is $\dot u_j=u_{j-1}-u_{j+1}$ with zero exterior values. Its generator $G_0$ is skew and has norm at most two. The time-step operator preserves the Euclidean norm of amplitudes. This is a Hilbert-space norm, with no spatial coordinates imposed on the graph.

[The integer calculation](../../collection/Locality/certify.py) uses step $1/50$, scale $10^{24}$ and a degree-ten Taylor polynomial. The integral remainder per step is at most $2(2/50)^{11}/11!$ on approximate vectors of norm at most two. Each term rounds down in 97 coordinates at error below $10/10^{24}$ in norm. The previous term's error is multiplied by at most $2/50$. Thus $20/10^{24}$ per term suffices. Exact propagation preserves previous step errors, so they add. The final error bound stays below $10^{-12}$, also establishing the assumed norm bound by induction. A threefold allowance covers the probability error.

For projection onto the finished positions the first derivative is the current across one link. Its quadratic form has operator norm one. The second derivative has absolute value at most four by commuting that current operator with $G_0$. Linear interpolation over a time step $h$ therefore costs at most $4h^2/8$. This gives [a rational lower bound](../../collection/Locality/certify.txt) $F>0.98509$ throughout $[20,40]$. Hence the accuracy exceeds 0.7364216.

## 5. Put the clock back in an expanding world

Keep the [previous chapter's explicit scaling and homogeneous stress assumptions](../Collective/Clock.md#6-when-added-records-compete-with-the-time-left). All prepared energy scales as $K/a_{\rm sc}$. With $R=11$, flat geometry, radiation coefficient 0.01 and positive vacuum term $10^{-5}$, the available conformal time is

$$
\int_0^1\frac{dx}{\sqrt{10^{-5}+0.11 x^4}} \simeq54.23538 .
$$

The interval fits in this example. The integrand decreases. A lower sum on 20 equal intervals using the right endpoints already exceeds 46.4. A different apparatus load or stress law changes the available time. Smearing the energy ignores inhomogeneous backreaction and the clock's energy fluctuations. These are inherited approximations.

Finally combine the time window with the [unwanted influence bound](Leakage.md). If the actual score probabilities shift by at most $\delta$ in each arm, the ideal opposite-setting gap at a common time is reduced by at most $2\delta$. Against arbitrary within-trial error correlations with the calibrated 20% marginals the pure cases have final gap at least $0.40$. The local clock preserves a sufficient separation for $\delta<0.40(0.98509)/2=0.197018$ when the common timing and intermediate fair-score assumptions hold. If these also drift they belong in the error budget. A side channel that knows the hidden selector could counterfeit the score.

The physical gain here is a specified finite interaction graph, equal hopping and a readout interval. A prepared low-entropy apparatus, programmed interactions and an opportunity to inspect the score still enter. Generating these from the same local dynamics that creates the sources is open.
