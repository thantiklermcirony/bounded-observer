# The energy needed to tell two scattering laws apart

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [Field theories](Models.md) · [Interactive curves](index.html) · [Adaptive proof](Adaptive.md) · [Lean](Energy.lean) · [Numerical tests](energy.txt)

There are relativistic models in which every internal record in a specified class agrees at every energy. An enlarged experiment using coherent control of momentum or particle number can distinguish their scattering laws. We solve the incident energy cost for a family of increasingly remote alternatives.

Fix mass $m$ and either base scattering law of [Models](Models.md), with a common calibration of the free particle space. Compare it with the law obtained by multiplying every pair phase by

$$
 B_A(r)^2=\exp(4i\arctan(\sinh r/A)),\qquad A>0.
$$

The laws agree exactly on all effects diagonal in particle numbers and momenta, including arbitrary internal readouts, in one scattering. They differ by a sign on a pair at $`r=\mathrm{arsinh}\, A`$.

Use equal priors and score $D=2P_{\rm correct}-1$. Write $\lambda=E/(m\sqrt A)$ for total **mean** incident energy in these units. For a hard ceiling on the energy of every branch use $h=H_{\max}/(m\sqrt A)$ instead. The sharp limiting costs for $D\to1$ as $A\to\infty$ are

| Resource and permitted protocol | Critical scaled cost |
|---|---:|
| One pass or parallel passes, total hard ceiling | $h=\sqrt{\pi/2}\approx1.25331$ |
| One pass or parallel passes, total mean energy | $\lambda=\sqrt{\pi/8}\approx0.62666$ |
| Finite sequences with coherent control, total mean under each law | $\lambda=1/K\approx0.58738$, $K=\max_{s>0}2\sin(s)/\sqrt s$ |

These are costs in incident quanta including rest energy in one chosen frame. A pass means access to the complete asymptotic scattering unitary on the incident state, vacuum included. Independent parallel experiments have separate ports with no collisions across ports. Ancillas, preparation, timing, phase references, control, readout and reset are uncharged. We permit superpositions of vacuum with even particle counts. We do not assume the existence of a free autonomous apparatus. The results bound this access to scattering, with no claim to bound arbitrary measurements of the underlying fields.

## 1 · A pointwise relation between phase and relativistic energy

On a configuration with rapidities $u_j$, let $e=\sum_j\cosh u_j$, $p=\sum_j\sinh u_j$ and let $n$ count the particles. For the relative unitary between the two scattering operators the multiplier is $`e^{2ir_*}`$, where

```math
 0\le r_*=2\sum_{i<j}\arctan\frac{\sinh|u_i-u_j|}{A}
 \le \frac{2}{A}\sum_{i<j}\cosh(u_i-u_j)
 =\frac{e^2-p^2-n}{A}\le\frac{e^2}{A}.
```

The identity follows by expanding the squares. For parallel experiments add the phases and use $\sum e_j^2\le(\sum e_j)^2$. Thus the dimensionless variable $`u=r_*`$ obeys

$$
 \sqrt u\le H/(m\sqrt A)
$$

pointwise on the joint configuration, where $H$ is total incident energy. No bound on particle count, variance or number of ports is needed.

