# What does it cost to say before or after?

**Daniel John Murray · Bounded Observer R536 · Conditional paper results**  
[Exact unrestricted optimum](Optimal.md) · [Examples](Examples.md) · [Checks](spectra.py) · [Transcript](spectra.txt)

An event marks the origin of a sequence of states. How accurately could the same physical readout distinguish the two sides of that event? We allow imperfect readings but count their errors over the whole sequence. This gives a necessary and sufficient condition on the dynamics and the launch together.

Let $U$ be unitary on the cyclic space of $\psi$, a unit vector. Write $\psi_n=U^n\psi$ for integer $n$. A fixed binary effect $0\le X\le I$ gives the probability of reporting that the event has occurred. Set

$$
 E(X)=\sum_{n<0}\langle\psi_n,X\psi_n\rangle
       +\sum_{n\ge0}\langle\psi_n,(I-X)\psi_n\rangle .
$$

The states are tested separately. There is no disturbance from previous measurements in this definition. $E$ is total error under counting measure. Its partial sum divided by $2N$ on $`-N\le n<N`$ would be the average error for a uniform finite test. A small average can coexist with an infinite total. This criterion, the step, the equal cost of each mistake and the location of zero are modelling choices.

Let $\mu$ be the scalar spectral measure with $\langle\psi,U^n\psi\rangle=\int z^n d\mu(z)$, and $m$ normalized Haar measure on the unit circle. If $\mu=fm$, set

```math
 S=\sum_{k\in\mathbb Z}|k|\,|\widehat{\sqrt f}(k)|^2,\qquad
 \widehat g(k)=\int z^{-k} g(z)\,dm(z).
```

Set $S=\infty$ if $\mu$ has any singular part.

## 1. The best globally monotone reading

**Theorem.** The minimum of $E$ under the order $`U^*XU\ge X`$ is $S$. When finite it can be attained by a projection on the original cyclic space exactly when $f>0$ almost everywhere. A sharp measurement in an enlarged space always suffices when $S$ is finite.

**Proof.** Suppose $E(X)<\infty$. The translates $U^{-n}XU^n$ tend strongly to $0$ as $n\to-\infty$ and to $I$ as $n\to+\infty$. Indeed, their expectations on each $\psi_j$ tend to the indicated limits. For a positive contraction $Y$ we have $Y^2\le Y$. Apply this to the translates or their complements to obtain norm convergence on each $\psi_j$, then use density of the span and uniform boundedness.

Put $`A=X-UXU^*\ge0`$. Telescoping in both directions gives strong sums

$$
 \sum_{k\in\mathbb Z}U^kAU^{-k}=I,\qquad
 \sum_{k\ge0}U^kAU^{-k}=X .
$$

Thus $(Vx)(k)=A^{1/2}U^{-k}x$ is an isometry into a bilateral sequence space, $VU$ is the right shift of $V$, and $`X=V^*P_+ V`$ where $P_+$ keeps indices $k\ge0$. This realizes the ordered readout as a compression of the cut used in [the finite criterion](Window.md). Nothing about the dimensions or shape of space was used.

Take the Fourier transform of $V\psi$ to get a vector function $F(z)$ on the circle. The shift becomes multiplication by $z$. Equality of all scalar moments gives $`d\mu=\|F\|^2 dm`$. The error charge of coefficient $k$ occurs at exactly $|k|$ offsets, so

```math
 E(X)=\sum_k |k|\|\widehat F(k)\|^2
 =\iint\frac{\|F(z)-F(w)\|^2}{|z-w|^2}\,dm(z)dm(w)
 \ \ge\ S .
```

For the identity put $z=uw$, apply Parseval in $w$, then integrate the squared length of the geometric sum $(u^k-1)/(u-1)$ to get $|k|$. Tonelli allows infinite costs. The inequality uses the reverse triangle inequality pointwise. For attainment, in the cyclic spectral representation $L^2(\mu)$ embed $`x\mapsto\sqrt f\,x`$ into $L^2(m)$, take $P_+$ on Fourier coefficients and compress it. This commutes with shifts in the required intertwining sense. It has $F=\sqrt f$, attaining the lower bound.

When $f>0$ almost everywhere the embedding is onto, so the compression stays a projection. Conversely if $X$ is a projection, $`UXU^*\le X`$ makes $A$ a projection, too. Its shifts are mutually orthogonal and sum to $I$. Take any unit vector in its range. All its nonconstant moments under $U$ vanish, so its spectral measure is $m$. Every vector measure on the cyclic space is absolutely continuous with respect to $\mu$. Thus $m\ll\mu$, as claimed.

