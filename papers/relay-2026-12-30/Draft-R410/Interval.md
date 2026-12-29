# Four distinct ages can reveal what independent timing hides

**Daniel John Murray · Bounded Observer R410 · 30 December 2026 · Mathematical draft for review**

[General route bound](Routes.md) · [Oscillator rivals](Blind.md) · [Qubit target](../Draft-R408/Reserve.md) · [Calculation](timing.py) · [Output](timing.txt)

A complete experiment can ask a different age on every launch and still preserve timing information across the answers. Draw four continuous random numbers. Use them to form four ages with one exact sum relation. This gives a way to control an interval under a dimension bound. For the specific hidden oscillator the signal can be calculated exactly, even when the frequency is unknown and arbitrarily large.

## 1. From an interval to a family of comparisons

Fix a preparation and a binary signed readout. Let $f(t)$ be the device mean minus the reference mean at age $t$. The desired interval is $I=[a,a+T]$. Choose $`0<L\le a`$ and allow calibration launches anywhere in $[a-L,a+T+L]$. Use
$$
 X\sim U[0,T+L],\qquad Y\sim U[0,L],\qquad K(x,y)=f(a+x-y).
$$
The device only needs a forward evolution to the requested age. For calibration take $X,Y$ independent. To represent any chosen $t\in I$, draw $Y$ from the same uniform distribution and set $X=t-a+Y$. Every such comparison gives $K(X,Y)=f(t)$. The density ratio of the new $X$ marginal to its original law is $1+T/L$ on its support. The $Y$ marginal is unchanged. The joint comparison law lies on a line, which has zero probability under the independent calibration.

Assume each channel comes from a fixed launch, constant Hamiltonian and fixed readout, including all clocks and other persistent degrees of freedom in the dimension. Let the two dimensions be at most $d,D$. A signed mean has form $\mathrm{Tr}(A e^{-itH}\rho e^{itH})$. Expanding in energy projections gives a constant plus at most $d(d-1)$ ordered nonzero frequencies for the first device, and similarly for the second. Each frequency contributes a separable factor $e^{i\omega a}e^{i\omega x}e^{-i\omega y}$. Thus the rank is at most
$$
 m=1+d(d-1)+D(D-1).
$$
Coincident gaps can only lower the count. A bound on the number of distinct occupied energies of each launch also suffices. A known finite Fourier expansion of the reference can be used directly. The magnitudes of the gaps never enter.

Take $X_1,X_2,Y_1,Y_2$ mutually independent copies from the two laws. Write $t_{ij}=a+X_i-Y_j$ and $K_{ij}=f(t_{ij})$. Define
$$
 Q=\mathbb E K_{11}^2,\qquad R=\mathbb E K_{11}K_{12}K_{22}K_{21}.
$$
The [route inequality](Routes.md) with marginal costs $c=1+T/L$ and $1$ gives

```math
 \boxed{\sup_{t\in I}|f(t)|
 \le\sqrt c\min\{\sqrt{m Q},\,m^{3/4}R^{1/4}\}.}
 \tag{1}
```

The same two numbers work for the entire interval. There is no grid or union bound over the uncountably many $t$. The extension beyond $I$ is part of the premise.

## 2. What a trial does

For a known reference mean $\mu_0$, record $Z_t=S_t-\mu_0(t)$ from one device outcome $`S_t\in\{-1,1\}`$. Conditional on the requested age the mean is $f(t)$ and $|Z_t|\le2$.

* For $Q$ use two independent launches at the **same** random age $t_{11}$ and multiply the two residuals. Squaring a single noisy reading would include its variance.
* For $R$ use four conditionally independent launches, one at each $t_{ij}$, and multiply their residuals. The ages are almost surely distinct. They always satisfy
$$
 t_{11}+t_{22}=t_{12}+t_{21}.
$$

Conditional independence makes these products unbiased for the desired moments after averaging over ages. Repeat the whole group independently, including new random draws. An independently sampled reference sign can replace each known mean, at the cost of an extra reference launch at every corner. The counts below use a known reference.

The four ages have a singular joint distribution. Each pair has a density and thus avoids accidental sum or difference congruences almost surely. The exact four-term relation deliberately leaves the scope of [the hiding theorem](Blind.md). It is possible to draw all four ages before the first launch. No launch is revisited.

## 3. A diagnostic for the oscillator

In this section set $\tau=\pi/60$, $t_j=(57+j)\tau$, $v=0.95/\sqrt2$, $\Omega=120k$ for any nonzero integer $k$. Use the [rival channel](Blind.md), prepare $+X$ and read $Z$. Write
$$
 p_j(t)=\left|\frac14\sum_{l=0}^3 e^{-30il(t-t_j)}\right|^2,\qquad
 \ell(t)=\sin^2(t/2)p_1(t).
$$
The reference mean is $\mu_0(t)=\sin^2(t/2)(0.95p_0(t)+v p_1(t))$. The difference is $`f(t)=0.2\,\ell(t)\sin(\Omega t)`$. Use the smaller square $x,y\in[0,\tau/2]$, independently uniform, with $t=t_1+x-y$. All four ages are then inside the original interval. Since $p_1(t)=\cos^2(15(t-t_1))\cos^2(30(t-t_1))$, throughout this square
$$
 \ell(t)\ge\sin^2((t_1-\tau/2)/2)\cos^2(\pi/8)\cos^2(\pi/4)>0.42.
