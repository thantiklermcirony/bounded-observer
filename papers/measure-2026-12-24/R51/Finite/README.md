# How much radiation has been captured? A sharp finite-data test

**R51 · Expansion with a permanent, pressureless store**  
[Exact rational checks](check.py) · [Results](results.txt)

Suppose three expansion readings at scales $1,2,3$ give transformed values $1,5/4,7/4$. By scale two, the material might have absorbed **one quarter** of the original radiation budget. It might equally have absorbed **three quarters**. Both extremes produce the same three readings. The construction below finds the exact limits, including whether an endpoint is physically attained within this model.

The first test uses only the slopes joining consecutive observations. A second test distinguishes a capture just before the requested scale from one exactly at it. A third tests whether smooth capture could give the same data.

## 1. Observation law and scope

Take strictly increasing scale $b\ge1$, $h=H/H_0>0$, a specified reference contribution and

```math
 R(b)=b^4\left[h(b)^2-(1+b^{-3})^2\right]
     =\lambda+\int_{[1,b]}(b/y-1)\,dM(y).
 \tag{1}
```

Here $\lambda=R(1)\in[0,1]$ is the initial normalized radiation budget. The upper limit one is a choice of range. $M$ is a nonnegative measure with total at most $\lambda$. A capture of size $m$ at scale $y$ subtracts $m$ from radiation and adds $m/y$ to the rest-energy coefficient. The subsequent redshift factors are $b^{-4}$ and $b^{-3}$, respectively. We assume no release, no further pressure from the store and no other unknown contribution to (1).

Write $M_-(t)=M([1,t))$, $M_+(t)=M([1,t])$ and $U_\pm$ for the same integrals of $dM(y)/y$. Let $L_\pm=\lambda-M_\pm$ be remaining radiation. Thus $M$ measures the consumed budget, while $U$ measures what was stored after accounting for the scale of capture. In the notation with radiation fraction $q$, $L=\lambda q$ when $\lambda>0$.

The hinge $`(b/y-1)_+`$ is continuous and convex. Its one-sided derivatives are bounded by one. Integration gives

```math
 R'_\pm(t)=U_\pm(t),\qquad
 L_\pm(t)=R(t)-t U_\pm(t),\qquad
 M(\{t\})=t[U_+(t)-U_-(t)] .
 \tag{2}
```

At $1$ define $U_-(1)=0$. An impulse right at the observation changes the slope and leaves the value unchanged. The full curve recovers $`dM=b\,dR'`$ in the interior with initial atom $`R'_+(1)`$. Finite readings generally leave several histories possible.

For measured intervals of $h$ at known scales, first intersect with the positive branch and apply the increasing transformation in (1) to the endpoints. The results below use closed intervals of $R$. Each reading at one scale constrains the same value. If several sign preparations are predicted to share an expansion curve, pool their readings and intersect overlapping constraints at repeated scales. This tests the existence of one common curve. It cannot establish which message was present. Additional jointly linear error constraints on the transformed readings may also be imposed.

## 2. Exact finite feasibility

Insert scale one even if unobserved. Order the distinct nodes $`1=b_0<\cdots<b_n`$. Let $r_i$ be the observed value or a variable in its allowed interval, with $r_0=\lambda$. For an unmeasured node one can use $0\le r_i\le b_i$, since $R(b)\le b\lambda$. Define

```math
 D_{-1}=0,\qquad D_i=\frac{r_{i+1}-r_i}{b_{i+1}-b_i}\quad(0\le i<n),
 \qquad D_n=\frac{r_n}{b_n}.
```

**Finite feasibility theorem.** A compatible history exists exactly when there are allowed values with $0\le r_0\le1$ and
$$
 \boxed{D_{-1}\le D_0\le\cdots\le D_n.}
 \tag{3}
$$
With intervals these are linear constraints. The final inequality tests the remaining radiation budget. For instance $1,1,2$ at $1,2,3$ is increasing and convex but its last secant $1$ exceeds $2/3$.

**Proof.** The secants are averages of the nondecreasing slope $U$. The last secant is at most $U_-(b_n)\le r_n/b_n$ by (2). Conversely, set $w_i=D_i-D_{i-1}$ for $0\le i\le n$. Put mass $b_i w_i$ at each node. The resulting curve linearly interpolates all readings and
$$
 \sum_{i=0}^n b_iw_i=b_n D_n-\sum_{i=0}^{n-1}(b_{i+1}-b_i)D_i=r_0.
