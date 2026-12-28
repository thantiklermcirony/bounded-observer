# When can the signal learn where it will be read?

**R353 · A finite transport bound and a counterexample one contact shorter**

[Frame calibration](../Inside-R352/Share.md) · [Original experiment](../Source-R352/Late.md) · [Exact checks](reach.py) · [Output](reach.txt)

On each attempt one of two observers is chosen to look at a signal. They want to predict whether they can pass a signal to each other. A source that learns who will look can fool both of them. How well must the choice be isolated?

**In one specified model the answer is exactly seven contacts for a 1% false-pass limit.** Take 23 attempts, with one fresh private bit per attempt, and require 23 hits. Suppose each possible route from the choice to the incoming system must cross seven successive interaction boundaries of limited strength. At the time and strength specified below, the chance of passing when transfer is at most 36% is less than 0.79%. Six boundaries permit a concrete source to pass with probability above 1.11%. These are calculated probabilities for an ideal calibration. No experimental counts were used.

## 1. What silence leaves unresolved

Assume the exact [R352 calibration](../Inside-R352/Share.md) on a common apparatus. In the two frames the corresponding rays $u_k,v_k$ have $|\langle u_k,v_k\rangle|=c$, the same for each $k$. A transfer with reference probability one then succeeds with probability $c^2$.

Announce one corresponding coordinate $k$ before the source prepares the signal. Toss a fair private bit $b$ to choose the observer. The hit test $E_b$ projects onto $u_k$ or $v_k$. If the source state is independent of the choice, the best hit probability is

```math
q_*=\left\|(E_++E_-)/2\right\|=(1+c)/2.
```

Indeed the two-column Gram matrix has eigenvalues $1\pm c$. The normalized sum with phases aligned attains the upper bound. An agreed coordinate uses only one secret bit and can give unit hit probability at $c=1$ with a suitable source. It also gives up the protection of scanning the whole frame. A source on a different orthogonal coordinate can fail every time even at $c=1$.

Three exact failures already occur at $c=0$.

* **Common past.** A common random bit prepares both the selector and its matching signal. The selector is uniform. Switching the selector by an intervention has zero effect on the incoming state. With the original selector every trial hits. This achieves the largest possible hit rate even with all contacts switched off.
* **Conditioning.** Two independent fair bits specify the choice and the prepared ray. Keep only trials where a later comparison says they agree. Both retained marginal frequencies remain fair and every retained trial hits. The comparison is a common effect of the two bits, also called a collider. The same issue arises if the comparison is entered in a history used to select trials.
* **Reuse.** Hide one fair bit for a whole run. A source always sending the first ray has hit probability one half at every trial considered separately. With no feedback the chance of all $N$ hits is $1/2$ instead of $2^{-N}$.

No restriction on subsequent transport can repair an unrestricted common past. The positive result specifies the initial condition separately.

## 2. A local model with an explicit clock

Condition on the full recorded past at the start of an attempt. A classical setting register at layer zero has distribution $\pi_b$ and is in product with **all** active processing degrees of freedom. The latter have an arbitrary joint state $\rho$ on finite tensor factors numbered $1,\ldots,D$, including the source, its memory and the incoming signal. They may already be entangled with one another. A conserved control register implements the branches below. This assumption rules out overwriting the choice by a signal returning to the selector.

Use $\hbar=1$. Between choosing and committing the incoming system, allow time $T$ and a piecewise continuous Hamiltonian

$$
H_b(t)=\sum_{r=1}^{D} h_r(t)+V_{1,b}(t)+\sum_{r=2}^{D} V_r(t).
$$

Each $h_r$ acts inside one layer. Only the first layer sees the choice directly, through $V_{1,b}$. Each $V_r$ for $r\ge2$ acts on layers $r-1,r$. The operator norms of these interactions are bounded by $J_r(t)$ uniformly in the branch, after removing irrelevant scalar terms. The $h_r$ may be arbitrarily fast and common across settings. At commitment the trusted reader takes the terminal signal and applies its specified projection $E_b$, acting as identity on any spectator factors. The subsequent intentional routing to the reader cannot alter the delivered state before this test.

A layer can collect many sites of an interaction graph. The strength bound is on the **total** interaction across each cut. A short path through a controller, relay, stray field or record must be included. There is no embedding, ruler, angle in physical space or assumed light speed. The factorization, contact pattern, timing, norm bounds, fresh input and reader are physical assumptions. This construction does not derive them from the finite representation theorem.

## 3. Bound on a setting-dependent hit

For any finite family of such tests let $`q_*=\|\sum_b\pi_b E_b\|`$. Write $`[x]_+=\max(x,0)`$ and define

```math
\Delta=2^{D-1}\int_{0<t_1<\cdots<t_D<T}
\prod_{r=1}^{D} J_r(t_r)\,dt_1\cdots dt_D .
```

**Claim.** The conditional hit probability obeys

```math
p\le Q(q_*,\Delta)=
\cos^2\!\left([\arccos\sqrt{q_*}-\Delta]_+\right).
```

