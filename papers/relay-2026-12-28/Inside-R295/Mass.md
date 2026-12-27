# How much weight has to lie outside a full turn?

Daniel John Murray · Bounded Observer · R295 · 27 December 2026 UTC

[Guide](README.md) · [Four returns](Return.md) · [Minimum width](Threshold.md) · [Exact certificate](mass.py) · [Results](mass.txt)

A large spectral width could be caused by a very weak extra component. Does the conclusion from four missing returns disappear in that case?

**No.** Under the [common static preparation and return model](Return.md), if $p_1=p_{3/2}=p_2=p_3=0$, at least **5.498318119%** of the prepared spectral probability lies outside **every** closed interval of length $2\pi$ in tick units. The exact fraction $w_-$ is between 0.054983181193 and 0.054983181195. A seven-energy example attains it. The five-energy construction for [least total width](Threshold.md) solves a different extremum.

## Certificate

Pick any interval center $a$. Set $x=\cos((E-a)/2)$ and $f(x)=4x^3-3x$. Every $x<0$ comes from an energy outside the selected interval. Energies still farther out can fold back to $x\ge0$, which only weakens this count. At the four zeros, $\mathbb E f=0$ and

$$
 \mathbb E x^2=1/2,\quad\mathbb E x^4=3/8,\quad\mathbb E x^6=5/16 .
$$

For $b\simeq0.721619712557$ define the even sextic $Q$ by

$$
 Q(x)-f(x)=x(1-x)(x-b)^2
 \left[A x^2+A(1+2b)x+3/b^2\right],\qquad
 A=\frac{4+3(1+2b)/b^2}{2b(1+b)^2}.
$$

It majorizes $f$ on $[0,1]$, with contact at $0,b,1$. On the other half put $L(z)=Q(z)+f(z)$ for $0\le z\le1$. Its minimum is at $z\simeq0.541589554337$. Write $C=-L(z)\simeq1.877345545636$. We then have

```math
 f(x)\le Q(x)+C\,\mathbf1_{\{x<0\}}\qquad(-1\le x\le1).
```

Here are exact specifications and reproducible sign checks for the two parameters. On nodes $0,b,1,-z$, choose the unique weights $w_i$ matching normalization and the three even moments. This is ordinary interpolation at the four distinct squared nodes. Solve

$$
 L'(z)=0,\qquad \sum_i w_i f(x_i)=0.
$$

[The calculation](mass.py) supplies the explicit weights, clears denominators and forms the polynomial subresultants in $z$. Select the degree-21 factor of the resultant in $b$ and its unique real root between 0.7216197125570599 and 0.7216197125570601. The preceding linear subresultant gives $z$ as a rational function of that root. The program substitutes into **both original equations**, verifies denominators by polynomial inversion, and certifies signs by root isolation on the refined interval. The descending nonzero coefficient signs of $L'$ are negative, positive, positive, negative, negative. There are at most two positive roots by Descartes' rule. Since $L'(0)<0$, the certified root with $L''(z)>0$ is the only possible interior minimum. Its value is below zero, while $L(0)=0$ and $L(1)>0$.

The four positive weights are approximately $0.242985657771,0.455194496988,0.246836664048,0.054983181194$ in the indicated order. Equality in the majorant occurs on all four nodes. Thus the fixed even-moment expectation of $Q$ equals $-C w_-$. Any four-zero distribution satisfies

$$
 0=\mathbb E f\le -Cw_-+C\Pr(x<0).
$$

For sharpness, split the mass at each $x<1$ equally between energies $\pm2\arccos x$ and put the remaining mass at zero. Use the pure ray with the square roots of these seven weights for both preparation and test. All four amplitudes vanish, and only the pair from $-z$ lies strictly outside $[-\pi,\pi]$. The two energies $\pm\pi$ count as inside. This boundary convention matters.

## A bound with nonzero returns

Expand $Q=a_0+a_1T_2+a_2T_4+a_3T_6$ in Chebyshev polynomials. Then $a_0=-Cw_-$. For any interval center, the real parts of the four amplitudes are bounded in magnitude by $\sqrt{p_j}$ after the energy shift. Hence the out-of-band probability is at least

$$
 w_--\frac{\sqrt{p_{3/2}}+|a_1|\sqrt{p_1}+|a_2|\sqrt{p_2}+|a_3|\sqrt{p_3}}{C}.
$$

The [coefficient check](mass.txt) gives $(1+|a_1|+|a_2|+|a_3|)/C<1.28$. Thus if all four population probabilities are at most $10^{-4}$, every full-turn interval still misses more than **4.21%**. The noisy bound is conservative. Counts need simultaneous statistical bounds before they can replace population probabilities. The zero-return result has no sampling error because it is a mathematical implication, not an observation of zero counts.