$$
One may omit the last mass and leave that much radiation unabsorbed. This works even when the only node is $1$.

## 3. Exact one-sided bounds at any scale

Insert the requested scale $t=b_k$ as a node with a free value if needed. Keep (3). Write $A=D_{k-1}$, $B=D_k$. Introduce two variables $u=U_-(t)$ and $v=U_+(t)$.

**Query theorem.** The following conditions together with (3) describe every attainable joint value of the observations and the two slopes,
$$
 A\le u\le v\le B,\qquad u=0\ \text{if }k=0 ,
 \tag{4}
$$
with just two boundary rules,

```math
 \begin{aligned}
 k>0,\ A=D_{k-2}&\ \Longrightarrow\ u=A,\\
 k<n,\ B=D_{k+1}&\ \Longrightarrow\ v=B .
 \end{aligned} \tag{5}
```

Use a rule only if its index condition holds. For the first interior node $D_{-1}=0$ applies. For the penultimate node $D_n=r_n/b_n$ applies. The outputs $L_\pm,M_\pm$ and the size of an impulse at $t$ are affine functions by (2).

**Necessity.** The secants bound the one-sided slopes. On the preceding interval the slope is at least $D_{k-2}$. If its average equals that lower bound it is constant there, forcing $u=A$. The same argument with the upper bound $D_{k+1}$ applies on the following interval. A terminal budget bound works as an upper bound throughout the last interval.

**Sufficiency.** Away from the two adjacent intervals use straight interpolation. Every upward slope change $\delta$ at $y$ costs mass $y\delta$.

* On the left, start at slope $J=D_{k-2}$ at $b_{k-1}$. If $A>J$, jump to $u$ at
  $$
   y_-=t-(t-b_{k-1})\frac{A-J}{u-J}\ \in[b_{k-1},t).
  $$
  Its average slope over this interval is $A$. If $A=J$, keep that slope. When $k=0$ there is no left interval.
* At $t$ jump from $u$ to $v$.
* On the right, end at slope $C=D_{k+1}$. If $`B<C`$, jump from $v$ to $C$ at
  $$
   y_+=t+(b_{k+1}-t)\frac{C-B}{C-v}\ \in(t,b_{k+1}].
  $$
  This gives average $B$. If $B=C$, keep that slope. When $k=n$ keep slope $v$ thereafter.

This nondecreasing slope integrates to each requested value. If the terminal node lies beyond $t$, one can finish at $D_n$ using any required last jump there. If the terminal node is $t$, (4) already gives $v\le r_n/b_n$. The final intercept $r_n-b_n U_+(b_n)$ is nonnegative, which by (2) is exactly the budget constraint. Only finitely many impulses were needed.

## 4. Sharp optimization including endpoint status

For any linear quantity first form the closed polytope given by (3) and (4) and the input constraints. Each rule in (5) has form $g=0\Rightarrow j=0$ for nonnegative affine $g,j$. For example the left rule uses $g=A-D_{k-2}$ and $j=u-A$.

1. If the maximum of a rule's $g$ is zero, intersect with the face $j=0$. Repeat until no new face is forced. An empty set means infeasibility.
2. Otherwise the surviving polytope is the **closure** of the exact feasible set. For each unforced rule take a feasible point of the polytope with its gap $g>0$. Their average satisfies all unforced gaps strictly. Mixing an arbitrarily small amount of this average into any point satisfies every rule. If all rules were forced, all surviving points already qualify.
3. Minimize or maximize the quantity over that polytope. To check whether an extreme is attained, restrict to its optimizing face and run step 1 again. A nonempty result supplies an exact witness by step 2. An empty result gives an open endpoint. The exact feasible set is convex, since a nonnegative gap can vanish in a strict convex combination only when it vanishes in both terms. Thus every intermediate value is realized.

This method also works with extra exact conditions on $u,v$ or their affine outputs. It preserves correlations among the unknown readings, including the common value of $\lambda$. Independently combining separately optimized limits can give impossible budgets.

**A required radiation reserve.** If at least $\rho\ge0$ must remain at the final node, use $D_n=(r_n-\rho)/b_n$ throughout. Equivalently subtract $\rho$ from all values and the initial budget, leaving every interior slope unchanged. For strict positivity with no specified floor, use a variable $\rho$ and impose $\rho>0$. This is one more rule in step 1 with $g=\rho$ and $j=1$, alongside $\rho\ge0$. Holding the reserve beyond the final node then preserves positivity. In particular, if the physical coupling cannot reach zero, an endpoint requiring full depletion belongs only to the enlarged measure model.

