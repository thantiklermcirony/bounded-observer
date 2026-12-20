# How much recoil can a finite instrument hide?

[Transfer access](TransferAccess.md) · [Energy transport](EnergyTransport.md) · [Rest reversal](Reversal.md) · [Exact checks](RecoilBox.py) · [Results](RecoilBox.txt)

Two particles leave a slight mismatch in energy. A small internal store accepts the difference. Repeat the same exchange with the store one level higher. If a change of observer turns each small transfer into a large one, eventually the store must cover more than its entire range in that observer's readings. This gives a quantitative test even if nobody knows how the observer labels the intermediate states.

**[P]** In a finite exchange model a bounded range of readings gives a sharp test on paths. A store that accepts enough repeated transfers forces preservation of continuum elastic balances. A second construction uses a fixed list of reference transfers to force an affine change of the entire energy and momentum table. Both constructions require accessible internal states and a common assignment of labels. Neither follows from finite memory alone.

## 1. A finite test that includes every apparatus state

Give a free state $p$ the additive label $Q(p)=(E(p),p)$ with $d$ momentum components. Use totals for lists of free states. Fix units on each component, and use the largest absolute component as the error norm. This chooses tolerances without specifying angles or a physical distance.

Consider a finite directed graph of internal apparatus states. An edge $e:u\to v$ denotes a reversible contact $(A,u)\leftrightarrow(B,v)$ where $A,B$ are free lists with the same species counts. Include the reverse edge. Require exact conservation in the original table, with $Q(A)-Q(B)=b(v)-b(u)$, where $b$ is the apparatus label. Include every changing control, spectator, record and source in the inventory. Two occurrences of the same vertex must really have the same transformed label. A hidden counter that changes this label needs its own vertices.

Fix a comparison of observers. Each free state has one transformed label independent of its partners. Write $a_e=Q'(A)-Q'(B)$, with $a_{\bar e}=-a_e$. Can any single assignment $F$ of transformed apparatus labels of diameter at most $D$ account for every transfer with residual at most $\epsilon$? We allow arbitrary real coordinates in this test, with independent component tolerances. Additional constraints on the spectrum of the apparatus would further restrict the answer.

**[P] Path test.** Such an assignment exists if and only if every directed walk $w$ satisfies

```math
 \left\|\sum_{e\in w}a_e\right\|_\infty\le D+\epsilon |w|. \tag{1}
```

Necessity follows by adding the errors $a_e-F(v)+F(u)$. For sufficiency take each coordinate separately. Give the edge scalar weight $a_{e,i}-\epsilon$. Let $F_i(v)$ be the supremum of the weights of all walks ending at $v$, starting anywhere, including the empty walk. By (1) it lies in $[0,D]$. Extending a walk by one edge gives $F_i(v)\ge F_i(u)+a_{e,i}-\epsilon$. The reverse edge gives the other inequality. This proves the assertion. A positive weight cycle permits unbounded sums. Otherwise deleting loops cannot lower a walk's weight, so a maximum occurs on a simple path. The criterion is finite.

In particular the same free conversion along $M$ successive edges requires

```math
 \|Q'(A)-Q'(B)\|_\infty\le D/M+\epsilon . \tag{2}
```

On a simple ladder the bound is sharp. In each coordinate clip the desired step to the interval $[-D/M,D/M]$ and use the resulting constant increments for $F$. No smoothness of $F$ was required. The diameter $D$ must be bounded in the **second** comparison. The original store's capacity alone need not bound it. A fixed box into which all compared levels must map is one sufficient condition.

## 2. One scalar store can test a missing collision

In [Transfer access](TransferAccess.md) the two pairs $A,B$ have identical total momentum. Their energy difference $\delta$ is nonzero and tends to zero. Let an apparatus have $M+1$ levels with the same original momentum and energies $b_0+j\delta$, $0\le j\le M$, choosing $b_0$ to keep energies positive. Every conversion $(A,j)\leftrightarrow(B,j+1)$ conserves both totals. With available energy width $W$, take $M=\lfloor W/|\delta|\rfloor$ if this is at least one. No momentum reservoir is needed in this comparison.

