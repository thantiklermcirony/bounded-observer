[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Threshold.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The first equal-resolution reader to reach 90 percent

[Storage problem](Storage.md) · [Rational calculation](../../../../papers/records-2026-12-25/Inside-R123/Crossing/threshold.py) · [Certificate](../../../../papers/records-2026-12-25/Inside-R123/Crossing/threshold.txt)

**At scale 25 the smallest successful number of equal-width momentum bins in the specified model is 28,167.** One fewer cannot reach 90% correct. This is a finite design result for a known final scale, a predetermined band, ideal spin measurements with full calibration and access only to the bin label and one spin. Other partitions, axes or devices have different costs.

## 1. The exact objective

Use the $S=Z$ continuation from [Storage](Storage.md), at $A=25$. Put $x=(P-P_0)/\delta$, $W(x)=\cos^2(\pi x/2)$, $-1\le x\le1$. Divide the interval into $K$ contiguous intervals $I$ of width $2/K$. On each, the optimal axis follows the complex integral of the rotating transverse vector. The binary trace-distance formula gives
$$
 2p_K-1=\sum_I\left|\int_I W(x)y(x)e^{i\omega(x)}dx\right|.
$$
Here $y=\sin D$ from the first witness. Replacing it by 1 changes the contrast by at most $7.2\times10^{-13}$ after summing. All approximations below use absolute errors at the level of contrast.

Let $G=-d\omega/dx$. The [rational enclosure](../../../../papers/records-2026-12-25/Inside-R123/Crossing/threshold.py) gives

```math
 L=31859.47796<G(0)<31859.47799=H,\qquad |G(x)-G(0)|<0.025.
```

Indeed

```math
 G(0)=\delta\sqrt2\sum_{\substack{n\ge1\\ n\ {\rm odd}}}
 \frac{\binom{2n}{n}}{4^n}\,512^{-n}\left(21+2\int_0^1(10t^3-15t^4+6t^5)^n dt\right).
```

Retain orders 1, 3 and 5 and bound the rest by a geometric series starting at 7. Each difference of inverse roots is a positive integral of $(r+z)^{-3/2}/2$ between opposite shifts. The absolute derivative in $x$ is bounded by the same integral times $\alpha=(3/2)2^{-20}/1.99$ since all arguments exceed 1.99. Hence $\sup |G'|\le\alpha\sup G\le\alpha H/(1-\alpha)<0.025$.

## 2. A small error even at the boundary between two integers

On each bin replace the phase by its value at the center minus $G(0)$ times the signed distance $z$ from the center. This costs at most $0.025/K$ in total since $\int W=1$. Write $u=1/K$ and $s=\sin(G(0)u)/(G(0)u)$. The constant part $W_0$ of the envelope at each center contributes a real $2uW_0 s$ after removing the center phase. The linear part $`W'_0 z`$ contributes a purely imaginary number of magnitude at most $`|W'_0|u^2`$. The remaining absolute error per bin is at most $5u^3/3$ since $|W''|<5$.

For $K\ge20000$ we have $`0<G(0)u<1.6`$ and $s>1/2$. Taking the modulus of the first two terms raises the constant contribution by at most

```math
 \frac{(W'_0)^2u^4}{4uW_0 s}\le\frac{\pi^2 u^3}{4s}<5u^3,
```

because $`(W'_0)^2\le\pi^2 W_0`$. There is no zero of $W$ at a bin center. Replacing the midpoint sum of $W$ by one costs at most another $5/(3K^2)$. Therefore
$$
 \left|2p_K-1-\frac{\sin(G(0)/K)}{G(0)/K}\right|
 \le 7.2\times10^{-13}+\frac{0.025}K+\frac9{K^2}.
$$
The ratio $\sin t/t$ decreases on this interval by differentiation. Its alternating Taylor bounds at $L/28166$ and $H/28167$ separate the adjacent designs even with the worst error at 20,000.

## 3. Ruling out a better small device

For $K\le5732$ the variation bound in Storage already gives contrast at most $(3+2K)/14336<0.79999$. For $5733\le K<20000$, replace $W$ by its center value in each integral and the resulting midpoint sum by one. Each replacement costs at most $2/K$ using $|W'|<2$. Now $|s|\le K/L$, so the total contrast is below $20000/L+5/5733<0.79999$. No monotonicity of successive partitions has been assumed.

The complete bound is $p_K<0.899996$ for every $K\le28166$, and $p_{28167}>0.900001$. The [arithmetic](../../../../papers/records-2026-12-25/Inside-R123/Crossing/threshold.py) uses rational numbers, integer square roots and symbolic polynomial coefficients. The [separate numerical simulation](../../../../papers/records-2026-12-25/Inside-R123/Crossing/storage.txt) checks the trend at other resolutions. The certificate does not count the complexity of the control function inside a real detector or the cost of determining the final scale.