Compare established work on [Hardy-space Lyapunov observables](https://arxiv.org/abs/0909.4434) and [covariant positive operator measures](https://arxiv.org/abs/quant-ph/0212147). The extra issue here is the sum of both error tails for one launch and the price of requiring order on all states.

## 2. Even a reader allowed to reverse needs the same regularity

The [exact calculation](Optimal.md) gives $(\log 2)S\le\min_X E(X)\le S$ and identifies the middle term as an integral of the Jensen–Shannon divergence density. Both inequalities are strict for nonzero finite $S$. Here is a shorter independent route to the finiteness criterion with a weaker factor of $1/2$. It also gives useful finite-window bounds.

If $E$ is finite, the two complex spectral measures $\langle X\psi,\Pi(\cdot)\psi\rangle$ and $\langle(I-X)\psi,\Pi(\cdot)\psi\rangle$ have square summable moments on the negative and nonnegative sides respectively. Use Cauchy–Schwarz and $X^2\le X$ or its analogue for the complement. Subtract an $L^2$ density reproducing that half of each sequence. The F. and M. Riesz theorem, reflecting indices if necessary, makes each remainder absolutely continuous. See [Forelli on analytic measures](https://msp.org/pjm/1963/13-2/pjm-v13-n2-p14-p.pdf). Their original sum is $\mu$, hence $\mu=fm$.

Let $B$ have columns $\psi_n$ on the window $`-N\le n<N`$, $`G=B^*B`$, and $P$ keep the nonnegative columns. Let $E_N$ be the corresponding partial sum. Then

```math
 \tfrac12\|[\sqrt G,P]\|_{\rm HS}^2
 \le\min_X E_N(X)
 =\tfrac12\left(2N-\|\sqrt G(2P-I)\sqrt G\|_1\right)
 \le\|[\sqrt G,P]\|_{\rm HS}^2 .
```

The middle equality follows by taking the positive spectral subspace of $`B(2P-I)B^*`$, using the polar decomposition. The upper bound follows by realizing $B$ as $\sqrt G$ on the span of its columns via an isometry and compressing $P$ back. For the lower bound dilate the effect, setting

```math
 B'=\binom{\sqrt X B}{\sqrt{I-X} B},\quad
 Y=\mathrm{diag}(I,0),\quad
 H=\begin{pmatrix}0&B'\\B'^*&0\end{pmatrix},\quad Z=\mathrm{diag}(Y,P).
```

We have $`\|[H,Z]\|_{\rm HS}^2=2\|YB'-B'P\|_{\rm HS}^2=2E_N(X)`$. In an eigenbasis of $H$, replacing $H$ by $|H|$ only decreases this commutator norm, since $||a|-|b||\le |a-b|$. The lower diagonal block of $|H|$ is $\sqrt G$, giving the bound. Although the output space can be infinite we may restrict to the finite span of the columns of $B'$ and their $Y$ images for this calculation.

For completeness, the entries of $\sqrt G$ at any two fixed indices tend to the entries of multiplication by $\sqrt f$ on Fourier modes. For each trigonometric polynomial $h$, take $N$ large enough to contain its modes. Then for $t>0$,

```math
 \langle h,G(G+tI)^{-1}h\rangle
 =\min_p\left\{\|h-p\|_{m}^2+t^{-1}\|p\|_\mu^2\right\}
 \longrightarrow\int |h|^2\frac{f}{f+t}\,dm.
```

Here the norms are $L^2$ norms. The minimum is over the window polynomials, whose union is dense in $L^2(m+\mu)$. Complete the square to get both equalities. The left side is bounded by $`\min(\|h\|_m^2,\|h\|_\mu^2/t)`$. Integrate against $t^{-1/2}dt/\pi$ using dominated convergence and the scalar square-root integral. Polarize to obtain the entrywise limit. Each Fourier coefficient at lag $k$ crosses the cut $|k|$ times. Fatou's lemma on the squared entries gives $S\le 2E(X)$ as required.

## 3. Three separations worth keeping

* A flat spectrum on a proper arc gives a jump of $\sqrt f$ at either end. It has infinite cost by the chord integral, whose cross-boundary part includes a positive multiple of $`\int_0^\epsilon\int_0^\epsilon (x+y)^{-2}dx\,dy`$. A smoothly tapered spectrum can have finite cost while vanishing over half the circle, as in [the checks](optimum.txt). Spectral width alone cannot decide this.
* For a finite number of eigenfrequencies, every fixed effect has average error tending to $1/2$ on balanced windows. Each probability is a finite sum of phase differences. Both halves have the same mean in the limit, since every nonconstant phase averages to zero by geometric summation. This is consistent with the finite return argument in [Period](Period.md).
* For $F(z)=(2+z+z^{-1})/\sqrt6$, $S=1/3$. In the projection to nonnegative Fourier coefficients replace $e_1$ by $(10e_1+e_{-1})/\sqrt{101}$. The readings at offsets $-2$ through $2$ become $(1,105,525,602,605)/606$, with zeros before and ones after. These are nondecreasing on this orbit, yet their cost $32/101$ is strictly below $S$. Thus order on a single trajectory is weaker than global order even when the trajectory is cyclic. The [unrestricted optimum](Examples.md) is about $0.286717$. Whether the best unrestricted reader for this example can also be chosen ordered just on the launch is a separate question.

These results constrain a specified relation between physical motion and an internal readout. They leave open which physical step drives a real clock, which states nature supplies and why an observer would have access to the optimal measurement.
