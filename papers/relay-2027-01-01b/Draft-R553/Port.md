# Can a nearly dark input be replaced by a blank?

Working argument after [Joint](Joint.md) and [Bench](Bench.md). No laboratory claim is made.

## A qualitative condition

Keep all of Joint's starting assumptions except its joining bound. For each fixed background packet $X$, the following suffices along **some unbounded sequence** of placement counts $m$. The sequence, apparatus and constants may depend on $X$.

1. The reference arm enters a fixed interface. Its normalized states, including all information available to the downstream apparatus about the preparation, belong to a compact space $K$ in operational distance
   $$
   \Delta(s,t)=\sup_{e\in\mathcal E}|e(s)-e(t)|,
   $$
   where $\mathcal E$ includes all allowed binary readouts, including the later recombinations. Identify states at distance zero.
2. The empty arm has state $o$. One fixed standalone click effect $f\in\mathcal E$ has $f(o)=0$. Every state in $K$ on which $f=0$ is operationally identical to $o$. This covers the limiting states and excludes, for instance, a dark polarization that could change a later measurement.
3. The standalone, blanked and joined readings in the preparations below are probabilities on a common scale $\lambda_m>0$. At fixed $m$ blanking changes only the reference input, leaving the other preparation, setting and scale intact. The blanked probability stays above a positive floor on this sequence.

These conditions use bounded total weights after a common exposure correction. No rate of approach to blank is specified. A compact convex subset of a fixed finite-dimensional space with bounded affine readouts suffices for item 1. Choose an affine basis from the set, express the difference of two states in that basis and bound every readout difference by the sum of the absolute coefficient differences. This bound tends to zero with the coordinate difference, uniformly over readouts. Each setting must be valid on the same interface.

## Proof with ordinary counts

Use Joint's normalized score $q$, bilinear term $b$, packet $P$ with $r(P)=-a<0$, and $L_m$ made from $m$ disjoint placements of each orientation. Put
$$
 A=\tfrac14[r(E(P))+r(E(\bar P))-2r(P+\bar P)],\qquad
 D_X=\tfrac12[r(X+P)+r(X+\bar P)]+a r(X).
$$
By idle scaling and the disjoint placement count, $q(L_m)=a^2+A/m$, $b(I,L_m)=-a$, and $b(J_X,L_m)=D_X-a r(X)$. Also $D_\varnothing=0$.

Choose nonnegative rationals $t_m\to a$, write $u_m=t_m-a$, and prepare

```math
 Z'_m=t_m I+L_m,\qquad W=J_X+h I,
```

where $h$ is a fixed nonnegative integer with
$$
 B'=q(W)=r(E(X))+2h r(X)+h^2>0.
$$
At least one of $0,1,2$ works by ordinary positivity and the monic quadratic. The idle term leaves $D_X$ unchanged. Clear one common denominator for all lists in a triple, including the blanking control. Include its square and order normalization in the common exposure.
Then

```math
 R_m=q(Z'_m)=A/m+u_m^2,\quad
 q(W+Z'_m)=B'+R_m+2D_X+2u_m(r(X)+h).
```

The same identities work with duplicate error $V(P)$ by adding it to $R_m$. The limiting implication uses $V(P)=0$.

Let $s_m$ be the arm state and $e_m\in\mathcal E$ the recombination readout with $W$ in place. Require

```math
 f(s_m)=\lambda_m R_m,\quad
 e_m(o)=\lambda_m B'\ge p_*>0,\quad
 e_m(s_m)=\lambda_m q(W+Z'_m).
```

Thus $`p_*/B'\le\lambda_m\le1/B'`$ and $f(s_m)\to0$. By compactness, any subsequence with $\Delta(s_m,o)\ge\epsilon>0$ has a further subsequence converging to a state at distance at least $\epsilon$ from $o$. Its click probability vanishes, contrary to item 2. Hence
$$
 |\lambda_m[R_m+2D_X+2u_m(r(X)+h)]|
   \le\Delta(s_m,o)\longrightarrow0 .
$$
This proves $D_X=0$. One operationally convergent subsequence with its limit in $K$ would suffice. No uniformity across backgrounds is needed. Joint sections 2–3 now give signed positivity, the finite trace description and optimal joining constant two.

**Finite test.** For a chosen $\epsilon>0$ calibrate a positive threshold
$$
 \tau(\epsilon)=\min_{\Delta(s,o)\ge\epsilon} f(s)
$$
or a lower bound on it using separate interface data. Take the minimum to be $+\infty$ if the set is empty. Compactness and item 2 imply positivity without providing its value. If $f(s_m)<\tau(\epsilon)$ then $|e_m(s_m)-e_m(o)|<\epsilon$ and

