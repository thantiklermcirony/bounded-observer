[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R108/Journey/Accuracy.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Crossing a moving signal without a timed command

[Route](README.md) · [Field and geometry](Energy.md) · [Numerical witnesses](../../../../papers/observation-2026-12-24/Inside-R108/Journey/results.txt) · [Checks](../../../../papers/observation-2026-12-24/Inside-R108/Journey/check.py)

The packet has nonzero width. A gate near its path does not act at one sharp instant. The following estimate compares the actual time-dependent quantum transport with a sequence of gates sampled at the classical crossing times. It needs no adiabatic assumption or jump in a prescribed Hamiltonian.

## 1. A path estimate

For the moment use deterministic field means along the actual evolving scale $R(t)$. All other links are fixed. Write $C_j(t)=B_j(t)\cdots B_1(t)$ for the ordered product at the **same instant** on the unfolded path. In the frame $\bigoplus_j C_j(t)$ the Hamiltonian is the free hopping $H_0$ plus the connection term
$$
-i\sum_l P_l\otimes A_l(t),\qquad
P_l=\sum_{j\ge l}|j\rangle\langle j|,\quad
A_l=C_{l-1}^\dagger B_l^\dagger\dot B_l C_{l-1}.
$$
Indeed the product derivative gives the $l$ term in every $C_j^\dagger\dot C_j$ for $j\ge l$. Here a dot means differentiation in the dimensionless clock coordinate $t$. There are six nonzero terms, at the three outward sensing links and their reflected partners. No commutation of different register operations is required.

Let $\chi(t)$ be the free carrier from zero, let $s_l$ be the nominal crossing time of a bond, and write $V_j=B_j(s_j)\cdots B_1(s_1)$. For the three sensors choose $s_{l_i}=i$. For a partner choose $s_{M+1-l_i}=2t_{\rm start}+6-i$, with $t_{\rm start}=-1/16$ the initial time. Choose ordered crossing times between these marks for constant gates. They do not affect this calculation.

In the transformed frame compare to the product $\chi(t)y(t)$, where

```math
\dot y=-\sum_{l:\,s_l\le t} A_l y .
```

Between marks $y(t)=C_j(t)^\dagger V_j y_{\rm in}$ if the last passed bond is $j$. The formula is continuous at each crossing since the newly included $B_j$ cancels there. In particular at $t_f$ the physical-frame comparison state is $|M\rangle V_M y_{\rm in}$ up to a common phase. The difference in vector norm at any time is at most

```math
\epsilon_{\rm time}\le
\sum_l \int\|\dot B_l(t)\|
\left\|(P_l-\mathbf 1_{t\ge s_l})\chi(t)\right\|dt .
```

This follows by integrating the residual with the true unitary propagator on its left. It bounds the **whole register state** before reading, including correlations with any spectator.

## 2. Why the bound is small

The norm inside the integral is the square root of a wrong-side probability under the free binomial distribution. On each outward crossing the cut is the ceiling of $Mp(s_l)$. The exponential tail bound gives

```math
\left\|(P_l-\mathbf 1_{t\ge s_l})\chi(t)\right\|
\le e^{-M|p(t)-p(s_l)|^2}.
```

For the reflected location, interchange successes and failures and reverse time. This avoids any rounding assumption on the opposite side. To derive the probability bound, the log moment generating function of one centred Bernoulli variable is zero with derivative zero at the origin. Its second derivative is the variance of a tilted Bernoulli, at most $1/4$. Thus the log generating function for $M$ trials is at most $M\alpha^2/8$, giving the exponent $-2M\Delta^2$ by optimization over $\alpha$ for offset $\Delta$.

The difference of the two sine squares factors into
$$
|p(t)-p(s)|=
\sin\left(\frac{\pi(t+s-2t_{\rm start})}{12}\right)
\left|\sin\left(\frac{\pi(t-s)}{12}\right)\right|.
$$
For the six crossings the first sine is at least $1/96$ because all lie at least $1/16$ from either endpoint. The second is at least $|t-s|/6$ by concavity. The integral of the wrong-side norm is therefore below $1152/\sqrt M$ by the Gaussian integral.

[Energy](Energy.md) proves $1/2\le R\le3$ and $|R'/R|\le2$. The mean signal $m=b/R^2$ lies in $[1/9,8]$, so $|m'|\le32$. Every varying gate obeys $`\|\dot B_l\|\le( \pi/8 )32N<13N`$ including the reflected conjugates. Thus
$$
\epsilon_{\rm time}\le6\cdot13 N\cdot1152/\sqrt M<0.0000151 .
$$
The link timing law depends on the geometry through the signal only. The transfer couplings themselves are fixed by material proper time. If these rates drift relative to the clock law the proof needs a new estimate.

## 3. Decoding without reading halfway through

In $V_M$ the three phases on the outward trip have fractions $x=m(i)/16$. Each corresponding initial pointer has amplitudes $a_j$ from [Route](README.md). A positive-sign discrete Fourier transform gives bin $l$ with amplitude $N^{-1/2}\sum_j a_j e^{2\pi i j(l/N-x)}$. Label it by the electric reading $16l/N$. Summing the first Fourier harmonic of this distribution leaves the open-chain nearest-neighbour product plus one end product with a wrap phase. The sine vector gives $\sum_{j=0}^{N-2}a_j a_{j+1}=\cos(\pi/(N+1))$ by the addition formula. Therefore
$$
\mathbb E[4\sin^2(\pi(l/N-x))]
 \le2(1-\cos(\pi/(N+1)))+2a_0 a_{N-1}<12/N^2.
$$
Since $|\sin\pi y|\ge2\mathrm{dist}(y,\mathbb Z)$ and the input stays away from the ends of the period, the combined probability of any error at least $10^{-4}$ in three readings is at most
$$
p_{\rm bin}=\frac{36}{16 N^2(10^{-4}/16)^2}<0.000205 .
$$
This is an estimate on a coherent projector, not three intermediate measurements. By the log-scale bound in Energy, the change from the unloaded template is at most $e^{2\cdot10^{-5}}-1$ in relative signal. Including the bin error the total relative error is less than $0.003$. Thus outside this bad subspace the computation writes the right flag into the returning bit at the tip. The inverse arithmetic and the later sensing rotations act on other registers. Copying the returning bit on the last two selected bonds is correct in the same subspace.

## 4. What can be read, where and when?

The folded evolution is formed by adding the reflected copy and dividing by $\sqrt2$. At the exact end of the comparison evolution, the components at the two ends of the unfolded chain are disjoint. The folded state has the two stationary decisions at bond $1$ (the home cell) and at bond $l_b=M/10000$ (the buffer). Its position is home. The error caused by timing and coupling to quantum fluctuations is at most $\sqrt2(\epsilon_{\rm time}+\epsilon_{\rm field})$ in vector norm, with $\epsilon_{\rm field}<10^{-8}$ from Energy.

There is also a finite inspection interval. For $t_f-0.02\le t\le t_f$ the comparison has passed all variable links. On free positions $j\ge M+1-l_b$ it has crossed the buffer. In this range $C_j(t)C_M(t)^\dagger$ removes only constant home-side gates. None touches the buffer. The squared norm outside is at most
$$
\Pr[M-j\ge l_b]\le
\exp[-2M(10^{-4}-0.00003)^2]
$$
since $`1-p(t)\le(\pi\,0.02/12)^2<0.00003`$. This is well below $10^{-20}$. The left reflected and right components of the good position region are disjoint. Their stationary-bit failure norm after folding is at most $\sqrt{p_{\rm bin}}$, because $W$ leaves stationary bits alone. Bound the remaining tail by $\sqrt2$ times its vector norm. This is a guarantee on the buffer alone.

For the smaller interval $t_f-10^{-21}\le t\le t_f$ the free norm away from site $M$ is at most

```math
\sqrt{M(1-p(t))}\le\sqrt M\,\pi\,10^{-21}/12<0.000027
```

by a union bound. Here use good position $M$ alone and count every other position as a possible failure. The probability of failing to find **the carrier home and both records correct** at any chosen time in this interval is bounded by
$$
\boxed{\left[\sqrt{p_{\rm bin}}+\sqrt2\left(\epsilon_{\rm time}+\epsilon_{\rm field}+0.000027\right)\right]^2<0.00021.}
$$
The bound also covers the buffer alone in its wider interval. Readout at a chosen time does not establish nondestructive continuous monitoring. Although the home interval is short relative to the journey, at the chosen scale it is $10^{109}$ proper units. The protocol is reversible. Later motion can erase the marks. It provides finite retention and requires a prepared starting state.

## 5. An ordinary limit and an unavoidable cost

Increasing $M$ at fixed $N$ sharpens the autonomous crossing comparison as $M^{-1/2}$. To improve bin precision as well, choose $N\to\infty$ more slowly than $\sqrt M$, and increase $A$ sufficiently to keep the field perturbation small. This improves the theorem at increasing physical cost. [Cone](Cone.md) describes what does and does not become causal in this limit.
