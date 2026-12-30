# A bit at equilibrium is useful even when it usually stays blank

**Daniel John Murray · Bounded Observer R425 · 30 December 2026 · Written proof for review**

[Graph inequality](Graph.md) · [Crossover](../Draft-R424/Transition.md) · [Numerical checks](ramp.py) · [Output](ramp.txt)

At half occupancy the [free line](../Draft-R424/Symmetry.md) fails to move the marked particle across at least half of the time. Does that make its flag useless? No. Both signals can leave it blank more often than they light it, yet the two probabilities can be different.

## 1. The rule the observer uses

Use the path of [Graph](Graph.md), fixed density $`0<p<1`$, a forced tag at zero and a flag at $D$. As in [Flow](../Draft-R423/Flow.md), use a single affine signal on the occupancy qubit at zero, signal ranges $|d|\le1/8$ and $|d-1|\le1/8$, and one visit anywhere in the last quarter. Require that the tag and flag faithfully track the rank with no change to uncolored motion. The only accessible reading is the binary side of the mark. Permit a fixed randomized decision from it, independent of time, signal and launch. The uncolored motion allows the interactions in Graph, with adjacent exchange magnitudes at most $J$. The construction also satisfies the original term budgets.

For worst error at most **44%** the infimum over these devices has order
$$
 \boxed{JT_{\min}=\Theta_p(D^2)\qquad (D\to\infty).}
$$
This is a modest advantage for one read. The trigger is the supplied signal. The tag, blank flag and freedom to randomize a decision are supplied too.

**Lower bound.** Write $c_0,c_1$ for the two crossing probabilities at one allowed time. A stochastic binary rule gives output contrast at most $|c_0-c_1|\le\max(c_0,c_1)$. Worst error at most 0.44 needs contrast at least 0.12, even just at $d=0,1$. [Graph](Graph.md) therefore requires $JT=\Omega_p(D^2)$. This argument works at any fixed worst error strictly below one half, whether or not that accuracy is attainable.

## 2. A matching construction

Use the static free device of Flow at equal density with the mark forced at zero. Keep its units $U=JT/2$, $s=t/T\in[3/4,1]$. Take
$$
 D/\sqrt U=(7/50)\sqrt{(1-p)/p},\qquad v=s\nu(d).
$$
By the [normal limit](../Draft-R424/Transition.md) with $\kappa=0$ the crossing probability is uniformly

```math
 \Phi\!\left(-\frac{7/50}{\sqrt{2v}}\right)+o(1).
```

Here $\Phi$ denotes the standard normal cumulative distribution. On the low band $v\ge A>0.04$ and on the high band $v\le B<0.0041$ as verified below. The limiting probabilities therefore exceed $0.30$ and fall below $0.09$ respectively. Indeed the magnitudes of the arguments are below $1/2$ and above $3/2$. The normal density is at most $0.4$. Integrating the upper tail using $1\le y/(3/2)$ for $y\ge3/2$ gives an upper bound $0.4e^{-9/8}/(3/2)<0.09$.

If the flag is lit, report low. Otherwise report low with probability $19/50$ and high with probability $31/50$. The worst low-band and high-band errors obey
$$
 e_L\le(31/50)(1-0.30)+o(1),\qquad
 e_H\le19/50+(31/50)(0.09)+o(1).
$$
Both are below 0.44 for all sufficiently large $D$. The randomization is a fixed binary effect on the flag. It creates no information. It balances two different errors. The same transmitted data would give a different loss if the output were forced to be the unmodified crossing bit.

## 3. Explicit integral bounds

The [current integral](../Draft-R423/Current.md) is decreasing in $|d|$. With $h=1/8$ and the substitution $y=\cos k$, direct integration gives
$$
 A=\tfrac34\nu(1/8)=\frac{3}{16\pi}
 \left(1-\frac{\log(2+\sqrt5)}{2\sqrt5}\right)>0.04.
$$
Use $\pi<22/7$, $\sqrt5>2.23$ and $\log(2+\sqrt5)<1.45$ (the first seven Taylor terms of $e^{1.45}$ exceed $4.24$). For $B=\nu(7/8)$ put $z=4/49$. Bound the transmission fraction by $a-a^2+a^3$ for $a=z\sin^2 k$. Integrating $\sin^3 k,\sin^5 k,\sin^7 k$ gives
$$
 B\le\frac{1}{8\pi}\left(4z/3-16z^2/15+32z^3/35\right)<0.0041 ,
$$
using $\pi>3.14$. Thus the margin is obtained analytically.

## Context and limits

Classical single-file tracer scaling and quantum constrained transport have a substantial literature. See [Hegde, Sabhapandit and Dhar](https://arxiv.org/abs/1406.6191) and [Feldmeier, Witczak-Krempa and Knap](https://arxiv.org/abs/2205.07901). The question here is the optimal waiting time to distinguish two signal bands with one passive rank flag. A single conserved tag is a very specific messenger. A different observable or a new internal degree of freedom could change the answer. No universal limit on communication, permanent record, or claim of priority for diffusive tracer scaling follows.
