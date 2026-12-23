# When the clock changes the scale

**R75 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Signed response](../Orientation/README.md) · [Feedback](../Feedback/README.md) · [Full receiver](Receiver.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Geometry.lean) · [Compiler](Lean-log.txt)

**Result within a finite quantum model.** One time-independent operator advances the local measurement protocol and changes a momentum on each of two incident links. The momentum has a positive kinetic cost. That cost changes the probability of advancing. An operator equation for the log scale holds at every edge, including transitions between different clock configurations. A comparison of two local scales at arrival still gives the four-way decision of R74.

This result uses the [phase-sensitive response](../Orientation/README.md). It fails as a description in terms of a positive split into forward and backward counts. Its interaction is explicitly designed. No derivation of Einstein dynamics or quantization of a continuum metric is assumed to follow from it.

## 1. The inputs we keep

Take the [two stations](../../R73/Record/README.md), [private directed wires](../../R74/Wire/README.md), [local meter](../../R74/Meter/README.md) and [open 36-slope scheduling clock](../../R74/Walk/README.md) from the previous edition. The underlying ring has 64 sites. The clock has 18 up and 18 down slopes with both end heights zero. Time in the field model is a height on the diagram. The processing parameter $\tau$ belongs to the autonomous generator. The material clock $T$ is a third variable used to store a measured turn.

A configuration $x$ selects a cut through the field diagram. Its raw heights $h_i$ on $-18\le i\le18$ have minimum $|i|-18$ and maximum $18-|i|$. The actual heights are $d_i=\max(i\bmod2,h_i)$ here, with the original staggered base elsewhere. The cut advances one physical vertex by two when a clock valley rises past the base. It has 153 active and 171 idle exchanges on a complete forward run.

Use $e=(i,i+1)$ modulo 64. Let $Z_e=d_{i+1}-d_i$ be the diagonal operator with eigenvalues $\pm1$. A data edge is assigned to its spatial slot even when the orientation changes. Write $P_e^0$ for the old positive edge price as a diagonal operator on allowed labels. It contains the material clock, the wave, the record and a base $B=1/1024$. $F_i^0$ denotes the old log-scale label. In equations,
$$
F^0_{i+1}-F^0_i=Z_e P_e^0 .
$$
The validity of these input data follows from the [classical calculation](../../R73/Record/README.md) with the quantum wire encoding. All operator identities below concern the sector of consistent configurations. We can use a finite set of launches, finite register spectra and finite horizon. The supplied estimates cover any launch in the stated range, without a claim that finite labels can store arbitrarily many exact real inputs at once.

## 2. Four momentum values on each link

Add one register with basis $p_e=-3/2,-1/2,1/2,3/2$. Require

```math
n_e=p_e-Z_e/2\ \in\{-1,1\}.
```

The sign $n_e$ specifies an independent sector. Superpositions over different sectors are allowed. At a physical rise the left sign increases by two and the right sign decreases by two. Increase the left momentum by one, decrease the right by one. Reverse both changes when undoing the gate. An idle exchange leaves both unchanged. Conditional on preserving $n_e$ this rule is forced. It never exits the four levels on allowed configurations, conserves total link momentum and does not change the carrier charge law.

The shift and the wire operation occur in the **same** off-diagonal matrix element of the Hamiltonian. Write $Y_i$ for that Hermitian hop, including its inverse, at site $i$. Its norm is at most $g_{i+18}=\gamma\sqrt{(i+18)(18-i)}$ for $-17\le i\le17$, and zero elsewhere. The kinetic operator $\nu p_e^2$ is positive for $\nu>0$. The coordinate $n_e$ is conserved throughout the operation. Thus the additional motion is constrained, with one conserved sign per edge. It is not a collection of freely propagating metric modes.

## 3. Charge the controller its own generator