For constant common cap $J$, one may take $\Delta=(2JT)^D/(2(D!))$. There is exactly zero influence if the contact windows admit no time-ordered route of positive measure. Reversing a sequence of disjoint pulses across successive cuts gives an example for $D>1$. Under simultaneous interactions a small tail can remain.

**Proof.** Fix $b$. For $1\le r\le D$ let $F_r(s)$ be the terminal test $E_b$ pulled back from $T$ to $s$ under just the dynamics internal to layers $r,\ldots,D$. Omit the choice term in every such pullback. Set $`C_r(s)=\|[V_r(s),F_r(s)]\|`$, taking $V_1=V_{1,b}$. Since $F_D$ is a projection, subtracting $I/2$ gives $C_D(s)\le J_D(s)$.

To compare $F_r$ and $F_{r+1}$, propagate $F_{r+1}(u)$ back from $u$ to $s$ under the dynamics of layers $r,\ldots,D$. As $u$ runs from $s$ to $T$, the endpoints are $F_{r+1}(s)$ and $F_r(s)$. The derivative is a unitary conjugate of $i[V_{r+1}(u),F_{r+1}(u)]$, since the extra local $h_r$ commutes with $F_{r+1}$. Thus

```math
\|F_r(s)-F_{r+1}(s)\|\le\int_s^T C_{r+1}(u)\,du,\qquad
C_r(s)\le 2 J_r(s)\int_s^T C_{r+1}(u)\,du .
```

The second inequality uses disjoint support of $V_r$ and $F_{r+1}$. Iteration gives a common pointwise majorant $K(s)$ on $C_1(s)$ with integral $\Delta$.

Let $\rho_b(s)$ be the actual state at $s$. The hybrid probability $p_b(s)=\mathrm{Tr}(\rho_b(s)F_1(s))$ uses actual evolution until $s$ and choice-free evolution afterwards. Its derivative is the expectation of $i[V_{1,b}(s),F_1(s)]$. This commutator has only off-diagonal blocks with respect to the projection. Splitting a purification into the two orthogonal parts gives

$$
|p_b'(s)|\le 2 K(s)\sqrt{p_b(s)(1-p_b(s))}.
$$

Average over $b$. Cauchy–Schwarz gives the same inequality for $p(s)=\sum_b\pi_b p_b(s)$. Hence the change in $\arcsin\sqrt{p(s)}$ is at most $\Delta$. At endpoints zero or one apply the derivative bound to $(p+\epsilon)/(1+2\epsilon)$ and take $\epsilon$ down to zero. At $s=0$ a common evolution acts on the same input in every branch, so $`p(0)\le q_*`$. At $s=T$ one has the actual hit probability. This proves the claim.

**Observable leakage.** For each branch apply the angle estimate to any terminal projection compared with the same projection under the choice-free evolution. The change in probability is at most $\sin(\min(\Delta,\pi/2))$ by the difference of two squared sines. Maximizing over projections selects the positive spectral subspace of the state difference, giving the same bound on trace distance. Averaging these distances over the classical blocks bounds the joint distance of setting and delivered system from $\pi$ times the choice-free terminal state. The hit bound above retains more information about the calibrated tests.

**Back action and shortcuts.** If a further Hamiltonian $W(t)$ can flip the control or bypass a cut and $`\int_0^T\|W(t)\|\,dt\le\omega`$, replace $\Delta$ by $\Delta+\omega$. Include the register in the system and use the joint projection $\sum_b |b\rangle\langle b|\otimes E_b$. Interpolate from the ideal to actual evolution as above, now bounding the extra commutator by $`\|W\|`$ by centering the projection. The extra change in angle is at most $\omega$. This concerns the final joint event with a specified readout. It gives no guarantee conditioned on a rare control value. An unbounded bypass can destroy the test.

## 4. A source approaching the bound

For the binary test put $\phi=\tfrac12\arccos c$, so $`q_*=\cos^2\phi`$. On the two-ray span take Pauli matrices $X,Y,Z$ and choose the hit projections

```math
E_b=(I+cY+b\sqrt{1-c^2}\,Z)/2,\qquad b=\pm1.
```

They have the required overlap. For a full $n$-coordinate apparatus tensor these rays with the announced coordinate and keep that factor fixed. Applying the same reference gates on the coordinate factor realizes the R352 frame relation.

For $D=1$ start on the positive $Y$ ray and drive with $bJX$ until time $T$ or $\phi/J$, whichever comes first. This attains the bound exactly. For general $D$ use one qubit per layer and let

$$
H_b=bJX_1+\sum_{r=2}^{D} J Z_{r-1} X_r,\qquad
|\psi_0\rangle=e^{iH_0T}|{+Y}\rangle^{\otimes D}.
$$

Here $H_0$ sets the first coefficient to zero. The source can perform this inverse common evolution before the choice. Its preparation costs time and control and requires no knowledge of the sign.

For a direct verification use strings $A_0=Y_1\cdots Y_D$ and $A_j=Z_j Y_{j+1}\cdots Y_D$ for $1\le j\le D$. Set $s_1=b$ and $s_2=\cdots=s_D=1$. The Pauli commutators give

$$
i[H_b,A_j]=2J(s_j A_{j-1}-s_{j+1} A_{j+1}),
$$

