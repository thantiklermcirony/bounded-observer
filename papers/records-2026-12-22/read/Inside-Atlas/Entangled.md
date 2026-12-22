[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Atlas/Entangled.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What if the observers were already entangled?

[Lean proof](../../collection/Inside-Atlas/Entangled.lean#L154) · [Audit](../../collection/Inside-Atlas/Entangled-log.txt) · [Earlier distance theorem](../Inside-Local/Range.md)

Start with a stationary pure state $\Omega$. The two laboratories can share arbitrarily strong correlations, including entanglement. Alice chooses between doing nothing and applying a local unitary $X$. Bob makes the same local preparation $Y$ in both runs and measures his local effect $P$ after $k$ identical pulses. No intervention takes place during the wait.

**If Alice's isolated preparation visits at most two independent directions, the previous distance bound survives unchanged.** The directions describe the entire evolving state of the system when Alice acts alone. They need not be physically accessible as a two-level system. The hypothesis on Alice is a restriction on this experiment.

## The exact statement

Let $W$ be the finite unitary pulse and $W\Omega=\Omega$. Keep the [two-sided support bounds and disjoint commutation](../Inside-Local/Range.md), with $n$ links of allowed spread per pulse and separation $d$. Suppose the [return tests](../../collection/Inside-Local/LagTest.lean#L31) certify order two for $X\Omega$ and order $s$ for $Y\Omega$. These tests use complex amplitudes. Then a difference in the two outcome probabilities at **any** tick implies

$$
\boxed{d\le n\left\lfloor(2+s)/2\right\rfloor .}
$$

There is no condition that expectations in the two regions factor. In particular, if both changing inputs have the saturated first and second returns and Bob also includes a stable reference component, $s\le3$ and [a message requires $`d\le2n`$&#8203;](../../collection/Inside-Atlas/Entangled.lean#L166).

## Why three readings are enough

Write $u_j=W^jX\Omega$ for integer $j$. For an isolated orbit of order at most two, we can choose complex coefficients satisfying

$$
u_{j+2}=c u_{j+1}+e u_j,\qquad |e|=1,\qquad \bar c e=-c .
$$

For $z=\langle u_0,u_1\rangle$, the inner product with $u_1$ gives $c=z-e\bar z$. Norm preservation gives $(|e|^2-1)(1-|z|^2)=0$. If $|z|=1$, take $c=0,e=z^2$. Otherwise substitution gives the two identities. [Lean checks both cases](../../collection/Inside-Atlas/Entangled.lean#L11).

For an arbitrary fixed operator $H$, put $q(u)=\langle u,Hu\rangle$. If $q(u_j)=q(u_{j+1})$, direct expansion gives

$$
q(u_{j+2})=q(cu_{j+1}+e u_j)
=q(u_{j+1}-c u_j)=q(eu_{j-1})=q(u_{j-1}).
$$

Thus agreement at $-1,0,1$ persists at every later tick. [Quadratic identity](../../collection/Inside-Atlas/Entangled.lean#L73) · [Induction](../../collection/Inside-Atlas/Entangled.lean#L87)

Now suppose $d>n+n\lfloor s/2\rfloor$. For every $H$ in Bob's radius-$`n\lfloor s/2\rfloor`$ region, the three unitaries $W^jXW^{-j}$ for $j=-1,0,1$ commute with $H$. They send $\Omega$ to $u_j$ by stationarity. Consequently all three readings equal $\langle\Omega,H\Omega\rangle$ even on an entangled reference. This proves [the isolated statement](../../collection/Inside-Atlas/Entangled.lean#L122). The negative tick is a mathematical use of the inverse, with no need to measure in the past.

Finally fix Bob's reading time $k$. The earlier [two-orbit identity](../../collection/Inside-Local/TwoCycles.lean#L47) supplies a possibly nonunitary representative $D_k$ in Bob's region with

$$
W^kY\Omega=D_k\Omega,\qquad W^kXY\Omega=D_k u_k .
$$

The second equality uses commutation of the two representatives. This vector identity already worked without any factorization. Apply the isolated statement to the fixed operator $H=D_k^\dagger P D_k$. It gives equal probabilities in the two runs. The argument works separately for every chosen $k$. [Combined step](../../collection/Inside-Atlas/Entangled.lean#L138)

## Two examples that test the assumptions

**At the limit.** Take the [two-register loop on each side](../Inside-Local/Range.md), at distance two with one link of reach per pulse. Each rail swaps its end packet register with its middle register, then a joint minus sign is applied when both middle registers are occupied. All start empty. Give the two ends an additional pair in $(|00\rangle+|11\rangle)/\sqrt2$ that the pulse leaves alone. The two endpoint $Z$ measurements each have mean zero and their product has mean one. Alice's unitary flips her packet register conditional on her half of the pair. Bob starts his end packet in the plus state. Each isolated input has first return $1/2$ and second return $1$, giving orders two and two. At tick two Bob reads minus with probability $1/2$ when Alice acts and zero when she does nothing. The bound is attained in the abstract causal update model.

**Why the sender's operation matters.** With the same entangled pair, let the update be the identity. The normalized postselected vector produced by $`\sqrt2\,|0\rangle\langle0|`$ on Alice's side changes Bob's conditional distribution immediately at any separation. This is a filter that keeps one outcome. Alice cannot send a message this way without communicating which runs survived. Comparing normalized vectors alone would miss the distinction.

## A further bound for more directions

The following argument is analytical. The Lean result above covers order two. Suppose the distinct eigenphases carrying weight in Alice's isolated state are $\lambda_i$, and let $L$ count the distinct ratios $\lambda_i/\lambda_j$, including one. Put $D=\lceil(L-1)/2\rceil$. For fixed $H$, the difference $q(u_j)-q(\Omega)$ is a sum of at most $L$ exponential sequences in $j$. The $2D+1$ consecutive zero readings from $-D$ through $D$ force the sequence to vanish by invertibility of the Vandermonde matrix on distinct nonzero ratios. The same proof with the original vector identity gives the necessary condition

```math
d\le n\max\!\left(\left\lfloor(r+s)/2\right\rfloor,\ D+\lfloor s/2\rfloor\right)
```

for sender order $r$ and receiver order $s$. One may use $D\le r(r-1)/2$ without knowing the eigenphases. For larger $r$ this sufficient separation for silence can be conservative. The argument leaves open whether arbitrary stationary entanglement can ever defeat the sharper product-reference limit in those cases. Neither result identifies the pulse of nature or guarantees that a bounded observer can obtain exact return amplitudes.

[Example calculations](../../collection/Inside-Atlas/blank.py) · [Results](../../collection/Inside-Atlas/blank.txt)