The proposed reversal of the pairs produces a first momentum difference tending to $15/16$. Thus for bounded transformed momentum range and $\epsilon\to0$ the reversal fails on at least one augmented contact. For the explicit family in that note, $t=(N+1)/N$, $m$ is the largest even integer with $t^m\le2$ and $c_j,s_j=(t^j\pm t^{-j})/2$ in that order. Then

$$
 |\delta|=2[(c_m-1)(c_1-1)+s_ms_1],\qquad
 a_x=2s_{2m}(c_m-1).
$$

Since $N s_1\to1$, $N(c_1-1)\to0$ and $s_m\to3/4$, a fixed positive $W$ gives $M/N\to2W/3$. The calculation leaves the earlier finite failure intact. It asks whether the extra store and contacts can be built. With only the original small meetings every separate index multiset is conserved. A store assembled solely from those constituents and returned exactly cannot supply this missing transfer for free.

For example set $W=D=1$ and test only the first transformed momentum. At $N=16$ a twelve-step ladder needs residual at least 0.4972 per step. At $N=32$ a twenty-two-step ladder already needs more than 0.81. These values are bounds on allowed relabellings of the enlarged model. They are not instrument data.

**[P] Continuum implication with a momentum lattice.** On each compact patch let a common momentum grid of step $h$ fill the patch and a margin for rounding. Suppose the sampled free energies differ from a smooth limiting table by at most $\eta$. On that margin take the limiting energy Lipschitz constant $K$ in the error norm. Consider an exactly balanced continuum pair $p,q\leftrightarrow r,s$. Round the first three independently to nearest grid points. Set the fourth equal to the incoming total momentum less the rounded third. Its error is at most $3h/2$. The resulting pair totals agree exactly in momentum and their energy mismatch has magnitude at most

$$
 B=3Kh+4\eta .
$$

Assume each such rounded transfer is available on a ladder of length at least $\lfloor W/B\rfloor$ with $B>0$ and $W\ge B$. For zero mismatch an available direct contact with unchanged apparatus suffices. The estimate applies to each target separately. Only finitely many levels are needed on a finite grid, possibly different for different pairs. If the changed free labels differ from a limiting assignment by at most $\zeta$ at each sampled point and that assignment has Lipschitz constant $K'$ on the same patch, the continuum pair discrepancy is bounded by

$$
 \frac{D}{\lfloor W/B\rfloor}+\epsilon+3K'h+4\zeta . \tag{3}
$$

Indeed (2) bounds the sampled discrepancy, and rounding and the four changes to the limiting labels give the remaining terms. With fixed positive $W$, bounded $D$ and $h,\eta,\epsilon,\zeta$ tending to zero, all the continuum balances survive. The same argument covers mixed pairs sharing a grid. A contact confined to a fixed number of levels gives no vanishing $D/M$ estimate. Imposing exact free-pair equality first can omit every proposed near balance. Access to small exact transfers **including** the store is the added physical condition.

## 3. A fixed calibration without a common grid

A second test permits a store to accept both energy and momentum. It works on arbitrary real tables and even dispenses with an assumed smooth limit of the transformed free labels.

Choose $k=d+1$ independent reference differences $r_i=Q(a_i)-Q(a_0)$ using one species. For a target difference $\delta=Q(p)-Q(p_0)$ within a species, write $\delta=\sum_i x_i r_i$. A prime denotes the corresponding difference of transformed free labels. Define the linear map $L$ by $`Lr_i=r'_i`$. Assume the following exact original contacts exist, with the same comparison of all their apparatus states.

