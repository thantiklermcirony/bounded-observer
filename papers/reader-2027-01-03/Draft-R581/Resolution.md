# What a quiet detector can rule out

**Bounded Observer R581 · Research note · 2 January 2027**  
[Direct circuit](interference.py) · [Aer counts](interference.txt) · [Price calculation](price.py) · [Table](price.txt) · [Lean identities](Fold.lean) · [Jitter](Jitter.md)

Agent 3 asked how to choose angles that reveal a known microscopic difference. The [targeted experiment](../Draft-R578/Angles.md) answers that question for the [R577 family](../Draft-R577/Range.md). Change the question. Suppose the alternative has arbitrary finite range, with no common upper limit. How small can we certify its **mean coherent discrepancy** to be if every trial is quiet? There is an exact answer for two measurement designs.

## A matched comparison

Use the walk and the plus launch from [R578](../Draft-R578/Rigid.md). Let the hidden unitary on minus be $D(y)\in U(2)$, a finite Laurent polynomial in one angle. Define

```math
 q(y)=\tfrac18\|I-D(y)\|_F^2=\tfrac12-\tfrac14\mathrm{Re}\,\mathrm{tr}\,D(y),\qquad Q=\int q\,d\nu
```

with $\nu$ uniform on the whole circle. This is a phase-sensitive disagreement probability at a particular port. It gives no pointwise error limit and no universal statement about a processor. Assume fresh independent trials of one fixed walk with ideal preparation, readout and no losses. An angular setting can be selected exactly, including by ideal continuous randomization. Each trial costs two walk steps, then one bit. The original three-site detector gives

```math
 p(y)=\tfrac14\sin^4 y\left|1-\tfrac12\mathrm{tr}\,D(y)\right|^2
       \ge (w(y) q(y))^2,\qquad w(y)=\sin^2 y .
```

Equality holds for special unitaries. A different two-mode detector below reads $q$ itself. Allow classical adaptive settings. Require a decision to certify the stated upper bound whenever all $N$ bits are zero, whatever the settings. A false certificate must have probability at most $\alpha$ at each fixed walk. Other records may return no conclusion. This is the **all-zero decision problem**, with no promise of giving an answer under noisy operation.

Put $\epsilon=1-\alpha^{1/N}$, $a=\sqrt\epsilon$. The smallest possible common upper bounds on $Q$ are

```math
 B_{\rm old}=\int\min(1,a/w)\,d\nu
 =\frac{2}{\pi}\left(\arcsin\sqrt a+\sqrt{a(1-a)}\right),\qquad B_{\rm direct}=\epsilon .
```

Take the integrand to be one at $w=0$. These answers still hold if the walk coincides with the reference through any **fixed finite** derivative order at the quarter turns.

| Target upper bound on Q | Best original detector | Direct detector |
|---|---:|---:|
| 10% | 120,528 | 44 |
| 5% | 1,934,456 | 90 |
| 1% | 1,210,231,069 | 459 |

These are theoretical trial budgets at 1% error probability. The direct design requires coherent controls the original design does not use. This is neither a measured speedup nor an estimate of the cost of a cloud job. An experiment testing an individual known alternative can be much shorter.

## Optimal sampling and a matching obstruction

For the original detector draw angles independently with density proportional to $1/w$ on $w>a$ and zero elsewhere relative to $\nu$. Draw $\cot y$ uniformly between $\pm\sqrt{(1-a)/a}$ in the first half-circle and add $\pi$ with probability one half. On this active region,

$$
 q \le a/w + (p-a^2)/(2aw)
$$

by squaring $wq-a$. Elsewhere use $q\le1$. Integrating shows that $Q>B_{\rm old}$ forces the design's mean click rate above $\epsilon$. The probability of all zeros is then below $\alpha$. Elementary integration gives the displayed bound. The direct design just draws uniformly. The [Lean file](Fold.lean) checks the pointwise inequalities and the matrix cancellations. The integration, experiment and optimality argument are written proofs.