Use the whole timing half of the base for **one** processing clock and the link momenta. The independent reference of R74 is absent. Reserve $B/2$ for the meter base on each edge. In dimensionless units put
$$
C=B/2-5\nu/4,\qquad 18\gamma\le C,\qquad
H=\sum_e(CI+\nu p_e^2)+\sum_i Y_i .
$$
Choose $C,\gamma>0$. The edge share of the controller and the full edge price are
$$
A_e=CI+\nu p_e^2+\tfrac12(Y_i+Y_{i+1}),
\qquad
P_e=P_e^0-\tfrac B2 I+A_e .
$$
The edge shares add to $H$ exactly. Each $A_e\ge(\nu/4)I$ since both incident hops have norm at most $18\gamma$. Every price is positive. The data contributions outside $A_e$ still use the classical and register costs in the old model. We have not derived a Hamiltonian for the entire matter content from those costs. The price assigned to the scheduling and momentum **interaction** is its actual Hermitian generator, including the off-diagonal parts.

One can couple a dimensionless test lapse $s_e$ by taking $\sum_e e^{s_e} A_e$ for the timing generator. Its derivative at zero is precisely $A_e$. More generally, demanding that a hop be paid entirely by its two incident edges and imposing the signed loop condition forces the half allocation by [the split theorem](../Orientation/README.md).

## 4. Derive the log-scale response

Take

```math
{\cal J}_Z(P)=\tfrac12(ZP+PZ)-\tfrac i2(ZP-PZ).
```

On the diagonal, $p_e^2-5/4=n_e Z_e$. Hence the kinetic correction to the signed link difference is exactly $\nu n_e$. Periodicity requires $\sum_e n_e=0$. The other terms of the loop cannot mask a diagonal mismatch. This gives 32 plus signs and 32 minus signs. Define a diagonal potential $\chi_i$ by starting at one anchor and summing $\chi_{i+1}-\chi_i=\nu n_e$. The balance guarantees a consistent return. A common shift is irrelevant. These labels can be initialized once and carried locally. Preparing the correlated sector is an input.

Set
$$
Q_i=\mathcal J_{Z_{(i-1,i)}}(Y_i/2),\qquad
\boxed{\quad F_i=F_i^0+\chi_i+Q_i .\quad}
$$

For every supported exchange, the two physical neighbors are at the same height before and after it. Indeed their raw heights agree and their base parities coincide. In either configuration the two signs are opposite. Therefore the contribution to the signed right edge from $Y_i$ is $-Q_i$, even for an idle exchange. Adding the other site's term proves

$$
\boxed{\quad F_{i+1}-F_i=\mathcal J_{Z_e}(P_e).\quad} \tag{1}
$$

This is a matrix equality, including all coherences. The signed differences sum to zero around the ring and the inverse map recovers each physical price. On a fixed classical history the diagonal correction is a gradient, so either path across a diamond also gives the same answer. For superpositions, (1) is an equal-cut equation for additive log observables. [It does not imply arbitrary sequential measurements commute](../Orientation/README.md).

The [Lean proof](Geometry.lean) imports [Orientation](../Orientation/Orientation.lean). **edgeConstraint** proves (1) for a web of arbitrary size from the input edge law, flux signs, primitive and support condition. **periodicLaw** sums it on a finite vertex permutation. **budgetRecovery** proves inversion. Construction of the active sector and estimates of the operator norms are written arguments.

## 5. What moves and what pushes back

On exchanges changing $d_i$, the phase contribution is exactly $i[H,d_i]/4$. Terms at other sites commute with $d_i$. The remaining idle contribution is sign times half the idle hop. It can be nonzero even when the vertex height stays at its base. In the Heisenberg picture,

```math
\int_0^t\left\langle Q_i-Q_i^{\rm idle}\right\rangle_\tau\,d\tau
= \frac{\langle d_i\rangle_t-\langle d_i\rangle_0}{4}.
```

For instance the center rises from zero to 18 upon completion. If the final cut has probability at least $1-\epsilon$ at a chosen time then this integrated active response lies between $4.5(1-\epsilon)$ and $4.5$. This is an ensemble prediction for the calibrated additive response. Measuring the controller repeatedly during a single run would disturb it.

A complementary momentum identity follows from conservation of $n_e$,

```math
i[H,p_e]=2\{(Q_{i+1}-Q_{i+1}^{\rm idle})-(Q_i-Q_i^{\rm idle})\}.
```