omitting terms outside $0,\ldots,D$. Indeed the two neighbouring terms give the displayed contributions, and every other term anticommutes on zero or two sites. Call the real skew matrix acting on the expectation column in this equation $B_b$. Rotating the last qubit about $X_D$ so $Z_D\mapsto Y_D$ and $Y_D\mapsto-Z_D$ leaves the Hamiltonian invariant and gives a second set of strings obeying the same equation. Before inverse preparation their expectation columns are respectively $e_0$ and $e_D$. With $B_0 e_0=0$ one obtains

```math
z_b=e_D^\top e^{B_bT}e_0,\qquad
y_b=e_D^\top e^{B_bT}e^{-B_0T}e_D,\qquad
p_b=(1+c\,y_b+b\sqrt{1-c^2}\,z_b)/2 .
```

To reach index $D$ from zero in the first series takes at least $D$ steps. There is one shortest path. In the second expression a term differing from the common evolution must cross the first edge and return to $D$, requiring at least $2D$ steps. Thus $z_b=b(2JT)^D/D!+O((JT)^{D+2})$ and $y_b=1+O((JT)^{2D})$. At fixed $D$ and $0\le c<1$,

```math
p_b=q_*+\sqrt{1-c^2}\,\Delta+O((JT)^{D+1}).
```

This equals the expansion of the upper bound to the first nonconstant term. The power and coefficient are both necessary under these assumptions. The calculation leaves room for a tighter finite-time bound when $D>1$.

## 5. From one attempt to a decision

Require the fresh input condition and all bounds after every prior recorded history of nonzero probability. A supply of independent unused registers protected until their assigned trials suffices. The rest of the system can adapt to all previous results. If every conditional hit probability is bounded by $q$, the count in a predeclared $N$ attempts is dominated by $\mathrm{Binomial}(N,q)$. Generate the next hit by comparing a fresh uniform number to its conditional probability and draw any other records conditionally. Comparing the same number to $q$ gives a dominating Bernoulli variable on every path. Count absences as misses and keep every attempt.

A conditional initial trace distance $\eta$ from the specified independent input at each history permits $q=\min(1,Q+\eta)$ by the event probability bound. A different guarantee applies if only the **whole initial experiment** is within trace distance $\eta$ of an ideal initial experiment with the required fresh supply. With identical physical processing of the two inputs, add $\eta$ once to the final pass probability bound. The whole pass decision pulls back to a single effect between zero and identity. This avoids claiming that conditioning on a rare transcript preserves closeness.

**Binary protocol.** Set $c_0=3/5$, $JT=1$, no bypass and exact initial conditions. Under $c\le c_0$ one has $`q_*\le4/5`$. On seven boundaries, $\Delta=4/315$. At this null endpoint $\sin\phi=1/\sqrt5$, so $\Delta<\phi$ and

$$
Q(4/5,\Delta)\le (2+\Delta)^2/5 .
$$

Raise this rational upper bound to power 23 to obtain less than 0.007898. On six boundaries the explicit chain at $c=c_0$ gives $p_b>0.82239589$ for either sign. Independent repeats give an all-hit probability above 0.011139. Shorter chains in this class can group the last layers together, since internal terms have no cap. Longer chains have smaller $\Delta$. Seven is therefore the smallest sufficient number **for this decision, time, interaction cap and model class**. No spatial length is implied. The all-hit rule is fragile to missed detections and a poorly aimed source. Calibration costs and uncertainty must be evaluated separately.

**Original eight settings.** For the 530-of-2,400 test in [Late](../Source-R352/Late.md), use $`q_*=1/5`$ at the same null endpoint. Nine boundaries suffice. The rational upper bound $(1+2\Delta)^2/5$ on the conditional probability gives a binomial upper tail below 0.007551. No minimality claim is made for that schedule.

[The script](reach.py) checks the Pauli reduction by direct multiplication through ten layers and uses exact fractions for every threshold comparison. With $JT=1$, the skew generators times $T$ have spectral norm at most 4 by their row and column sums. A Taylor sum through degree 48 has norm error at most $R=4^{49}/(49!(1-4/50))$ by a geometric tail. Orthogonality bounds the product error by $2R+R^2$. The reported decimals in [the output](reach.txt) are rounded.

## 6. What this supplies to the programme

The experiment now asks for a bounded time-integrated interaction across specified contacts. It tolerates small physical leakage and gives an explicit failure one step below a sufficient design. A source of fresh settings, a verified coupling budget and a reliable record of every attempt remain necessary inputs to this argument. It gives neither an absolute light cone nor a derivation of initial independence from locality. The distinction matters even if a continuum cone can be reconstructed by separate arguments.

This is a finite application of the Lieb–Robinson approach. For the relation to leakage and correlation growth see [Bravyi, Hastings and Verstraete](https://arxiv.org/abs/quant-ph/0603121). Related path-counting and early-time bounds appear in [Chen and Lucas](https://arxiv.org/abs/1905.03682) and [Wang and Hazzard](https://arxiv.org/abs/1908.03997). The argument above spells out the constants, experiment and source used here. It is a paper derivation with arithmetic checks, pending independent review.