```math
 |D_X|\le |u_m|\,|r(X)+h|+
 \tfrac12\left(R_m+\epsilon B'/p_*\right).
```

For simultaneous intervals, an upper limit for $f(s_m)$ below the calibrated threshold together with a gap greater than $\epsilon$ between joined and blanked probability intervals rejects at least one premise. A finite search over a few readouts cannot generally upper-bound the supremum defining $\Delta$. If $K$ is a known convex polytope and every readout is affine, the smallest click probability $\gamma>0$ over all nonblank vertices yields $\Delta(s,o)\le f(s)/\gamma$ by convex decomposition. No finite pass verifies the all-order result.

## Scope

Finite memory at a detector does not guarantee compactness of everything that can affect it. Timing, phase, apparatus history, correlations with the other input and future access to control records have to be fixed under blanking or included in the states. A unique *prepared* exactly dark state is insufficient if the closure contains an untested dark state. Conditioning on a herald requires the common scale and the same operational state description to survive conditioning.

For consistency in a trace table, let $M$ be the sum of journey operators on one arm and $\tau$ the normalized trace. The variables $z=\tau(M)$, $q=\tau(M^\dagger M)$ obey $|z|^2\le q$. Attenuate both sums by one fixed factor for the background so the separate $q$ values are at most one, possible by the displayed bounded scores. Across disjoint blocks the cross term is $\mathrm{Re}(\bar z_U z_V)$ by factorization of normalized traces. The compact convex port $|z|^2\le q\le1$ with click $q/4$ and recombination
$$
 [q_U+q_V+2\mathrm{Re}(\bar z_U z_V)]/4
$$
has the requisite properties. This abstract construction only addresses these disjoint comparisons.

## The port by itself allows unbounded gain

Assign each alternative a vector $v=(x,t,y,z)$ with $0\le x,t,y\le1$, $x^2\le t$ and $|z|\le1$. Add vectors with their list weights. For masses at most one the vector remains in this compact convex set, with padding by the zero vector. On **all** nonnegative lists use
$$
 q(v)=t^2+y^2+2xy+z^2 .
$$
Use the compact convex hull of $(v,q(v))$ on the normalized set as the interface. For a state $(v,r)$ let $f=r/20$. On a prepared vector $q=0$ forces $t=y=z=0$ and hence $x=0$. The zero face of the convex hull therefore consists of the blank alone. On two states take the separately affine readout
$$
 [r_U+r_V+2(t_Ut_V+y_Uy_V+x_Uy_V+y_Ux_V+z_Uz_V)]/20 .
$$
On preparations this equals $q(U+V)/20\in[0,1]$, so it is a valid effect on the convex hull too. Opposite unit $z$ alternatives have destructive comparison. For $U=(\eta,\eta^2,0,0)$ and $V=(0,0,\eta^2,0)$, $0<\eta\le1$, the two separate scores are $\eta^4$ while the joining ratio is $1+1/\eta$. Both states tend to blank. This separates the port assumptions from a gain ceiling on general homogeneous copositive scores. The example makes no cycle or duplicate claim.

## Where each hypothesis matters

Use the modified $N=5$ table of Joint section 4, $P=g$, $X$ four flips, $h=0$, $t_m=a=1/3$. Then $B'=1$, $A=4/9$, $D_X=1+(1/3)(1/81)=244/243$. Put $c=A/10$ and $\delta=2D_X/10$. These realize just the three tested probabilities for this background.

* **An unseen input.** With $\lambda=1/10$, take $K=[0,1]\times[0,c]$, $o=(0,0)$, $s_m=(1,c/m)$, $f=t$, $e=1/10+t+\delta x$. The state $(1,0)$ is dark yet distinguishable.
* **Only weak compactness.** With the same scale, take nonnegative sequences $w$ with $\sum_i w_i\le1$, in product topology, and use the zero sequence as blank. The set is closed in the compact product of intervals. Set $s_m$ to the unit token at $m$, $f=c\sum_i w_i/i$ and $e_m=1/10+f+\delta w_m$. The tail in $f$ is uniformly at most $c/(n+1)$ past $n$, so every effect is continuous in the product topology and only blank is dark. But $\Delta(s_m,o)\ge\delta$ even as $s_m\to o$ coordinatewise.
* **A disappearing blanked control.** With $\lambda_m=1/(10m)$, take $`K=\{0\le x\le1,\ c x^2\le t\le c\}`$, $o=(0,0)$, $s_m=(1/m,c/m^2)$, $f=t$ and $e_m=1/(10m)+t+\delta x$. A compact port with a unique dark state and valid affine readouts now suffices to reproduce the anomalous triple. The control itself vanishes.

[Exact checks](port.py) verify sample identities. These examples establish logical limitations for the individual comparison family. They do not model a full physical device.
