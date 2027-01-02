# Measuring a scaling exponent by comparing two sizes

**R573 · Matched control experiment**  
[Simulation](scan.py) · [Results](scan.txt) · [Lean statements](Odds.lean) · [Axiom log](Odds-log.txt)

[Record](Record.md) uses a prescribed distribution of sizes. Here the size pair may be discrete, continuous or mixed, and its law may depend on shape. In exchange, we need two preparations with a common response apart from the change in scale. The calculation also gives the exact error when that matching fails.

## 1. Put the two readings in order

Let $x_1=x$ and $x_2=y$ denote half the log odds of a size comparison against a fixed reference. Put

$$
 p(z)=\frac{e^{2z}}{1+e^{2z}},\qquad
 g(z)=1-p(z)=\frac1{1+e^{2z}} .
$$

Use three fresh readings per member of the pair.

* The orientation bit $B_i$ has chance $p(x_i)$ of being one. Use $O=B_2-B_1$. A tie contributes zero.
* A complementary comparison $T_i$ has chance $g(h+x_i)$ of being one. Varying the reference changes the log control $h$.
* A sign $`Y_i\in\{-1,1\}`$ has mean $g(u+c+kx_i)$ at log control $u$. The offset $c$ may change between pairs but is shared within each pair.

For the last reading, multiply the intended phase $e^z$ by a fresh random exposure $s$ with unit exponential density. If the conditional sign mean is $\cos(se^z)$, averaging gives $`\int_0^\infty e^{-s}\cos(se^z)\,ds=g(z)`$. This requires nonzero phase amplitude, whose absolute normalization is absorbed in $c$.

Draw the orientation bits independently of the other readings conditional on the pair and its parameters. Use the same $u$ on both sides and the same $h$ on both sides. Define the ideal areas by integrating conditional mean differences over controls,

```math
 A=\int_{\mathbb R}\mathbb E[O(Y_1-Y_2)\mid u]\,du,\qquad
 C=\int_{\mathbb R}\mathbb E[O(T_1-T_2)\mid h]\,dh .
```

The pair law remains fixed across settings. The experiment below samples uniform controls on a finite grid.

## 2. What cancels and what survives

For real $a,b$,

```math
 \int_{\mathbb R} [g(t+a)-g(t+b)]\,dt=b-a .
```

A primitive is $t-\frac12\log(1+e^{2t})$. The difference of the translated primitives tends to zero at the upper end and $a-b$ at the lower end. Monotonicity gives absolute integral $|b-a|$. With $w=p(y)-p(x)$ and $\mathbb E|x-y|<\infty$, the conditional mean contrasts are absolutely integrable after averaging over pairs. Hence

$$
 \boxed{C=\mathbb E[w(y-x)],\qquad A=kC.}
$$

Since $p$ increases strictly, $C>0$ whenever unequal pairs have positive probability. No estimate of the offsets, or even of individual $x,y$, enters the ratio.

If the two offsets are $c_1,c_2$, with integrable difference, the exact bias is

$$
 \frac AC-k=\frac{\mathbb E[w(c_2-c_1)]}{C}.
$$

In particular $c_i=c+\delta x_i$ produces the apparent exponent $k+\delta$ at every control. Repetition alone cannot separate these effects. The [Lean file](Odds.lean) checks the translated integral, pair and drift identities, and finite weighted sums in namespace `Sweep`. The mixture, measurement and uncertainty arguments here are written proofs.

## 3. A finite scan with simultaneous bounds

Choose $u,h$ independently and uniformly among $J$ equal-bin midpoints in $[-H,H]$, independently of the prepared pair. Let $\widehat A,\widehat C$ be $2H$ times the sample means of the respective oriented differences. Suppose $H>3$ and all shifts $x_i,c_i+kx_i$ lie in $[-3,3]$, as checked in the simulation. For either mean area the deterministic error is bounded by

$$
 b_H=2e^{-2(H-3)}+2H/J.