Here braces group the expression. Every active change has a physical counterpart in the momentum register. In a fixed flux sector the kinetic energy changes by $2\nu(n_{\rm left}-n_{\rm right})$ when a vertex rises. This supplies the reciprocal effect. An initial superposition of distinct flux sectors can become correlated with the advancing clock. A sector by itself is equivalent to a clock with a diagonal potential. The model makes no uniqueness claim for this representation.

Following the [R74 dressing argument](../../R74/Walk/README.md), map a cut to its data state and its allowed momenta from fixed initial data. Independent available moves have disjoint supports and commute. This identifies each flux sector's clock dynamics, up to a constant, with
$$
H_{\rm cut}=\sum_{j=1}^{35}g_j X_j+\nu\sum_e n_e Z_e .
$$
Here $X_j$ exchanges unequal slopes, with zero on equal slopes. The added potential is bounded but not constant. [Feedback](../Feedback/README.md) proves that perfect final transfer is lost for every balanced two-sign sector and gives a quantitative high-success case.

## 6. The actual meter and the last exchange

The measured field angle is taken at the last bottom vertex, as before. The two scale labels lie on the sides $L=-1$ and $R=1$ at tick 17. The last hop creates the apex at height 18. In that output cut neither side has a permitted clock exchange. Each sits on a monotone slope. Thus $Q_L$ and $Q_R$ kill the whole apex sector. The two complete log scales preserve this sector and restrict to commuting diagonal values. By **apexValue**, the signed comparison there is exactly
$$
G_{\rm out}=F_R-F_L=G+\nu(n_{-1,0}+n_{0,1}).
$$

The spectral response of $2\tanh((F_R-F_L)/2)$ on that sector is the ordinary function of these values. Apply the [R74 differential phase and lookup](../../R74/Meter/README.md) in the output part of the last exchange. The free step retains the two side endpoints, and the old bottom turn is recoverable by the local inverse or can control the first part of the same gate. The two values of $n$ are obtained from the local momenta and directions. Inserting this comparison on the output creates no dependence on a gate still to be determined. $Y_0$ appears in $Q_0$ only, and not in the two side corrections. The reverse hop uses the adjoint. No old word is accessed by the comparison.

The report uses the log difference. Exponentiating two differences containing the noncommuting center separately and then dividing is a different protocol. At the penultimate cut the side corrections need not vanish. The ordering of this read is significant.

With $\nu=10^{-8}$ the maximum extra contrast is $2\cdot10^{-8}$. The meter function is 1-Lipschitz. This fits within the original pre-phase allowance if further normalized shifts are below $4\cdot10^{-9}$. [A tighter calculation](Receiver.md) keeps even the full original $2.4\cdot10^{-8}$ calibration allowance and proves conditional error below $1.70\cdot10^{-18}$. The clock graph after dressing is independent of the meter words in each sector. Thus arrival does not bias their relative weights. Coherent superpositions of sectors are also covered for these records since the preserved flux labels are orthogonal.

## 7. Timing boundaries and tests

The [old padding fails](../Barrier/README.md) for the signed rule beyond $m=18$. A possible change is to put the two end heights at $18-m$ instead of $m-18$, so the largest height is $18-|i|$. The clamped data again stay at the base or reach just their physical cap. This preserves opposite signs at every central exchange. Extend the extra all-idle clock tails along the exterior arc. For example use sites 18 and 19 on the right and −18 and −19 on the left, bouncing each additional clock site between its two specified hosts. Slot registers can be placed on the edge joining consecutive hosts. Assign the price of a bend to the two **distinct** physical edges incident on its host, even if both register slots are located on the same edge. Those edges have opposite signs at fixed base parity. Reduce the common rate until the sum of the incident half-norm bounds fits each price. This modification preserves locality of the algebra on a larger local register. It loses the early readiness advantage. The perfect-transfer obstruction and numerical timing estimates in this edition refer to $m=18$.

[The operator test](check.py) builds an entire smaller clock, both signs of the perturbation, all link and potential matrices and a two-level output. It checks the signed equation including idle terms and verifies the final detector block by direct evolution. At 36 slopes a count by prefix occupations covers all 81,676,217,700 oriented forward transitions. The [receiver](receiver.py) checks the physical readings by a separate computation. These tests support different parts of the argument. No matrix of the full 36-slope space is formed.
