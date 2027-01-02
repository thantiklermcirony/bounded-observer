# A bound pair can open the uncapped ring

Mathematical draft for review. This concerns the smooth-time, unmarked **Bare** operator in the local join-scout draft *Does pull hold it?*, extended to all ring sizes. The construction of the model, the three pulls and the proposed large-ring dispersion calculation are the scout's. Here is a way to justify a positive ballistic share for the exact folded graph. This is a hand proof, with no claim of priority, formal verification or physical measurement.

## Claim

Take two particles. Write $V\ge2$ for the integer circumference and $1\le d\le \lfloor V/2\rfloor$ for their shorter separation. Use the square-root multiplicity convention of `Bare`, hopping $h>0$, making $m>0$, zero price on size and $g>0$. Let the diagonal be $g f(d)$ with $f(d)=d,\ \log(1+d)$ or $-1/(1+d)$.

There exist $c,q>0$ and integers $D,L_0$ such that **every single adjacent start** $|L,1\rangle$, $L\ge L_0$, satisfies

```math
\liminf_{t\to+\infty}
\Pr_{L,1}\{V\ge L+ct,\ d\le D\}\ \ge q .
```

The same holds in reverse time with $|t|$, since the Hamiltonian and initial coordinates are real. The probability means squared norm of a projection at the specified time. No repeated observation or individual particle trajectory is assumed. In particular the mean circumference grows at least linearly in the long run. The constants depend on the couplings and need not be large. This says nothing quantitative about an eight-place start, the three-particle case or the full asymptotic speed.

## 1. Separate the size from the separation

The two gaps are $d,V-d$, up to exchange. Away from the fold $V=2d$ and the first few sizes, either particle can hop to increase $d$, so the link to $d+1$ at fixed size is $a=2h$. There is also the link $(V,1)\leftrightarrow(V+1,2)$ of strength $m$. The large gap cannot make or remove a place there. All other exceptions have $V\le 2d+C$ for a fixed constant $C$. Motion has bounded norm by the uniform bound on degree and link weights. The exact operator $H$ is thus self-adjoint on the diagonal's natural domain.

Extend just the regular links to the cylinder $(V,d)\in\mathbb Z\times\mathbb N_{\ge1}$, with the same diagonal. Call this operator $H_0$. With inverse Fourier factor $e^{iKV}$, the fibre $J(K)$ is a half-line Jacobi matrix, first link $J_{21}=a+m e^{-iK}$, all later links $a$. A phase change and alternating signs turn the off-diagonals into $-r(K),-a,-a,\ldots$, where

$$
r(K)=\sqrt{a^2+m^2+2am\cos K}.
$$

The two ways to increase separation differ by one unit of circumference. Their interference is exactly where the dispersion comes from.

## 2. An isolated band with nonzero speed

On $`0<K<\pi`$, $r>0$. In the growing-pull cases the diagonal tends to infinity, giving compact resolvent by bounded perturbation. In the falling case the free half-line operator has bottom $-2a$, and the decaying diagonal and first-link change are compact. A normalized Dirichlet sine on the $N$ consecutive sites $N+1,\ldots,2N$ has Rayleigh quotient at most

$$
-2a\cos(\pi/(N+1))-g/(1+2N)<-2a
$$

for large $N$. Hence all three cases have an isolated lowest eigenvalue $E(K)$. In the gauged basis a ground vector $u$ can be taken nonnegative by taking absolute values, and is strictly positive by its recursion. The first component determines the rest, so the eigenvalue is simple. On any compact interval inside $(0,\pi)$ the eigenvalue and normalized vector are smooth by the local resolvent contour formula and the fixed positive first component. Returning to the original basis, choose the phase of $\phi(K)$ so that $\phi_1=u_1>0$.

Differentiating the eigenvalue in the gauged basis gives

$$
E'(K)=\frac{2am\sin K}{r(K)}u_1(K)u_2(K)>0 .
$$

On a closed interior interval $I$ its minimum $v$ is strictly positive. The vectors have uniformly exponentially small tails there. To see this, choose a fixed tail cut $d_0$ so the diagonal minus $E(K)$ exceeds $2a+\delta$ on the tail, uniformly for $K\in I$. For the falling pull use the strict gap below $-2a$. The inverse tail operator has a Neumann expansion in the nearest-neighbour links, with ratio at most $2a/(2a+\delta)<1$. A source at the first tail site takes at least $j$ links to reach depth $j$.

## 3. Control the fold for all future times

Let $b\ge0$ be smooth with compact support inside $I$, of unit $L^2(dK/2\pi)$ norm. On the cylinder use the unit packet

```math
F_L(t;V,d)=\int b(K)\phi_d(K)
e^{iK(V-L)-itE(K)}\,\frac{dK}{2\pi}.
```

It solves the cylinder evolution. Its overlap at time zero with the adjacent state at $L$ is the positive constant $\alpha=\int b(K)u_1(K)dK/(2\pi)$, independent of $L$.

Let $P$ restrict to the actual ring coordinates. The mismatch $HP-PH_0$ cancels the diagonal, is bounded, and vanishes on inputs supported outside $V\le2d+C$ after enlarging $C$ by a few sites. For $V\le (L+vt)/2$, integration by parts $n$ times in $K$ gives

