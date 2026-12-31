# How much of the source can actually power the detector?

**Daniel John Murray · Bounded Observer R452 · 30 December 2026 · Written proof for review**

[Earlier mean bound](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R450/Energy.md) · [Checks](supply.py) · [Transcript](supply.txt)

A high mean energy could come from a rare, exceptionally energetic state. Such a source can fail a test that demands a response in a large fraction of trials. Even having energy available in every trial leaves another question. Can one fixed interaction reach enough different detector energies?

In a unit duration, write $W$ for the largest laboratory spectral width tested and $\lambda$ for the mean number of independent phase flips. Set
$$
 D=1-e^{-\lambda},\qquad p=D-\epsilon>0,\qquad \ell(x)=-\log(1-x).
$$
Here $\epsilon\ge0$ is the allowed absolute probability error, $\lambda>0$ is fixed and $\ell(1)=+\infty$. For a stationary finite source with interaction norm $g=o(W)$, uniform agreement as $W\to\infty$ requires all three conditions below.

* A fraction at least $p-o(1)$ of the initial energy distribution must be able to give up almost $W$ in energy. The same lower bound applies separately to the fraction able to receive almost $W$ when both signs of detector energy are tested. These two sets of trials can differ.
* The interaction must satisfy $\liminf g^2/W\ge\ell(p)/\pi$, independently of the source dimension. The off-diagonal part that moves the ready state already has to meet this cost.
* A bounded ratio $g^2/W$ forces a strictly larger leading mean supply than $pW$. At the minimum coefficient $\ell(p)/\pi$, if attainable, almost every trial must have almost $W$ available in both directions.

The proof supplies finite inequalities. All energies are measured in units with $\hbar=1$ and duration one. The source and coupling may change with $W$. They must stay fixed across detector settings at that budget.

## 1 · A family of tests

Let $R$ be the source Hamiltonian with spectrum in $[0,S]$ measured from its minimum. The initial source density commutes with $R$, so it is a mixture of energy eigenvectors with energies $E$ and corresponding probabilities. The total Hamiltonian is

```math
 H(a)=C(a)+R+V,\qquad \|V\|\le g.
```

Identity factors are implicit. The source starts independently of the laboratory. The interaction and initial source state are independent of the chosen offset $a$. There is no additional drive, refresh or disposal. The bound on the whole interaction norm is stronger than a bound on its endpoint expectations.

Use the [R450 detector](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R450/Main.md) with $m$ pointer levels, uniform ready vector $u$, port initially plus, and $P=|+,u\rangle\langle+,u|$, $Q=I-P$. In the two sign sectors take

```math
 C_+(a)=a(I-|u\rangle\langle u|),\qquad
 C_-(a)=\mathrm{diag}(a+jb)_{j=0}^{m-1},\qquad L=(m-1)b<W.
```

Thus $C(a)=C(0)+aQ$ with $b>0$. All settings $-W\le a\le W-L$ have width at most $W$. Negative offsets put the ready state above the band when $a<-L$. This tests the source's ability to receive energy. Preparing those laboratories is a supplied resource.

Read the event $Q$ once at time one. The reference flips the sign at Poisson rate $\lambda$ regardless of the coupling. The closed probability $P_{\rm cl}(a)$ must obey
$$
 P_{\rm cl}(a)\ge \eta,\qquad
 \eta=p-\frac{D-q}{m}-\frac{2\pi\lambda q}{mb},\qquad
 q=\frac{1-e^{-2\lambda}}2 .
$$
Indeed, the no-event and odd-count probabilities are common to every offset. For positive even counts the first minus dwell, conditioned on the second jump and all later times, is uniform on $[0,t_2]$. The phase from $a$ is common to all modes in that dwell. The remaining evolution is unitary and independent of the first jump time. Hence the Fourier period estimate in R450 applies for either sign. We use $\eta>0$. One can take $b=2\pi$ and $m\to\infty$ slowly enough that $L=o(W)$. With $m=1$ the exact target is $q-\epsilon$.

## 2 · A spectral tail requirement

Condition on one initial source eigenvector of energy $E$. Write $P_E(a)$ for its departure probability, keeping degeneracy labels implicit. For the initial joint vector $\psi$, $(C(a)+R-E)\psi=0$. Conservation of the norm of $(H(a)-E)\psi$ gives

```math
 \|(C(a)+R-E)e^{-iH(a)}\psi\|\le 2g .
```

Choose $r>0$ with $u_0=4g^2/r^2<\eta$ and set $p_r=(\eta-u_0)/(1-u_0)$. For $0\le x\le W-L$ define
$$
 h_+(x)=\Pr(E\ge x-r),\qquad h_-(x)=\Pr(S-E\ge x-r).
$$
At $a=x$, an initial energy $`E<x-r`$ is separated by at least $r$ from every departing energy of $C(a)+R$. At $a=-L-x$ this holds when $`S-E<x-r`$. Those trials have $P_E(a)\le u_0$. The rest have probability at most one, so
$$
 \boxed{h_+(x)\ge p_r,\qquad h_-(x)\ge p_r.}
$$
If $p_r>1/2$, some initial weight must satisfy both inequalities on energy at $x=W-L$. This requires $S\ge2(W-L-r)$. For $g=o(W)$ take for example $r=\sqrt{W(1+g)}$. This proves the asserted large-width tail constraints.