Purify the incident state including any spectator. The overlap of the two possible outputs is $z=\mathbb E[e^{2iu}]$ for the distribution of configurations, because the relative operation is diagonal. The score achievable from a pure pair is $\sqrt{1-|z|^2}$ by [the two-vector argument](Records.md). Ignoring any part of the purification can only reduce the score. For context, see [Becker, Datta, Lami and Rouzé on energy-constrained unitary discrimination](https://arxiv.org/abs/2006.06659).

## 2 · Hard ceiling and mean threshold

If $H\le h m\sqrt A$ on every configuration, all relative phases lie on an arc from $0$ to $2h^2$. Up to $h^2=\pi/2$ rotate its midpoint to zero and take real parts. This gives

```math
 D\le\sin(\min\{h^2,\pi/2\}).
```

With only a mean budget one cannot throw away a small high-energy branch. The following inequality, checked in [Lean](Energy.lean) for all $t\ge0$, supplies a direct bound.

$$
 \frac{1-\cos t}{2}-\frac{\sin t}{2\pi}\le\sqrt{t/\pi}.
$$

For $t\le\pi/2$ use the chord for cosine, and for $t\ge2\pi$ bound sine and cosine by one in magnitude. In the middle put $\delta=t-\pi$. Use $\sin^2(\delta/2)\ge\delta^2/\pi^2$, $\sin\delta-\delta\le\delta^2/\pi$ and $\sqrt{1+x}\ge1+x/2-x^2/2$ at $x=\delta/\pi$. The sine estimate follows from $\sin v\ge v-v^3/6$ for $0\le v\le\pi/2$ when $\delta<0$, and $\sin\delta\le\delta$ otherwise.

Set $t=2u$ and average. This yields

```math
 \lambda\ \ge\ \sqrt{\pi/8}\,(1-\mathrm{Re}\, z-\mathrm{Im}\, z/\pi).
```

Perfect limiting discrimination forces $z\to0$. It therefore costs at least $\sqrt{\pi/8}$ in scaled mean energy.

## 3 · The whole mean-energy curve

For $0<\lambda<\sqrt{\pi/8}$ let $s$ be the unique point between $s_0$ and $\pi/2$ satisfying

```math
 q=\lambda/\sqrt{s},\qquad 4s\cot s=\frac{1-2q}{1-q},\qquad \tan s_0=4s_0,\quad 0<s_0<\pi/2.
```

Indeed $4s\cot s$ decreases strictly from 4 to zero on $(0,\pi/2]$, as $`\sin s\cos s<s`$. Writing $v=4s\cot s$, the implied $q=(1-v)/(2-v)$ strictly increases from 0 to $1/2$ on $[s_0,\pi/2]$, as does $q\sqrt s$ from zero to the threshold. The sharp limiting score is

$$
 \boxed{D_{\rm parallel}(\lambda)=2\sqrt{q(1-q)}\sin s}.
$$

Extend by zero at zero and one from the threshold on. This also bounds every finite $A$ from above.

**Supporting inequality.** Write $w=1-q+qe^{2is}$ and $\alpha=\arg w$. Since $q<1/2$, $`0<\alpha<s`$. For $u>0$ consider

$$
 f(u)=\frac{\mathrm{Re}[\bar w(1-e^{2iu})]}{\sqrt u}
 =2|w|\frac{\sin u\sin(u-\alpha)}{\sqrt u}.
$$

Its positive maximum is in the first period, since later positive values have the same numerator and a larger denominator. On $`\alpha<u<\pi`$ the logarithmic derivative is $\cot u+\cot(u-\alpha)-1/(2u)$. Its derivative is strictly negative since $\sin u\le u$. At $s$ the logarithmic derivative vanishes, since $\cot(s-\alpha)=\cot s/(1-2q)$ and $4s\cot s=(1-2q)/(1-q)$. Thus $f(u)\le f(s)$. Multiply by $\sqrt u$, include $u=0$ by continuity and average.

$$
 \mathrm{Re}[\bar w(1-z)]\le\lambda f(s)=\mathrm{Re}[\bar w(1-w)] .
$$

Consequently $|z|\ge |w|$. The probability law with weight $q$ at $s$ and the rest at zero gives equality in the relaxed phase problem. The next step realizes it in scattering.

**At fixed physical mean energy.** Independently, $`D^2\le 2(1-\mathrm{Re}\,z)\le C\lambda`$, with $C=4\sin^2(s_0)/\sqrt{s_0}\approx3.28309$. Maximize $4\sin^2(u)/\sqrt u$ on the first period to see this. The leading order is sharp even for fixed $E>0$ as $A$ grows, using $s=s_0$ below.

## 4 · Why many particles can perform better than a single pair

Take $n=\lceil A^{1/4}\rceil$ particles near each of the rapidities $\pm v$ with $2n\cosh v=\sqrt{sA}$ for fixed $s>0$ and sufficiently large $A$. Their total scaled energy is $\sqrt s$. Pairs within a group give zero limiting phase at coincident centers. For the opposite groups,

$$
 u_A=2n^2\arctan(\sinh(2v)/A)
 =2n^2\arctan\left(\frac{s}{2n^2}\sqrt{1-\frac{4n^2}{sA}}\right)\ \longrightarrow\ s .
$$

The many small pair phases use the linear regime of arctangent, with negligible fractional rest and total momentum corrections. Vacuum and this branch are orthogonal. Prepare a pure superposition with weight $q$ on the branch. The overlap approaches $1-q+qe^{2is}$. For fixed mean energy use $q=E/(m\sqrt{s_0 A})$ at large $A$, giving $D^2/\lambda\to C$. For the hard ceiling choose $s=\min(h^2,\pi/2)$ and $q=1/2$. For the mean threshold choose $s=\pi/2$, $q=1/2$.

Every construction uses limits of normalized wave packets. For each finite $A$, divide small neighborhoods into disjoint subintervals and put a smooth normalized mode in each. Continuity on the finite sector gives any desired tolerance on phase and energy. Approach a hard ceiling from below, or decrease the branch probability slightly for a mean budget. Take packet error arbitrarily small at each $A$ before passing to large $A$. Exact coincidence of rapidities is unnecessary. The state and a finite-code approximation to the optimal binary test can be represented as in [Local](Local.md) with a single large room. Hard support bounds refer to the asymptotic input. A local approximation can have an energy tail.

**Exact orthogonality with nonzero widths.** For large fixed $A$ choose two such sets of packet centers with phases $2u_A=\pi\pm\delta$, $0<\delta<\pi/2$. This is possible since $\sinh(2v)=A\tan((\pi\pm\delta)/(4n^2))$. Make the two configuration supports disjoint and sufficiently narrow that the complex averages still have opposite imaginary signs and negative real parts. Positive weights combine them to a real number $r<0$. In a pure superposition place total weight $1/(1-r)$ on those configurations and the rest on vacuum. The overlap is **exactly zero** for the two ideal scattering outputs. Sending $\delta$ and the phase spread to zero with increasing $A$ gives the same limiting energy thresholds. This statement uses exact calibration and unrestricted final projection.

## 5 · The inference for bounded observers

A single far-separated experiment with unrestricted energy can refute a candidate. No finite total incident mean energy can exclude every phase deformation above to a fixed positive advantage. For any such budget, the largest possible advantage tends to zero as $A$ grows, even with [adaptive controls](Adaptive.md). Yet the alternative can have exactly orthogonal outputs in another finite experiment. A record of the correct internal statistics can therefore coexist with a wrong inference about the full dynamics.

This is an obstruction to **uniform** inference over an open family. For any particular finite $A$ the models are distinguishable. Restricting the admissible interactions further or bounding $A$ independently changes the inference. We have not shown that the universe chooses a member of this class.

[Calculations](energy.py) · [Saved results](energy.txt) · [Scope and replication](Checks.md)
