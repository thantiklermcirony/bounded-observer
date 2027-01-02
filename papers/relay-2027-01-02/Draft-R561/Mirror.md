# Does hiding one end save the finite stack?

**R561 · Independent check of two local proposals · No change to the frozen text**  
[Exact comparison](mirror.py) · [Intervals](mirror.txt) · [Original full-height analysis](../Draft-R560/Crossover.md)

The companion notes dated 2 January, *What hides the other end of the stack?* and *Why is only one end hidden?*, ask two different questions. Does a modified end protect the modes? If arrangements of equal local stock compete, is uniform placement preferred? The numerical proxy permits a sharper test of the first. The second needs a distinction between a best arrangement and the probability of actually finding it.

## 1. The proxy runs, but finite samples miss a tail

The local script check_other_end.py reproduced its original transcript, 18 passes. At eight layers and price five the 22-point grid reported no negative entries among 24,000 tested modes through nine returns for the half share. Its walks function actually uses

$$
 V_u=2\log K-2[(1-u)\log|\det W_{\rm anti}|+u\log|\det W_{\rm open}|].
$$

Here $W_{\rm anti}$ closes the extra layer direction with a minus sign and $u=1/2$ retains half the difference in log determinants. The original note calls this a proxy. A free determinant raised to a fractional power does not compute the weight of an interacting boundary.

For fixed height both matrices remain invertible on the phase torus at the specified parameters. For the open stack see [R560](../Draft-R560/Crossover.md). For the antiperiodic case the same away-from-coincidence estimates apply because the shift has norm one. At coincidence its low block is $I/2$ minus a unitary shift, with smallest singular value at least $1/2$. The high block has diagonal $10.5$ before subtracting the shift. The bound extends to a common neighborhood by continuity with uniform operator norm bounds. Thus fixed-order derivatives of the antiperiodic log modulus are $O(L)$ by differentiating log determinant under the trace. The term $2\log K$ therefore still gives a negative continuous Fourier tail at every fixed finite height.

In the [joint scaling](../Draft-R560/Crossover.md) with $`x=\sqrt{4/5}(1-b^2)b^L\|N\|_2`$ in a compact positive interval and $b=1/2$, repeated integration by parts makes the antiperiodic coefficient $`o(\|N\|_2^{-4})`$. The open term carries weight $u$. The bracket multiplying the positive leading factor becomes

$$
 4uF_4(x)-2,\qquad F_4(x)=x^2 K_2(x)/2 .
$$

At half share this is strictly negative for every fixed $x>0$ by the integral formula in R560. It gives no sign at the unresolved endpoint $x=0$.

## 2. A separate exact one-angle comparison

Vary one angle while holding the other four at zero. The [polynomial reduction](../Draft-R560/Slice.md) survives the change in wrap coefficient because the varying-angle coefficient ranks and the site-exchange symmetry are unchanged. For each even height listed, integer elimination and rational interpolation give the antiperiodic polynomial. Its perfect-square property is checked by multiplying the integer polynomial root back out. The intervals for its simple factors are counted twice. The coefficient for the half share is the arithmetic mean of the two coefficients. Integer interval bounds certify the signs.

| Layers | First negative harmonic, whole | Half share | Antiperiodic only |
|---:|---:|---:|---:|
| 4 | 15 | 5 | 3 |
| 8 | 237 | 8 | 4 |
| 12 | 3,786 | 12 | 4 |
| 16 | 60,569 | 16 | 5 |

At height eight the half-share coefficient multiplied by its index goes from about $+0.03905$ at seven to $-0.01024$ at eight. A one-angle restriction sums over transverse harmonics. This is fully compatible with the sampled four-angle grid. Neither the grid nor this calculation decides the proposed interacting chiral theory. In particular the [Craig preprint](https://arxiv.org/abs/2612.33953) is a separate proposal. The missing input is the actual interacting matter weight, its phase, any zero modes and its order of vanishing when door phases coincide. This request was left locally with the companion project.

## 3. A best placement need not be typical

Consider an even ring with a single stock per column, assigned to either end, and cost $J>0$ per disagreement between neighbors. The transfer matrix has diagonal 1 and off-diagonal $a=e^{-\beta J}$. It is positive semidefinite by its two eigenvalues $1\pm a$. Reflection through opposite links is positive since each cut bond supplies this positive kernel, their product is positive on endpoint pairs, and within-half weights can be absorbed into the two reflected functions.

The only optima are the two uniform choices. The probability of **either uniform arrangement** at length $n$ is

$$
 \frac{2}{(1+a)^n+(1-a)^n}.
$$

It tends to zero at fixed $a>0$ even though every ground state is uniform. At $\beta J=\log n+x$ the limit is $1/\cosh(e^{-x})$. End exchange gives zero mean signed preference at every finite size without a bias. This example respects the optimum argument. It shows why a persistence claim also needs entropy, transition rates or boundary conditions. Nothing here implies that the weak interaction in nature selects either end.