There is also a count of distinct source energies. For each initial $E$ and each of the $d$ distinct source energies $E'$, possible resonance offsets lie in $[E-E'-L,E-E']$. At distance $s$ from the union the departure probability is at most $\min(1,4g^2/s^2)$, interpreted as one on the union. Bound this envelope by the sum of the individual envelopes. Each has integral $L+8g$ over the real line. Averaging over the initial mixture gives
$$
 d(L+8g)\ge (2W-L)\eta .
$$

## 3 · An integrated bound independent of the source spectrum

Set $`v=\|QVP\|\le g`$ with projections extended to the whole system. For any initial unit vector in the ready subspace we claim

```math
 \boxed{\displaystyle\int_{\mathbb R}\ell(P_E(a))\,da\le2\pi v^2.} \tag{1}
```

This step needs no stationarity. In the $P,Q$ decomposition write

```math
 H(z)=\begin{pmatrix}A&K^\dagger\\ K&B+zI\end{pmatrix},
 \quad K=QVP,\qquad
 F(z)=\langle e^{-iA}\psi,P e^{-iH(z)}\psi\rangle .
```

For $`\mathrm{Im}\,z\le0`$ the evolution at nonnegative time is contractive. The derivative of the squared norm is $`2\mathrm{Im}\,z`$ times the squared norm of the $Q$ component. Thus $F$ is analytic and bounded by one in the lower half-plane. On the real axis $|F(a)|^2\le1-P_E(a)$.

At $z=-iy$ with $y>0$, denote the two evolved components at time $t$ by $f_t,k_t$. The second starts at zero. Variation of constants gives

```math
 \|k_t\|\le\int_0^t e^{-y(t-s)}v\|f_s\|\,ds\le v/y,\qquad
 |F(-iy)-1|\le\int_0^1 v\|k_s\|\,ds\le v^2/y .
```

For $y>v^2$ apply the subharmonic mean inequality to $\log|F|$ using the disk map $z=-iy(1+w)/(1-w)$. The logarithm is bounded above by zero, so the boundary upper limit suffices even at zeros. Uniform angle maps to density $y/[\pi(a^2+y^2)]$. Consequently

```math
 \int_{\mathbb R}\frac{y^2}{a^2+y^2}\ell(P_E(a))\,da
 \le -2\pi y\log|F(-iy)|
 \le -2\pi y\log(1-v^2/y).
```

Monotone convergence as $y\to\infty$ proves (1). By convexity of $\ell$, averaging (1) gives
$$
 2\pi v^2\ge (2W-L)\ell(\eta).
$$
This implies the claimed lower bound on $v^2/W$. In particular, if the error tends to zero, $\liminf v^2/W\ge\lambda/\pi$. Since $g\ge v$, we may now choose $m\to\infty$ with $L=o(g)$ in the level count of Section 2, giving $\liminf dg/W\ge p/4$. If only nonnegative offsets are allowed, the integrated estimates use $W-L$ in place of $2W-L$ and retain only the supply side of Section 2.

## 4 · The joint price of energy and coupling

At a fixed offset let $h$ denote the applicable fraction $h_\pm(x)$ in Section 2. The mean $\ell(P_E)$ is at least

```math
 \ell(u_0)+F_{p_r}(h),\qquad
 F_z(h)=h\log\!\frac{h}{h-z},\quad h>z .
```

Use $F_z(z)=+\infty$ for $z>0$. To see this, split the trials into the two groups of weights $1-h,h$. Their conditional mean probabilities are bounded above by $u_0$ in the first group and constrained to average at least $\eta$ overall. By Jensen's inequality within each group and convexity, the smallest cost occurs when the probabilities are as close as allowed, namely $u_0$ and $u_0+(\eta-u_0)/h$. Substitution gives the formula. At $h=1$ it reduces to $\ell(\eta)$.

The function $F_z$ is decreasing and convex on $(z,1]$ with second derivative $z^2/[h(h-z)^2]$. Write $U=W-L$ and
$$
 H_+=\frac{\mathbb E\min(E+r,U)}{U},\qquad
 H_-=\frac{\mathbb E\min(S-E+r,U)}{U}.
$$
These are the averages of the two tail functions over $[0,U]$. Integrate the conditional bound, using Jensen in $x$, (1), and the unconditional bound on $[-L,0]$. This yields
$$
 \boxed{2\pi v^2\ge L\ell(\eta)+
 U\big[2\ell(u_0)+F_{p_r}(H_+)+F_{p_r}(H_-)\big].} \tag{2}
$$
For any subsequence with $v^2/W\to c<\infty$ and $H_\pm\to h_\pm$, the choices above give
$$
 F_p(h_+)+F_p(h_-)\le2\pi c .
$$
Both $h_\pm$ must strictly exceed $p$. Since $F_p(1)=\ell(p)$, equality in the minimum coupling coefficient $c=\ell(p)/\pi$ forces $h_+=h_-=1$. In particular $\mathbb E E\ge UH_+-r$ and $S-\mathbb E E\ge UH_--r$. At minimum coupling, $S\ge(2-o(1))W$ and both energy requirements hold with probability tending to one at every fixed fraction below $W$.

For example, at $\lambda=1$ and $\epsilon=0.02$, $p\approx0.6121$. If $v^2/W$ has upper limit $0.35$, even allowing the best possible headroom $h_-=1$, the necessary lower limit on the mean energy divided by $W$ is about **0.757**. The [script](supply.py) computes it by inverting (2).

A large energy range, an energetic initial state and an interaction that can use that energy are distinct requirements. These bounds are necessary. No sufficiency claim, hardware observation or proof of a unique microscopic law follows. In particular, a different source at each offset, external work, a coupling that changes with the setting or modified flip statistics can invalidate the comparison. This is a written mathematical argument for review.
