# How to keep the test honest when speeds vary

[R82](../README.md) · [Exact spin check](check.py) · [Results](results.txt) · [Lean](Mirror.lean) · [Axioms](Lean-log.txt)

Real beams have widths. Even a perfect collision law can miss the one-quarter target when the rapidities are uneven. There is an exact correction, and the corrected test bounds how much the two orders can differ on any spin input.

## Two independent choices

Make two fair choices. Prepare singlet 12 or singlet 23 with a mixed remaining spin. Arrange the collisions in forward or reverse order. Always ask whether 13 exits in a singlet. Keep the same distribution of rapidities and hidden variables in all four settings.

Let $x,y,z$ be the **signed** arguments of the exchange matrices at the two adjacent gaps and the outer gap, respectively. Their magnitudes are calibrated from the corresponding exchange probabilities by $|x|=\sqrt{1/p-1}$. Signs may be statistically dependent. They must be assigned to the same pairs regardless of the choices. This covers classical mixtures of these unitary histories. General quantum memory between collisions lies outside the proof.

Write $D=(1+x^2)(1+y^2)(1+z^2)$. Swapping labels 1 and 3 interchanges $x,y$ and reverses the order. Average the two probabilities in [Bridge](../Bridge/README.md) and their reflected versions. For each history the answer is

$$
M=\tfrac14+\frac{3}{8D}\left[(z-x-y)^2+z^2(x-y)^2\right].
$$

The observer can calculate the following baseline without knowing any signs,

$$
B=\tfrac14+\frac{3z^2}{8D}(|x|-|y|)^2 .
$$

Subtract it and the remainder has a fixed sign,

```math
M-B=\frac{3}{8D}\left[(z-x-y)^2+2z^2(|xy|-xy)\right]
\ \ge\ \tfrac18\|L-R\|_{\rm op}^2 .
```

For nonzero $z$ the baseline is attained exactly when $z=x+y$ and $xy\ge0$. For $z=0$ it requires only $x=-y$. Eight is sharp when $x,y$ have the same sign. The bound compares internal amplitudes after the common phases are fixed. It applies to each signed history under the specified coupling of the two orders.

## A finite packet

For elastic scattering diagonal in the rapidity tags, a spin-only inclusive trace integrates these probabilities against the joint rapidity distribution. The inequalities therefore survive arbitrary classical mixing of tags and assigned signs under the matching condition. An exact zero average of a nonnegative residual forces zero almost everywhere under the sampled distribution. It says nothing about unvisited regions.

Calibrate the magnitudes on the **same joint tags**. Averaging the three pair probabilities separately before the nonlinear transformation can give the wrong baseline. [Packet](../Packet/README.md) gives two states with identical pair reductions that change another spin statistic. With tag-dependent probe gain $g>0$, subtract $1/4+g(B-1/4)$ from the detector mean. The result bounds the average of $`g\|L-R\|^2/8`$. To bound the unweighted average this way requires a lower bound on gain or an explicit reweighting with controlled noise.

For the candidate $x=(\theta_1-\theta_2)/\pi$, $y=(\theta_2-\theta_3)/\pi$, $z=x+y$, put each $\theta_i/\pi$ in a band of half-width $w$ about equally spaced centers. Then $|x-y|\le4w$ and $0\le B-1/4\le 6w^2$. At $w=0.01$ the worst shift is at most 0.0006. [The check](check.py) tests 125 triples of rational tags and all eight sign choices, plus the zero outer gap exception. This estimate concerns internal probabilities and ideal acceptance. Finite flight times, background and calibration errors need separate budgets.

## What one scale cannot do

A continuous positive curve $f(u)=u[1+0.1\cos(2\pi\log_2 u)]$ for positive $u$, extended oddly with $f(0)=0$, passes every doubling test. It misses $f(3)=f(1)+f(2)$ by about 0.5583. An unequal pair can reveal the failure.

There is a shortcut in the exact continuum limit. Check saturation only at $(u,u)$ and $(u,2u)$ for **every** $u>0$. In the independent model [Synthesis](../Synthesis/README.md) implies double and triple scaling. Then $t\mapsto f(e^t)/e^t$ has periods $\log 2$ and $\log 3$. Their ratio is irrational since no positive powers of two and three coincide. Integer combinations give arbitrarily small positive periods by the pigeonhole principle applied modulo one period. Their multiples are dense. Continuity makes the function constant. For the sign, continuity of the full nondegenerate channel suffices to prevent jumps between the two coherent choices. Without sign regularity this shortcut fixes the magnitude while independent sign choices on distinct dilation orbits can remain.

The two-shape shortcut is a written argument. Lean proves the scalar identities and bounds. The combined formal theorem uses all positive pairs and needs no sign regularity.
