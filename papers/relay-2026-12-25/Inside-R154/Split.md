# Could the right pair hide two wrong particle laws?

[Threshold theorem](README.md) · [Formal steps](Pair.lean) · [Synthetic examples](check.py) · [Results](check.txt)

**Yes.** A pair threshold retains the lowest combined energy and forgets how the particles shared it. Even knowing the exact threshold for every total momentum can leave invisible, velocity-dependent changes in each constituent. Here is an additional observable that recovers the individual laws up to opposite offsets.

## 1. Cross two ordinary events on paper

Let $A,B$ be the single-particle energies and $F(P)=\min_k[A(k)+B(P-k)]$. Assume the minimum is attained, with unique split $x,-x$ at zero total momentum. Fix a fraction $0<\alpha<1$ across the experiment. Equal sharing uses $1/2$. The choice can be rejected by the test.

Choose a momentum $P$. Look at two events with these targets and require that their measured A momenta differ by $\alpha P$.

| Total | Momentum of A | Momentum of B |
|---|---|---|
| $\alpha P$ | $b+\alpha P$ | $-b$ |
| $(1-\alpha)P$ | $b$ | $(1-\alpha)P-b$ |

Let $C(P,b)$ be the sum of their four energies. Exchange the two B entries in the accounting. The two resulting totals are $P$ and zero. No physical transport between the events is required. Additivity gives

$$
C(P,b)\ge F(P)+F(0).
$$

**Test.** Is the minimum over $b$ equal to this lower bound, with the equality attained, at each $P$? In an experiment one would reconstruct a lower envelope of the allowed events. Two points on a fitted curve do not locate a true edge unless the channel, acceptance and resolution are controlled.

Equality requires both regrouped pairs to be minimizing. Uniqueness at zero forces $b=x$. Hence the other minimizing split is

$$
p_A=x+\alpha P,\qquad p_B=-x+(1-\alpha)P.
$$

Conversely this split at every threshold attains the sum bound in unrestricted kinematics. For a measured event test one must check access to the original unshuffled states. If both momenta can be measured accurately at threshold directly, one can test the split there instead. The second experiment is useful when the original threshold has too little flux.

**Error.** In a chosen coordinate norm, suppose each fixed-total energy exceeds its unique minimum by at least $k$ times squared A-momentum error, $k>0$. Write $d$ for the displacement of the actual minimizing split at $P$ from $x+\alpha P$. A crossing excess at most $e$ requires $`k(\|b-x\|^2+\|b-x-d\|^2)\le e`$, so $`\|d\|\le\sqrt{2e/k}`$ by the triangle inequality. A poor lower bound on curvature weakens this certificate. The exact comparison has no distance assumption.

## 2. Why the individual energies follow

Take $P=t n$ and write $f(t)=F(tn)$, $v(t)$ the supporting slope from the threshold theorem. Put $a(t)=A(x+\alpha tn)$. Pair the A momentum at $s$ with the B momentum at $t$. The total is $[\alpha s+(1-\alpha)t]n$. The lower envelope and support give

$$
a(s)-a(t)\ge f(\alpha s+(1-\alpha)t)-f(t)\ge\alpha v(t)(s-t).
$$

Interchange $s,t$. For $s>t$, both $a(s)-a(t)$ and $\alpha[f(s)-f(t)]$ lie between $\alpha v(t)(s-t)$ and $\alpha v(s)(s-t)$. Subtract and telescope on $N$ equal steps from zero to $T>0$. The error is at most $\alpha T[v(T)-v(0)]/N$. Taking arbitrarily many steps gives

$$
A(x+\alpha P)-A(x)=\alpha[F(P)-F(0)].
$$

The identity for B follows by subtraction. Thus for every momentum $k$, with $\delta=A(x)-\alpha M$ and $M=F(0)$,

```math
\begin{aligned}
A(k)&=\delta+w(k-x)+\sqrt{(\alpha M)^2+G(k-x,k-x)},\\
B(k)&=-\delta+w(k+x)+\sqrt{((1-\alpha)M)^2+G(k+x,k+x)}.
\end{aligned}
```

These offsets cancel in the combined threshold. Charges conserved across all available reactions can protect some such freedoms. The comparison supplies no value for $\alpha$ in advance and cannot fix separate energy zeros. If a family of pair channels shares the wave law, their mass assignments must be consistent for any repeated species.

[Pair.twoBodies](Pair.lean) checks the combined argument on a real ray, including the crossed trial at every setting. In higher dimensions first use the vector regrouping to identify $x$, then restrict the energies to lines through $x,-x$ in direction $n$. The supporting inequality needs only the lower bound on any such split. These reductions and the combination with the angular theorem are written steps.

### A clock conditional on the same matter

If trajectories have velocity $v=dE$ and action sets wave phase, a particle with $E(k)=w(k)+\sqrt{m^2+G(k,k)}$ has $E(k)-v(k)=m r(v)$ with $r(v)=\sqrt{1-G^{-1}(v-w,v-w)}$. Here velocities are linear functions of momentum and $G^{-1}$ acts on those functions. This follows by differentiating the square root. The offsets in the two species contribute $\delta-v(x)$ and its negative and thus cancel at a common velocity. Two coherent co-moving neutral preparations with mass sums differing by $\Delta M$ would accumulate relative phase $\Delta M r(v)/\hbar$ per unit chart time if reference and transport phases are accounted for. This identifies a possible clock law. Its implementation and coherence require their own dynamics.

## 3. An exact rival and a blind setting

Work in one dimension, $W(p)=|p|$. Parameterize each particle by its velocity $`-1<v<1`$ and set $r=\sqrt{1-v^2}$. Use $\eta=1/6$ for A and $-1/6$ for B,

$$
p_\eta(v)=v/r+\eta v(1-2v^2),\qquad
E_\eta(v)=1/r+\eta v^2(1-3v^2)/2 .
$$

We have $p_\eta'=r^{-3}+\eta(1-6v^2)>0$ and $E_\eta'=v p_\eta'$. The momenta span the line. Both laws are strictly convex in momentum, with speed below one. Their energies are positive. Each has rest energy one, but their curvatures at zero are $1/(1+\eta)$ and $1/(1-\eta)$, inconsistent with the shared conventional unit-mass law.

At total momentum $P=2v/r$, equal velocities minimize the sum. **Every** pair threshold is $2/r=\sqrt{4+P^2}$. All tests in the main paper on the total alone pass. The A share differs from $P/2$ by $\eta v(1-2v^2)$. It even happens to agree at $P=2$ as well as zero. At $P=1$ the discrepancy is approximately 0.04472.

For the numerical demonstration use thresholds at $P$ and $-P$ instead of $P$ and zero. Cross two actual events of zero total with A momenta differing by $P$. Evenness and strict convexity put the minimum at opposite A momenta $P/2,-P/2$. Its excess over $2F(P)$ is

$$
2[A(P/2)+B(-P/2)-F(P)] .
$$

At $P=1$ this is approximately **0.002848** in the chosen units. At $P=2$ it vanishes. Even an exact fit at one nonzero setting can miss this defect. This symmetric variant tests a difference of minimizing shares. The proof identifying both particle laws uses a fixed anchor at zero and all required comparisons.