## 5. A direct answer inside a gap

For exact feasible data with known $\lambda$, suppose $`a<t<c`$ with $a,c$ successive measured scales, including scale one. Let $J$ be the preceding secant or zero if $a=1$. Let $C$ be the following secant or $R(c)/c$ if $c$ is last. Put $\ell=t-a$, $r=c-t$, $G=R(c)-R(a)$. Define

```math
 m=\max\{J,(G-Cr)/\ell\},\qquad
 p=\min\{C,(G-J\ell)/r\}.
```

For both sides of the query, the closed envelopes are

```math
 \boxed{\begin{aligned}
 m&\le U_\pm(t)\le p,\\
 \lambda-R(a)+a m&\le M_\pm(t)\le\lambda-R(c)+c p .
 \end{aligned}}
 \tag{6}
```

Subtract the second interval from $\lambda$ to get the remaining radiation range. The lower and upper absorption limits differ by exactly $t(p-m)$, the largest possible atom at $t$.

**Proof.** The derivative throughout the gap is between $J$ and $C$. Integrating on either side of $t$ gives $G\le\ell u+rC$ and $G\ge\ell J+rv$, proving the slope bounds. Since $R(t)\le R(a)+\ell u$, (2) gives $M_-(t)\ge\lambda-R(a)+a u$. For the upper bound use $R(t)\ge R(c)-r p$ when $p=C$, and $R(t)\ge R(a)+\ell J=R(c)-r p$ when $`p<C`$. In both cases $G=\ell m+r p$.

Take slope $m$ to the left and $p$ to the right, with a jump at $t$. This attains the lower pre-capture and upper post-capture limits simultaneously. The opposite extremes are limits of the same construction with the jump point approaching $t$ from either side and the two slopes recomputed there.

When $m=p$ every endpoint is attained. When $`m<p`$, the lower limits for $U_+,M_+$ are attained exactly when $`p<C`$. The upper limits for $U_-,M_-$ are attained exactly when $m>J$. Indeed the extremal value $R(t)=R(a)+\ell m=R(c)-rp$ fixes the two neighboring secants at $m,p$. Equations (4) and (5) then give those attainments. If $p=C$, reaching $u=m$ forces the right average to equal $C$ and hence $v=C$. If $m=J$, reaching $v=p$ forces the left average to equal $J$ and hence $u=J$. The absorption endpoints require the corresponding slope endpoints since $a,c>0$.

For a query strictly **after** the last measurement $b_n$, the slope ranges from $D_{n-1}$ to $D_n$ and absorption from $\lambda-r_n+b_nD_{n-1}$ to $\lambda$, with both endpoints included. Omit or include the last impulse in the proof of (3), then wait. No later history can decrease either cumulative quantity. For the upper slope bound, any unspent radiation at $b_n$ converts at rate at most $1/b_n$ per unit of budget. A query **before** the first measurement above one uses the initial node and the same gap formulas, or the interval procedure if $\lambda$ is unknown.

## 6. Impulses versus smooth capture

The preceding results allow arbitrary positive measures. For a separate test restrict to smooth nonnegative capture densities with no impulses. The following criterion also covers all atomless histories for these finite observables.

At fixed nodes and values satisfying (3), use the nonnegative weights $w_i$ from section 2. **Every positive $w_i$ for $`i<n`$ must have a positive immediate neighbor.** This condition is necessary and sufficient for a smooth fit. The last weight can stand alone because it may represent unspent radiation.

To see why, split the measure $d\nu(y)=dM(y)/y$ in each open gap $(b_i,b_{i+1})$ between its endpoints using the two linear weights

```math
 A_i=\int\frac{b_{i+1}-y}{b_{i+1}-b_i}\,d\nu,\qquad
 B_i=\int\frac{y-b_i}{b_{i+1}-b_i}\,d\nu ,
```

both integrated over that gap. At all observed nodes the hinge is affine in $y$ when written as $`(b-y)_+\,d\nu`$. These weights therefore preserve the readings. Each pair is either **both positive or both zero**. With $B_{-1}=0$ one has

```math
 w_i=B_{i-1}+A_i\quad(i<n),\qquad
 w_n=B_{n-1}+\frac{L_+(b_n)}{b_n}.
```