$$
In particular division by $\ell$ is safe with the conservative floor $0.4$. Use the **normalized** residual $Z_t/\ell(t)$ here. Its conditional mean is

```math
 K_*(x,y)=0.2\sin(\Omega(x-y)),
```

since $\Omega t_1$ is a multiple of $2\pi$. The two functions $\sqrt2\sin(\Omega x)$ and $\sqrt2\cos(\Omega x)$ are orthonormal for this uniform law. Indeed the double frequency completes an integer number of periods. Expanding the sine of a difference gives two singular values $0.1,0.1$, so

```math
 \boxed{Q_*=2(0.1)^2=0.02,\qquad R_*=2(0.1)^4=0.0002.}
 \tag{2}
```

Both vanish at the reference. The formulas hold for either sign of $k$ and for every fixed rival throughout the test. They also hold conditional on a common random choice of rival. Redrawing the oscillator independently on each call could erase them. This diagnostic separates a specified family from the reference. Its normalized moments are distinct from the unnormalized interval moments of (1).

### Why this is a consequential discrepancy

The [R407 contrast theorem](../Draft-R407/Contrast.md) bounds the two-axis score of a common classical tree by $h_2(s)=\sqrt{1-s^2/2}$ with $s=0.95\sin^2(t_0/2)$. For $|k|\ge2$ the shift $\delta=\pi/(2\Omega)$ obeys $|\delta|\le\pi/480$ and both displaced times $t_1+\delta,t_2+\delta$ remain inside $[t_0,t_3]$. The sine of the oscillator phase is one at each of them. Averaging the matching $X,Y$ contrasts and taking the smaller possible active fraction gives the common lower bound
$$
 W_2\ge(v+0.2)
   \cos^2(\pi/32)\cos^2(\pi/16)\sin^2((t_1-\pi/480)/2).
$$
This is about $0.82794815$ against $h_2(s)\simeq0.74450557$. A rational check using $\pi<22/7$, $\sqrt2<1.4143$ and $\cos^2 x\ge1-x^2$ gives $W_2>0.827$ and $h_2(s)<0.745$ for **both** signs. At $|k|=1$ the full shift fails this comparison and half the shift succeeds for each sign. The shifted witness assumes the frequency is known. The diagnostic (2) does not locate the witnessing times.

## 4. What the sample sizes cost

For independent groups let $P$ be one product and $|P|\le B$. Each one-sided tail of its empirical mean from $n$ groups at deviation $u$ is at most $\exp(-nu^2/(2B^2))$. Indeed the second derivative of the centered log moment generating function is a variance under exponential reweighting, at most $B^2$. Integrate twice and optimize the exponential Markov bound. For a separation $M$ and halfway threshold, a sufficient count is
$$
 n=\left\lceil\frac{8z B^2}{M^2}\right\rceil
$$
for either one-sided error at most $e^{-z}$. These are conservative sufficient counts with ideal settings, exact reference means, independent fresh launches and no selective losses.

**Whole interval.** Use the 18 signed means of [R408](../Draft-R408/Reserve.md), $a=t_0$, $T=t_3-t_0$, $L=T$, $d=80$, $D=40$. Then $c=2$, $m=7881$. The dimensions must actually bound the devices. To certify every mean within $\epsilon=0.009$, preselect one method and require all 18 estimated moments at most half the respective limit in this table. Use $z=8$.

| Method | Limit $M$ from (1) | Product bound $B$ | Total device launches, rounded |
| --- | --- | --- | --- |
| Two at one age | $\epsilon^2/(cm)\simeq5.139\cdot10^{-9}$ | 4 | $1.396\cdot10^{21}$ |
| Four distinct ages | $\epsilon^4/(c^2m^3)\simeq3.351\cdot10^{-21}$ | 16 | $1.051\cdot10^{47}$ |

If the reserve fails, some true moment exceeds its limit, so a false certificate requires a downward deviation. At the exact target all true moments vanish, so a missed certificate requires an upward deviation. Each error probability is bounded by $18e^{-8}<0.01$ by a union bound. Intermediate devices can be inconclusive. Under the R408 assumptions the certified interval gives exact classical trees for every triple and a violation for the four specified times. The enormous budgets are a limitation of this design.

**Known oscillator family.** Preselect one method from (2) and reject the reference when the estimated moment exceeds half the displayed signal. Use $z=5$. Since $|Z_t/\ell(t)|\le5$, the product bounds are 25 and 625. The two-launch method uses **125,000,000 launches** and the four-launch method uses **1,562,500,000,000,000 launches**. Either the false rejection rate at the reference or the miss rate at each fixed rival is at most $e^{-5}<0.01$. These counts concern the particular alternatives in (2). They do not certify an arbitrary channel on the interval.

## 5. The timing assumption survives

Actual ages must implement the shared choices. Independent continuous errors at the four corners can restore the exclusion in [Blind](Blind.md). With unlimited possible frequency, a small absolute timing error alone provides no uniform phase bound. Shared timing errors that preserve a sum relation still require a check of the implemented distributions and calibration means.

The [script](timing.py) uses four different midpoint grids to reproduce (2) for 22 signed frequencies. Each quadrature rectangle has four distinct ages. On the very same grids $k=256$ makes every oscillator residual vanish, illustrating why a finite quadrature is a check of the arithmetic only. The [transcript](timing.txt) also records a separate nine-frequency example, exact group counts and the contrast check. There are no experimental data.