For the converse take any proposed smaller bound. Choose $`a'<a`$ close enough that $f(y)=\min(1,a'/w(y))$ has mean above the proposal. Approximate this continuous function uniformly from below by a real trigonometric polynomial between zero and one. For instance take a Fejér mean within $`\delta<a'/2`$ and subtract $\delta$. Multiply by

$$
 [1-\cos^{2m}(2y)]^L
$$

to impose the quarter-turn equalities. As $m$ increases this factor tends to one except at the four anchors. For sufficient accuracy and finite $m$ the resulting polynomial $`q_*`$ still beats the proposal in mean.

This is a physical competitor in the stated mathematical class. Put $`d=1-2q_*`$. By the scalar [Fejér–Riesz factorization](https://arxiv.org/abs/2005.11920), take a polynomial $b$ with $|b|^2=1-d^2$ on the circle. Then

```math
 D_*=\begin{pmatrix}d&-\bar b\\b&d\end{pmatrix}
```

is a finite Laurent special unitary. It has discrepancy $`q_*`$ and gives $p\le(a')^2$ at **every** setting. At anchors $`q_*`$ vanishes to order at least $2L$, hence $b$ vanishes to order at least $L$. Thus $`D_*-I`$ vanishes through derivative order $L-1$. Even after any history of zero outcomes the next chance of zero exceeds $1-\epsilon$. The false certificate probability exceeds $\alpha$, including for randomized adaptive settings. For the direct design use a constant strictly below $\epsilon$ in place of $f$ and the same anchor construction. This proves sharpness in both classes.

In particular the original cost scales as the inverse fourth power of the desired bound, the direct cost as the inverse first power. If the apparatus has only finitely many possible angles, a continuum claim fails without further assumptions. Multiply a constant near one by one analogous factor $[1-\cos^{2m}((y-y_j)/2)]^L$ per available angle. One gets exact zeros at every available setting with uniform mean arbitrarily near one. For a **specified discrete deployment distribution**, direct sampling of that distribution still bounds its own mean.

## How to read the discrepancy directly

Prepare an equal coherent superposition of two mode pairs $(x,z)=(0,0)$ and $(\pi/2,\pi/2)$. Keep the usual plus launch and maximally mixed spin, for instance by retaining its untouched Bell partner. Apply $X$ to spin on the first path before and after the two steps. Recombine the modes and count the antisymmetric outcome. Access to relative phases is essential.

Let $y_1,y_2$ be the actual angles, common to the paths at each step. They need not be equal. On the first path the branch stays plus and the net spin operator is $R=\exp[-i(y_1+y_2)Y]$. On the second path the diagonal blocks vanish and the off-diagonal block of the unmodified walk is $B(y)=-iY\exp(-iyY)$. The path goes plus to minus and back. Writing $B_j=B(y_j)$ gives

```math
 R=-B_2 B_1,\qquad S=-B_2 D(y_2) B_1,\qquad
 \Pr(-)=\tfrac18\|R-S\|_F^2=q(y_2).
```

The first hidden operation never acts on the launch. Even if $D$ depends also on the other angles this reads its value only on the second path at the second step. No conclusion follows for unsampled slices. Common drift cancels from the reference comparison, but still changes the sampled distribution of $y_2$.

The ideal [aligned](aligned.qasm), [half](half.qasm) and [opposite](opposite.qasm) QASM circuits simulate the two modes as a path qubit with explicit conditional rotations. They do not establish that an unknown device offers these controls. A relative phase of $\pi$ can hide a sign reversal exactly. A common phase error between paths, unequal settings or lost coherence needs its own control.

## What a matched control would cost

Suppose an independent fair choice on each trial can replace the signal by its matched ideal version, keeping the **same** nuisance reference path. For normalized signal, ideal and reference vectors $s,t,r$, take $`q=\|s-t\|^2/4`$. The two click probabilities are $`\|s-r\|^2/4`$ and $`\|t-r\|^2/4`$. Their average is at least $(1-\sqrt{1-q})/2$ by Cauchy–Schwarz on $s+t$. By convexity the same lower bound holds with $Q$ after averaging. Thus for $\epsilon<1/2$, zero clicks bound $Q$ by $4\epsilon(1-\epsilon)$. A 1% bound at 99% confidence costs 1,836 total trials. With a scalar relative phase as sole nuisance and real normalized trace, the average click probability is $(1-(1-q)\cos\delta)/2\ge q/2$, giving 919 trials. These are sufficient ideal budgets under the stated control assumptions. Switching must not change the nuisance distribution. In particular there is no claim that a device of unknown construction supplies this switch.

The next laboratory question is whether one can realize those shared paths and the matched switch with independently checked errors. The local BO-QVC software replay is a different test. Its Gate 2 generates synthetic hits. No observation of these new modes is being claimed.
