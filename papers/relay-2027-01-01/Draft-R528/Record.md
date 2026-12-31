# When performance forces a local record

**Daniel John Murray · Bounded Observer R528 · Research draft**  
[Exact examples](Examples.md) · [Sharp limiting constant](Sharp.md) · [Independent memories](Pure.md) · [Earlier results](Prior.md) · [Formal scope](Kernels.md)

An observer's memory can be a quantum system with no designated readout. When does good performance guarantee that a record can be read from it anyway? We give a sufficient physical condition, a tight test for absence of information and a counterexample to substituting observed classical behaviour for that condition.

## 1. Six comparisons

A source selects branch zero with probability $a=1-\mu$ and branch one with probability $b=\mu$, both positive. It distributes a finite quantum system to each of two isolated readers. Include every accessible controller, tag, shared resource and clock. Allow arbitrary dimensions, mixed states and joint operations within either laboratory. After distribution choose a fresh uniform edge on a six-cycle. Each reader receives only its question, returns one sign and commits before communication. Retain every answer. Use fixed local binary instruments across branches, with any control by the preparation represented in the distributed state.

Sum the six edge correlations with one sign reversed. Equivalently after local sign changes take the three signed observables of Bob to be $M_1,M_2,M_3$, and those of Alice to be $A_{12},A_{23},A_{31}$. The score on branch $j$ is

```math
Y_j=\sum_{ik\in\{12,23,31\}}\langle A_{ik}(M_i-M_k)\rangle_j,
\qquad Y=aY_0+bY_1 .
```

Each term abbreviates two separate correlations. Win probability is $1/2+Y/12$. The product of the six edge signs is negative. Reflection of the cycle and local relabelling interchange the readers.

**Branch zero assumption for Bob.** The states prepared on Bob's side by Alice's three questions and her answers have a common local hidden state description. They have a decomposition into the same finite ensemble of local states, reweighted by Alice's conditional response probabilities. This is the absence of [steering](https://arxiv.org/abs/quant-ph/0612147) for these settings from Alice to Bob. A separable source suffices in both directions. No such restriction applies to branch one. To infer a record on both sides assume this condition in both directions on branch zero.

Refine the ensemble into normalized pure vectors $v$ and let $m_i(v)=\langle v|M_i|v\rangle$. Alice's conditional means have absolute value at most one. Thus each contribution $y_0(v)$ to $Y_0$ satisfies

$$
y_0(v)\le\sum_{ik}|m_i(v)-m_k(v)|=2(\max m_i-\min m_i)\le4.
$$

The full branch-zero marginal must be the ensemble average. The weaker assumption of a local probability table fails, even if all nine input pairs are measured, as [the counterexample](Examples.md) shows.

Write $r=\sqrt3$, $B=3r$, $g=2-r$, $J=4a+Bb$, $D_0=a(4-Y_0)$, $D_1=b(B-Y_1)$ and $\Delta=D_0+D_1=J-Y$.

## 2. Which system carries the record?

Let $\sigma_j$ denote the normalized state from which the reader must guess the source bit, with minimum error $e$. The guess can use an optimal local measurement before the question. It need never be performed in the game. Denote the full local state by $\rho_j$.

* **Whole lab.** Take $\sigma_j=\rho_j$ and $\eta=1$.
* **Memory alone.** Let $V$ append the same known pure signal on each trial. Require $`\rho_0=V\sigma_0 V^*`$ and $`\rho_1\ge\eta V\sigma_1 V^*`$ with $0<\eta\le1$. The guess uses only the memory. In the original experiment branch zero has signal $|00\rangle$ and branch one has $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$. These pure signals factor from the memories at fixed branch. Locally the second signal is $I/2$, so $\eta=1/2$. Additional entanglement on branch one is allowed.

The whole-lab contract is the special case $V=I$. Fixed apparatus ancillas can be appended throughout. For either contract we prove

$$
\boxed{\displaystyle e^2\le \frac{\Delta}{g^2}\left(\frac{b g}{2}+\frac{2r a}{\eta}\right).}
$$

Always cap $e$ by $\min(a,b)$. For a fair source the bounds are $5.005734\sqrt\Delta$ and $7.012969\sqrt\Delta$ respectively, rounded up. These constants are conservative. The [examples](Examples.md) show the square-root exponent is optimal. For separable memories on both branches a [separate proof](Sharp.md) obtains the exact leading coefficient for the memory. If the memories are independent at fixed branch the [linear bound](Pure.md) survives.

At $\Delta=0$ the branch states on the designated subsystem have orthogonal supports. Projecting onto these supports reads the bit without changing either conditional state, even in the presence of correlations. Both readers can do so and agree. This does not imply that either actually read it, that the remaining state factors, that the record persists afterwards or that a phase between hypothetical source alternatives is preserved. In the original pure-signal experiment orthogonal local memories also suffice for the ideal score by reading the label and using the appropriate signal strategy.

## 3. Proof of the error bound

Dilate binary observables to reflections using the same local embedding and the [block dilation](Prior.md). The embedding preserves the ensemble and state domination. Write $D_{ik}=M_i-M_k$, $S=M_1+M_2+M_3$. Opposite laboratories commute. Noncommutative expansion gives

$$
\sum D_{ik}^2=9I-S^2,\qquad
\sum(D_{ik}-r A_{ik})^2+S^2=2r(BI-\sum A_{ik}D_{ik}) .
$$

In particular $Y_1\le B$. Put $`C_{ik}=(|D_{ik}|-r I)_+`$ by spectral decomposition. Then $0\le C_{ik}\le gI$. Commutation gives $C_{ik}^2\le(D_{ik}-rA_{ik})^2$. Consequently

