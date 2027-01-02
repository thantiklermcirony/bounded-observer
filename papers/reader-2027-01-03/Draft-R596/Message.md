# Four bits can beat every isolated one-cell measurement

**R596 · A message with zero information about the answer**

[Proof of the unassisted limit](Readout.md) · [Code](message.py) · [Integer and rational checks](message.txt)

The exact sum in the [assisted protocol](Readout.md) has many possible values. How much of it must reach the final cell? The following two sufficient sizes concern different regimes.

| Register | Result | Comparison |
|---|---|---|
| Nominal midpoint weights, $10^6\le N\le10^{20}$ | Four bits suffice for worst error below $232/N$ | Every isolated one-cell measurement has worst error above $289/N$ |
| Exact orthogonal weights, $N\to\infty$ | Two bits suffice for limiting upper error coefficient below 501 | The unassisted lower coefficient exceeds 569 |

All cells, the homogeneous geometry and the gas follow the [same positive nonlinear generator](Limit.md). Use the isotropic packet. The sender measures the other $N-1$ levels, computes their sum and bins it, after the write. The receiver sees **only the bin** and one cell. Since the entire level distribution is independent of the gas label, the message has zero mutual information with that label under every prior. The message and the retained cell are correlated. It is the *combination* that helps. The cost of physically gathering the sum, preparing the systems, waiting and returning the message is excluded. Neither sufficient size is claimed minimal.

## 1. One formula for any binning

Write $\nu=\mathbb E x^2$, $Z=Y_0/\sqrt{(N-1)\nu}$ and let the message represent a value $q(Z)$. The receiver replaces $Y_0$ in [the phase correction](Readout.md) by $`\sqrt{(N-1)\nu}\,q(Z)`$. Set $t=51034$, $\epsilon=\mathbb E(Z-q(Z))^2$. Define
$$
 L(\nu,\epsilon)=2\cdot504\nu+4\nu^2(7+51034\sqrt\epsilon)^2 .
$$
In the quadratic dynamics the squared error amplitude $F_2$ against the ideal waveform satisfies
$$
 N F_2\le L(\nu,\epsilon)+49m_4/N .
$$
Indeed, conditional on the measured levels, the residual angular difference for $x,x'$ is
$$
 \frac{(\Lambda-t)(x^2-x'^2)+2(x-x')\sqrt{(N-1)\nu}
       [\Lambda Z-tq(Z)]}{N}.
$$
Its mixed term averages to zero by symmetry of $x,x'$. Apply $1-e^{-u}\cos z\le u+z^2/2$, use $|\Lambda-t|\le7$, $C<504$, and bound the root mean square of the bracket by $7+51034\sqrt\epsilon$ using the triangle inequality. These are worst-case bounds over all six preparations.

## 2. Four bits with finite guarantees

Round $Z$ to the nearest of 16 representatives
$$
 \pm0.18,\ \pm0.54,\ \ldots,\ \pm2.70
$$
with a fixed tie rule. The spacing is $b=0.36$. Split the squared rounding error into the infinite half-shifted grid error and a possible additional tail bounded by $`(|Z|-2.70)_+^2`$.

The periodic squared distance has Fourier series
$$
 b^2/12+\frac{b^2}{\pi^2}\sum_{k\ge1}
       \cos(2\pi k Z/b)/k^2 .
$$
Integrate the quadratic twice by parts on one cell for the coefficients. Absolute convergence includes the ties. For $1\le k\le36$ every single-level argument at frequency $s=2\pi k/b$ lies in $[-1.5,1.5]$ since $x^2<5\nu$ and $N-1\ge999999$. There $0\le\cos y\le1-y^2/3$. Independence gives
$$
 0\le\mathbb E\cos(sZ)\le (1-s^2/(3(N-1)))^{N-1}\le e^{-s^2/3}<2^{-100}.
$$
Bound the remaining inverse squares by $1/36$ in total. The periodic contribution is below 0.011166.

The centered level distribution has fourth moment below $3\nu^2$ and support squared below $5\nu$. By induction its even moments through order ten are bounded by the Gaussian moments of variance $\nu$. The same holds after independent summation and normalization by the multinomial formula and vanishing odd moments. Thus $\mathbb E Z^{10}\le945$. For $a=2.70$, maximizing $(z-a)^2/z^{10}$ over $z\ge a$ at $5a/4$ bounds the tail by $945\cdot4^8/(5^{10}a^8)<0.002246$. This gives $\epsilon<0.01342$.

Implement the correction as a unitary controlled by the other levels before tracing them. This has exactly the same retained state as sending the message. The [nonlinear comparison and polar error](Nonlinear.md) give
$$
 N P_{\mathrm{four}}\le\left(\sqrt{L(\nu,\epsilon)+49m_4/10^6}+8+0.03\right)^2<232
$$
using the unrounded numerical bounds and the stated size range. The calculation is conservative. It leaves a strict gap to the isolated-cell lower bound.

## 3. Two bits in the exact-code limit

Use the **exact** positive weights whose existence is established in [R595](../Draft-R595/Spectrum.md). Every combined weight changes from its rational midpoint by at most 0.002145. This makes the six waveforms orthogonal. The action and all phase derivatives are unchanged because the population remains symmetric with the same mean. The code is a mathematical existence choice. It would require more calibration than the nominal design.

Use representatives $\pm1/2,\pm3/2$ with boundaries $-1,0,1$. The normalized sum tends to a standard normal by the central limit theorem. Bounded fourth moments give uniform integrability of the squared error. The normal density and upper tail are $\phi,\bar\Phi$. Direct integration gives
$$
 \lim\epsilon=5/4+4\bar\Phi(1)-2\phi(0)-4\phi(1)<0.12 .
$$
The script bounds this from above by integrating the alternating Taylor lower polynomial of degree nine in $z^2/2$ for the exponential on $[0,1]$ and using $\pi<3.142$. With the weight bounds, $0.00057367<\nu<0.00063190$ and the resulting limiting upper bound on $L$ is below 501. To transfer it, the diagonal correction depends on the other levels through $q(Z)$, which is bounded. For fixed other levels its difference between two retained levels is $O(N^{-1/2})$. The cubic projection argument in [Limit](Limit.md) therefore applies unchanged. The measurement now uses the exact orthogonal waveforms.

For the lower bound repeat the two-component argument in [Readout](Readout.md#4-asymptotic-refinement). The weight variation preserves $m_4<3\nu^2$. For each overlap, its unnormalized numerator can decrease by at most $0.002145\sum_{x>0} x$. Divide the resulting positive lower bounds by the square root of the largest allowed variance. With the smallest variance in $2\Lambda\nu$, this gives a limiting lower coefficient exceeding 569. The cubic transfer only uses bounded levels, a finite interval and centering. The exact orthogonal measurement already gives bounded scaled unassisted error by [Cost](Cost.md), so this lower limit is substantive. Sending the exact sum instead brings the corresponding upper coefficient below 0.64.

The two-bit comparison is asymptotic. It supplies no threshold at which two bits suffice for a particular finite size. In both protocols each reporting cell is spent when its level is read.