```math
\|F_L(t;V,\cdot)\|_2\le C_n(1+L+vt-V)^{-n}.
```

Indeed the absolute phase derivative is at least $L+vt-V$, all higher derivatives are bounded by constants times $t$, and the smooth vector amplitude has bounded derivatives. Summing squares over these $V$ gives norm $O((L+t)^{1/2-n})$. For the remaining $V$ in the mismatch region, $d\ge (L+vt)/4-C/2$. Parseval and the uniform exponential tail bound give norm $O(e^{-\gamma(L+t)})$ there. Thus

```math
\sup_{t\ge0}\|e^{-itH}PF_L(0)-PF_L(t)\|
\le\int_0^\infty\|(HP-PH_0)F_L(s)\|\,ds=o_{L\to\infty}(1).
```

This is the needed control of reflection at the narrow end. It compares one outgoing packet with the true evolution. It does not assume that every incoming wave returns in the same band.

Put $c=v/2$ and project onto $`A_t=\{V\ge L+ct,\ d\le D\}`$. The same nonstationary-phase estimate below $L+ct$ now uses $vt/2$ in the denominator and gives vanishing norm there at late times. Choose $D$ so the tail beyond it has norm below $\alpha/4$, uniformly in time by Parseval. Choose $L_0$ so the integrated mismatch is below $\alpha/4$. By unitarity the true evolution of $|L,1\rangle$ still has overlap $\alpha$ with the true evolution of $PF_L(0)$. Its norm in $A_t$ is therefore at least $\alpha/2-o_{t\to\infty}(1)$, by Cauchy–Schwarz and $`\|PF_L(0)\|\le1`$. This proves the claim with $q=\alpha^2/4$.

## Controls and interpretation

* **No pull is needed in one other regime.** With $g=0$, a decaying solution $u_d\propto z^{d-2}$ for $d\ge2$ gives $z^2=a^2/(r^2-a^2)$ and $E=-a(z+z^{-1})$. A bound state exists below the free band when $`r>\sqrt2\,a`$. Thus $m>(\sqrt2-1)a$ gives an interval with the same proof. The scout's $h=1,m=0.5$ is below this threshold. Absence of this channel alone would not prove localization.
* **Free empty space is insufficient.** At $h=0$, making only toggles each gap between 1 and 2, leaving every larger gap fixed. Every connected component has bounded size even at zero price. At positive price $eV$ and arbitrary hopping, energy conservation and $gf\ge-g/2$ bound $`\langle V\rangle\le(\langle H\rangle+\|H_{\rm motion}\|+g/2)/e`$, excluding any such positive ballistic share. A bound on an expectation does not impose a hard cutoff on measured distances. For a logarithmic pull the conserved-energy argument directly controls the logarithmic moment.
* **Finite archives.** Truncating the same graph at $V=M$ still gives recurrences. For an adjacent start at $L$, every term of order $`n<M+1-L`$ in the interaction-picture series agrees with the uncapped model under zero extension, because each link changes size by at most one. The norm difference up to time $T$ is at most $`2\sum_{n\ge M+1-L}(\|H_{\rm motion}\|T)^n/n!`$. The large-size and long-time limits matter. This explicit estimate complements R536's distinct finite simulation argument.
* **What the observer has to supply.** R553 supplies finite trace structure under its assumptions. At a fixed cap, calibrated projectors and time evolution would let a single real trace $`\mathrm{Re}\,\mathrm{Tr}(P_{A_t}U_t P_{L,1}U_t^*)`$ measure this share. An uncapped global finite trace of identity is unavailable here. R541's cost-selected cycle concerns a different selector, and R543's storage conditions do not select these links, pulls or clock. R536's relay ambiguity and R537's route comparison still apply to interpreting signals. A growing configuration label alone supplies no radar distances, internal clock, gravitational field equation or cosmological expansion measurement.
* **Several lumps.** Take a genuine four-particle make link at $V=2s,\ s\ge5$, changing the first gap from 1 to 2. In $(1,s-1,1,s-1)$ the four cross-cluster distances retain their multiset $`\{s,s,s-1,s-1\}`$. In $(1,s-2,1,s)$ the cross distances go from $`\{s,s-1,s-1,s-2\}`$ to $`\{s,s,s-1,s-2\}`$. The second insertion costs an extra $g[f(s)-f(s-1)]$ on top of the same within-pair cost $g[f(2)-f(1)]$. A size increment alone has no unique energy cost. This calculation answers a geometric question and leaves two-lump transport open.

The proof covers the two-particle smooth-time model. The marked, kicked, many-pair and self-gravitating cases remain open.

## Checks

[Finite calculations](Pair.md) · [Fold estimate](Review.md) · [Independent contact-moment argument](Horizon.md)

At cap 110, starting at 35, the joint share above or at $35+0.1t$ and within separation 4 was about 0.42, 0.39 and 0.26 for the specified linear, logarithmic and falling examples at $t=60$. These illustrate a finite-time observable. They give no certified constants for the infinite graph.
