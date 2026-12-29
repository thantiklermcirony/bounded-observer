# How expensive is a long quiet interval?

**Daniel John Murray · R407 · 30 December 2026 · Bounds for the switch design**

[Rotating construction](Rotor.md) · [Direct checks](clocks.py) · [Transcript](clocks.txt)

Consider one survival switch required by the design in [Rotor, section 3](Rotor.md). Its return amplitude is $`A(t)=\int e^{-iEt}\,d\mu(E)`$ for a probability measure on energies of width $B$. Assume $|A(t)|^2\le e<1$ for **every** $t\in[T/2,T]$, with $T>0$. This is a strong requirement on the selected clock. It is satisfied by the first switch in the rotating construction. We do not assume it of every possible hidden implementation of a channel.

## 1. A level count that does not assume any frequency spacing

If the measure has $L$ atoms and no other support, then
$$
 1\le 32^L\sqrt e.
$$
Take $h=T/(2L)$ and run the sequence backwards, $b_j=A((2L-1-j)h)$. We know $|b_j|\le\sqrt e$ for $j=0,\ldots,L-1$. Its generating function is $P(z)/Q(z)$ with
$$
 Q(z)=\prod_{a=1}^L (1-z e^{iE_a h}),\qquad \deg P\le L-1 .
$$
This follows by summing the $L$ geometric series at zero and needs no independence of their frequencies. The sum of absolute coefficients of $Q$ is at most $2^L$. Thus each coefficient of $P$ is at most $2^L\sqrt e$ in magnitude. The coefficient of order $j$ in $1/Q$ is a sum of $\binom{j+L-1}{L-1}$ products of unit phases by expansion of the factors. For $j\le2L-1$ its magnitude is bounded by $2^{3L}$. Consequently
$$
 1=|b_{2L-1}|\le L2^{4L}\sqrt e\le 32^L\sqrt e .
$$
In particular the number of distinct occupied levels grows at least logarithmically as the allowed survival probability goes to zero. There is no appeal to a time lattice in the device. The regular samples are chosen in the proof.

## 2. A bandwidth cost even with continuous spectrum

Shift energies to $[0,B]$ and let $f(t)$ be the real part of the shifted amplitude. Then $f(0)=1$, $|f(t)|\le\sqrt e$ on the stated interval, and $|f^{(j)}(t)|\le B^j$ by differentiating under the integral. Write $`E_*=\exp(1)`$, reserving $e$ for the survival tolerance. Choose $`m=\max(1,\lceil 2E_* BT\rceil)`$.

Interpolate $f$ on the $m+1$ equally spaced nodes $t_j=T/2+jT/(2m)$, $0\le j\le m$. At zero the sum of the absolute interpolation weights is bounded by

```math
 \sum_{j=0}^m \frac{(2m)^m}{j!(m-j)!}
 =\frac{(4m)^m}{m!}\le(4E_*)^m .
```

Indeed each numerator factor is at most $T$ and the denominator is the product of the spacings from the other nodes. The factorial estimate follows by integrating $\log x$. The interpolation error at zero is bounded by $B^{m+1}T^{m+1}/(m+1)!\le2^{-(m+1)}$. For the error formula, subtract the interpolant and a multiple of the monic node polynomial that makes the remainder zero at zero also. Apply Rolle's theorem $m+1$ times to its $m+2$ zeros. Hence

```math
 \tfrac12\le(4E_*)^m\sqrt e .
```

So the bandwidth-duration product also grows at least logarithmically as $e$ goes to zero.

## 3. What is and is not optimal

The binomial switch uses $r+1$ levels and $BT=\pi r$ with $r$ proportional to $\log(1/e)$. This gives matching growth rates for these two resources **among survival switches subject to the stated half-window requirement**. For the design $e=g^2/64$ and $g\sim\pi/(12n^3)$, both costs scale logarithmically in $n$.

A physical measurement of the output channel alone need not identify a particular hidden amplitude. Neither bound establishes the minimum memory for the hierarchy without the half-window assumption. A device exploiting different comparisons, more weakly calibrated resets or a freely available time reference is outside this argument.