$$

On the positive tail bound each translated $g$ by $e^{-2(t-3)}$. On the negative tail use the corresponding bound on $1-g$. Integrating both terms on both tails gives the first allowance. For a monotone curve each bin's midpoint error is at most half its width times the drop across it. The two drops sum to at most two over the whole scan, giving the second allowance.

For $M$ cases of $n$ independent pairs each, set

$$
 r=\sqrt{2\log(4M/\alpha)/n},\qquad
 u_A=4Hr+b_H,\qquad u_C=2Hr+b_H .
$$

The two trial scores lie in $[-2,2]$ and $[-1,1]$. The bounded-variable inequality and a union bound over $2M$ means give simultaneous error radii $u_A,u_C$ with probability at least $1-\alpha$. When both lower endpoints are positive the area ratio lies in

$$
 \left[\frac{\widehat A-u_A}{\widehat C+u_C},
       \frac{\widehat A+u_A}{\widehat C-u_C}\right].
$$

If the denominator cannot be separated from zero, abstain. Under drift the band covers the shifted area ratio.

[The run](scan.txt) used $M=5$, $n=700{,}000$, $H=6$, $J=8192$ and $\alpha=0.01$. The allowances were approximately $0.00642235$ for deterministic error, $0.118266$ for total numerator error and $0.062344$ for total denominator error. Sixty percent of pairs used a fixed pair of sizes and the stretched simplex boundary from [paired.py](paired.py). The rest used random sizes and a regular boundary. Each pair was randomly ordered.

| Synthetic input | Area ratio | Simultaneous 99% band |
|---|---:|---:|
| 3D | 0.66520 | 0.59547 to 0.73894 |
| 4D | 0.99259 | 0.91404 to 1.07566 |
| 5D | 1.21249 | 1.12780 to 1.30206 |
| 3D with volume power $2/3$ | 1.00562 | 0.92665 to 1.08914 |
| 3D with drift $\delta=1/3$ | 1.00370 | 0.92483 to 1.08709 |

Coverage applies before display rounding. Under the pure Regge phase law and comparison odds proportional to volume raised to power $\mu$, $k=2(d-2)/(d\mu)$. Both altered three-dimensional designs imitate four dimensions. Each defeats a different assumption.

## 4. A threshold control without a phase

For the [flat scale contrast](Metric.md) of R572, uniform dilation by $s$ multiplies conductances by $s^{d-2}$. With fixed coupling, a difference $Z$ of Gaussian scale amplitudes has variance multiplied by $s^{2-d}$. For $x=\frac12\log(W/W_0)$ based on physical volume, this gives the more general test model

$$
 Z_i^2\ \overset{\rm law}{=}\ R_0 e^{-kx_i}D,\qquad k=2(d-2)/d.
$$

Here $R_0>0$ is shared within each matched pair. The noise factor $D$ has the same conditional law on both sides and is positive and finite almost surely. A squared standard normal is one example. Use the threshold bit $`\mathbf1\{Z_i^2>e^u\}`$ in place of $Y_i$, with the orientation still independent. In common units let $L=\log(R_0D)$. For calculating the mean difference we can use one auxiliary draw of $L$ for both sides. The two indicators as functions of $u$ then drop at $L-kx$ and $L-ky$, so their signed area is exactly $k(y-x)$. Averaging gives the same $A=kC$, without requiring a finite mean of $L$.

The logistic tail allowance for the phase scan does not apply to this new numerator. One valid truncation allowance is

```math
 |k|\,\mathbb E\!\left[|x-y|\,
 \mathbf1\{|L|+\max(|kx|,|ky|)>H\}\right].
```

Indeed the entire interval between the jumps lies inside the window unless the indicated event occurs. The midpoint bound still holds by monotonicity. The table above tests the phase version only. [Four](Four.md) gives a simpler comparison for Gaussian contrasts when the question is specifically whether the exponent matches four dimensions.