```math
\sum_{ik}\mathrm{Tr}(C_{ik}^2\,bV\sigma_1V^*)\le2rD_1/\eta .
```

For each normalized branch-zero vector choose the pair attaining the range in section 1. Its operator $C$ satisfies

$$
\langle(gI-C)^2\rangle_v
 \le g\langle 2I-|D_{ik}|\rangle_v
 \le g(4-y_0(v))/2 .
$$

**A trace estimate.** Put $P=a\rho_0$, $`Q=bV\sigma_1V^*`$. They are the weighted alternatives on a common embedding. The optimum error is $`e=(1-\|P-Q\|_1)/2`$, by projecting onto the positive spectrum of $P-Q$. Also $`e\le z=\mathrm{Tr}\,\sqrt P\sqrt Q`$. Indeed set $U=\sqrt P$, $W=\sqrt Q$, $T=U-W$. Test $U^2-W^2=UT+TW$ against the sign of $T$. Cyclicity gives

```math
\|P-Q\|_1\ge\mathrm{Tr}|T|(U+W)\ge\mathrm{Tr}\,T^2 .
```

The last comparison holds in an eigenbasis of $T$ since the sum of two nonnegative diagonal entries dominates their absolute difference.

**Keep the ensemble fixed.** Write $`P=\sum_j v_j v_j^*`$ using the branch-zero columns with all weights absorbed, including $a$. Set $`w_j=\sqrt Q\,P^{-1/2}v_j`$ with inverse zero on the kernel. Then $`\sum_j w_j w_j^*\le Q`$ and $\sum_j\langle w_j,v_j\rangle=z$. Choose $C_j$ from the maximizing pair of each normalized column. The bounds above give

```math
\sum_j\|(gI-C_j)v_j\|^2\le gD_0/2,\qquad
\sum_j\|C_j w_j\|^2\le2rD_1/\eta.
```

For the second inequality sum over all three pairs before applying the trace bound for branch one. No commutation of the three $C$ operators is needed. Splitting each inner product with $gI=(gI-C_j)+C_j$ and using Cauchy–Schwarz twice yields

$$
ge\le gz\le\sqrt{bgD_0/2}+\sqrt{2raD_1/\eta}
\le\sqrt{\Delta(bg/2+2ra/\eta)} .
$$

This avoids the invalid inference from small overlaps of individual vectors to good discrimination of their mixtures.

**Stronger form.** The same bound holds for $`z'=\|\sqrt P\sqrt Q\|_1`$ in place of $e$. In the column argument replace $w_j$ by $\sqrt Q U P^{-1/2}v_j$ for a unitary $U$. The sum of outer products is still bounded by $Q$. Maximize the absolute trace over $U$ using singular value decomposition. Thus the record overlap itself vanishes with the deficit.

## 4. Sharp threshold for no information

Suppose $\sigma_0=\sigma_1$ on one side. Put $m=a+\eta b$, $p=\eta b/m$. Define

```math
u_*=\frac{2(2-p)}{p+\sqrt{p^2+8(2-p)^2}},
\qquad G(p)=4\sqrt{1-u_*^2}\,[(2-p)u_*+p].
```

Then for either reader separately,

$$
\boxed{\displaystyle Y\le K_\eta=mG(p)+(1-\eta)bB .}
$$

For unequal states adding $`\eta b B\,\|\sigma_0-\sigma_1\|_1/2`$ to the right remains valid. This also gives a finite error certificate for fair preparations when the square-root estimate is weak.

**Proof.** On Bob's lab let $H=\sum|D_{ik}|$. Then $`Y_1\le\mathrm{Tr}\,\rho_1 H`$ by opposite-side commutation, and $0\le H\le BI$ by scalar Cauchy–Schwarz on the three expectations and $\sum D^2\le9I$. Split $\rho_1$ into $`\eta V\sigma_1V^*`$ and the positive remainder. Replace $\sigma_1$ in the first part by $\sigma_0$, paying at most $B$ times trace distance within that part. The remainder has mass $1-\eta$.

It suffices to prove $(1-p)y_0(v)+p\langle H\rangle_v\le G(p)$ for every normalized column of branch zero. Choose the pair $ik$ attaining its range. Set $`d=\|(M_i-M_k)v\|`$, $`t=\|(M_i+M_k)v\|`$. Then $d^2+t^2=4$, $y_0(v)\le2d$ and $`\|Sv\|\ge|1-t|`$ by the reverse triangle inequality. The other two differences have squared lengths on $v$ summing to at most $9-d^2-(1-t)^2=4+2t$. Thus

$$
\langle H\rangle_v\le d+\sqrt{8+4t}.
$$

Set $d=2\sin\theta$, $t=2\cos\theta$ with $0\le\theta\le\pi/2$ and $u=\sin(\theta/2)$. The weighted sum is at most $4\sqrt{1-u^2}[(2-p)u+p]$. The derivative has the sign of $(2-p)(1-2u^2)-pu$, giving the claimed optimum $`u_*`$, also checked by the [polynomial factorization](Triangle.lean). Average over the columns. The proof uses actual operator actions on states. It assumes no position coordinates or physical three-space.

The [attaining strategy](Examples.md) establishes sharpness over the stated classes, which include extra shared entanglement on branch one. Only one reader has to be blind. A separate result for [conditionally independent memories](Pure.md) excludes that extra resource.

## 5. What this certifies

At the maximum we can infer two locally decodable copies of a source choice. Their encodings and the dimensions of the readers are free. The inference rests on quantum composition, the comparison cycle, the preparation and the access conditions. A statistical fit to the six answers alone cannot verify those premises. [Study design](Trial.md) separates the proposed test from source verification. [Formal scope](Kernels.md) identifies the parts still proved on paper.