Thus an isolated positive nonterminal weight is impossible. Conversely, use all gaps whose endpoints both have positive weights. Split each positive nonterminal weight positively among its incident used gaps. The last node can fund its incident used gap, leaving any unused part as residual. In each used gap choose a smooth symmetric bump of $\nu$ with mass $A_i+B_i$ about the interior center
$$
 \frac{b_i A_i+b_{i+1}B_i}{A_i+B_i}.
$$
Choose its support strictly inside that gap. This realizes exactly the two required moments. Take $`dM=y\,d\nu`$ and leave the residual unspent. For $n=0$ all the budget can be retained.

For a smooth query use the inserted node $t=b_k$. Then $U(t)=D_{k-1}+B_{k-1}$ with $B_{-1}=0$. The pair rules are two zero implications per gap. The optimization of section 4 therefore gives sharp smooth bounds for interval data too. This allows the capture rate to vanish. A prescribed rate law, strictly positive rate, finite conversion speed or a positive floor on remaining radiation can further restrict the answer. Approximating an impulse by narrow smooth pulses can approximate every finite set of readings by continuity of the hinges. Exact equality of those readings can still fail.

For a **strictly positive smooth rate on the observed span** with $n\ge1$ and positive final radiation, the exact value test simplifies to $w_i>0$ at every node. Necessity follows from the positive integrals in every gap. Conversely subtract the endpoint contributions of a sufficiently small constant positive density of $\nu$ on the span. All residual weights stay positive, so the construction above fills each gap with a bump and can leave part of the final weight unspent. Restoring the constant density gives the required positive rate. This assumes no upper bound on the rate.

## 7. What measurements suffice?

* **A measured scale.** Two neighboring secants give the closed slope envelope. A second neighbor on either side, or a known boundary, decides when one of the endpoint rules forces equality. Equal consecutive secants pin the slope at their common interior node and exclude conversion throughout the open span. When the absence of capture between two readings is known independently, those two readings alone recover $U$ and $L$ inside by the slope and intercept.
* **An unmeasured scale.** Four neighboring values suffice for (6), reduced at the boundaries. Recovering $M$ also needs $\lambda$. More distant exact data add no further constraint there once global feasibility is established. With interval data use the joint calculation.
* **Resolution.** If a separate physical bound gives $0\le U'\le K$ with $U$ absolutely continuous nearby, a centered secant of readings at $t\pm h$ with errors at most $\epsilon$ estimates $U(t)$ within $Kh/4+\epsilon/h$. Indeed the integral of $U-U(t)$ on the right lies between $0$ and $Kh^2/2$, and on the left between $-Kh^2/2$ and $0$. The two reading errors add at most $\epsilon/h$. For $K,\epsilon>0$ the expression is minimized at $h=2\sqrt{\epsilon/K}$ when available. Without this regularity, exact one-sided bounds can differ substantially even at closely spaced nodes.

## 8. Examples and verification

| Readings | Query | Stored $U$ | Absorbed $M$ |
|---|---|---|---|
| $R(1,2,3)=(1,5/4,7/4)$ | $2$, either side | $[1/4,1/2]$ | $[1/4,3/4]$ |
| Same data, smooth | $2$ | $(1/4,1/2]$ | $(1/4,3/4]$ |
| $R(1)=1$, $R(3)=3/2$ | Just before $2$ | $[0,1/2)$ | $[0,1)$ |
| Same two readings | Just after $2$ | $(0,1/2]$ | $(0,1]$ |
| At $1,2,3$ respectively, $[0.9,1],[1.2,1.3],[1.7,1.8]$ | $2$, either side | $[1/5,3/5]$ | $[1/5,1]$ |

For the first row one realization puts budget $1/4$ at scale $1$ and $3/4$ at $9/4$. Another puts $3/4$ at $3/2$ and leaves the rest unspent. Neither has an impulse at the query. For $R(1,2,3,4)=(1,1,3/2,2)$ the only possibility is a unit impulse at scale $2$. A smooth fit is impossible.

Run `python -B check.py` with standard Python 3. The script enumerates vertices of small rational polyhedra, tests the open faces, reconstructs positive measures for included endpoints and checks approaching sequences for excluded endpoints. It compares (6) with 18 exact optimizations and verifies the two smooth examples by moment splitting. See [the transcript](results.txt). The computations test the inverse model under (1). They provide no empirical cosmological data or identification of a microscopic capture process.