1. Test each single reference transfer somewhere in the apparatus. Then $`\|r'_i\|_\infty\le D+\epsilon`$.
2. Starting at a level $b_0$, repeat $M$ rounds. In round $j$ deposit $\delta$, then withdraw $n_{ji}$ copies of each reference transfer in turn, where

$$
 n_{ji}=\lfloor jx_i\rfloor-\lfloor(j-1)x_i\rfloor.
$$

Negative withdrawals are deposits. Each contact exchanges one free state for another of the same species. The level after round $j$ is $b_0+\sum_i(jx_i-\lfloor jx_i\rfloor)r_i$. Before the withdrawals the coefficients relative to $b_0$ have magnitude at most $1+|x_i|$. Each withdrawal changes one coefficient monotonically to its final fractional part. Thus all visited levels lie within radius $`\sum_i(1+|x_i|)\|r_i\|_\infty`$ of $b_0$. Choose its energy high enough for positive levels. The number of contacts for the target is at most $M C_x$ with $C_x=1+\sum_i\lceil |x_i|\rceil$. The finite store can contain exactly the partial sums, plus levels for the reference tests. No rational approximation of a conserved quantity is needed.

**[P] Calibration bound.** Applying (1) to this path gives

```math
 \begin{aligned}
 \left\|M\delta'-\sum_i\lfloor Mx_i\rfloor r'_i\right\|_\infty
 &\le D+M C_x\epsilon ,\\
 \|\delta'-L\delta\|_\infty
 &\le \frac{D+\sum_i\|r'_i\|_\infty}{M}+C_x\epsilon . \tag{4}
 \end{aligned}
```

The second line uses the fractional remainders. With the same references for several species the fitted linear part is common. Each species may have its own offset. The store may need many more levels to test all targets. Its charge width on a fixed compact patch stays bounded if the reference differences stay bounded and uniformly independent. This width does not control the precision with which the levels must be made.

**A finite exact option.** When all differences are multiples of a common mesh $q$ in chosen units, take two copies of a rectangular store on that mesh. Permit elementary neutral exchanges $(b+qe_i,c)\leftrightarrow(b,c+qe_i)$ for any allowed base levels $b,c$ in the two copies. Here $e_i$ denotes a coordinate unit. Assume the compared labels of the two copies add and are independent of each other's state. At zero residual the increment in copy one equals that in copy two, independently of $b,c$. Each copy therefore has the form $Lb+f$ with a common linear part. Within a species, permit contacts $(p,b)\leftrightarrow(p',b+Q(p)-Q(p'))$ on a connected tree of free levels, using levels in one copy. Exact preservation forces $Q'(p)-LQ(p)$ to be constant along the tree. This argument needs the elementary exchanges. A register with an unused dense spectrum supplies none of them.

## 4. What a reversal would then force

Use the calibration in section 3 on increasingly dense samples of the graph $Q(p)=(E(p),p)$ over the full momentum space. Let the sampled tables converge uniformly on compact patches. Use the same reference points up to convergent sampling. A strictly convex graph has affinely independent points spanning the label space, since otherwise the graph would lie in an affine hyperplane. Take such a limiting reference simplex. For each fixed comparison assume bounded $D$, $M\to\infty$, $\epsilon\to0$ for the tests on each compact patch, and bounded transformed label at one base point. The comparison and the reference table must be common across overlapping patches at each refinement.

The reference matrices then have bounded inverses. The first test of section 3 bounds $L$. The base point bounds the translation $c=Q'(p_0)-LQ(p_0)$. Pass to a convergent subsequence of these finite matrices and offsets. By (4), on every compact patch the changed labels along that subsequence converge to $L_\infty Q(p)+c_\infty$. If each changed label is on the same limiting shell up to vanishing error on bounded sets, the limiting affine map sends the graph into itself. This last premise can be supplied by relabelling within the same convergent free tables. No uniqueness of the subsequence is needed.

To recover the local reversal at a rest point, require that the sampled rest state tend to that point and be fixed to vanishing error. Take a basis of momentum directions $u_i$ and test offsets from the sampled rest state of size $t u_i+o(t)$ for $t\to0^+$. Require their **changed momentum differences** to be $-t u_i+o(t)$. Let the original table errors and the bound in (4) both be $o(t)$ on this patch. Subtract the two affine estimates and divide by $t$. Differentiability of $Q$ gives the negative identity on the momentum tangent coordinates. Membership in the same graph supplies the energy derivative too.

Thus if such comparisons are available at **each** rest point, they yield the reversals of [Rest reversal](Reversal.md), with elastic balances preserved by the affine maps themselves. For example on a unit sequence of scales one may take grid error and label errors of order $h$, $M$ of order $1/h$ and $t=\sqrt h$. Taking a kick smaller than the available errors would lose the tangent test. Under the remaining assumptions in that paper, including dimension at least two, a full $C^5$ graph with positive definite Hessian and bounded slopes, its massive shell conclusion follows. A finite data set by itself does not impose the full graph or all rest points.

## 5. What the contact costs

An explicit finite device realizes the charge accounting. At one site allow a register with the listed levels and two distinct free configurations in distinguishable lanes per contact. A stored instruction selects which ordered free conversion to use. For that instruction swap the basis states $|A,b\rangle$ and $|B,b+\delta\rangle$ whenever both levels are present, leaving unlisted states fixed. Use separate instructions for conflicting edges. If duplicate levels have identical labels, keep their internal state indices and specify the swaps by those indices. Instructions can stay fixed with degenerate labels in both comparisons. Any changing instruction or record carrying transformed charge must be included in the graph of section 1. Reusing a vertex cannot silently reset such a record.

These disjoint transpositions give a Hermitian unitary $U$. They preserve all original additive totals exactly. Let $H_0$ be the nonnegative diagonal free energy of all occupied states including the store. For $g>0$ use the autonomous Hamiltonian

$$
 H=H_0+g(I-U).
$$

Since $[H_0,U]=0$, a contact at $\tau=\pi\hbar/(2g)$ implements $U$ up to the free phase. On a swapped input, reading at $\tau+u$ gives transfer probability $\cos^2(gu/\hbar)$ under the usual quantum read rule. The interaction spectrum is contained in $`\{0,2g\}`$. This is a finite-duration exchange without a drive. The free energy and full Hamiltonian are distinct conserved observables. A local read of the output occupation suffices in the model. The device oscillates back, so a persistent readout takes further resources.

The graph compares allowed transitions. A walk can combine different preparations using the same labels. To run many exchanges in a single closed trial, supply all incoming lanes, an internal schedule and memory, and include any residual recoil of that equipment. One may preload a distinct incident lane per contact and serialize the charge-preserving swaps with the [internal cursor](InsideRig.md). The particle count and clock size then grow with the walk. Bounded capacity for the **store** is not a uniform bound on that entire laboratory.

This construction assumes the matching levels, exact control of their couplings, and identifiable free configurations. It supplies neither a momentum generator for the apparatus nor spatially separated incoming and outgoing wave packets. A label called momentum on a stationary register still needs a transport interpretation. Even an energy-only ladder needs level spacing and individually accessible channels as the grid is refined. The norm of a resonant swap places no bound on the resources needed to prepare or distinguish its levels. Deriving these contacts from a single moving material with local dynamics remains open.

**[H] Experimental loss condition.** For a specified complete apparatus inventory, bound the second observer's capacity independently, and calibrate per-edge errors including uncertainties in all free readings. A walk violating (1) even at the most favourable allowed errors excludes a common, bounded additive assignment for that comparison. A passing graph only certifies the stated consistency of the readings. Missing contacts, changing reference frames or omitted stores change the hypothesis.

[RecoilBox.py](RecoilBox.py) uses exact finite arithmetic to test the sharp walk criterion, a missing recoil, the reference paths and the two-copy calibration. The computations are model checks. No measured collision rates enter.
