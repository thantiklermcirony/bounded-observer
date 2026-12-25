# A finite test with a clock, controls and pointers

[Guide](README.md) · [Device](Main.md) · [Rational calculation](finite.py) · [Transcript](finite.txt) · [Numerical replay](counts.py)

We count all 64 pointers once after the active interval. Let $A$ mean an even number changed, excluding zero and 64. Let $B$ mean an odd number changed. Both endpoints score zero. The score is $W=1_A-1_B$. The test requires calibrated preparation, a resolved count and a common uniform mode. It cannot exclude arbitrary interactions, readout faults or nonidentical initial states.

## 1. Reference operation

Write $X_N,Y_N,Z_N,D_N$ for the sums $S_O$ of [Main](Main.md). Replace the first and fourth windows by opposite rotations of angle $\pi/4$ in the exponential and the fifth by $\exp(-i\pi D_N/2)$. Keep the quadratic term of the two middle windows. Conjugating the latter by the rotations gives the data state
$$
 |\psi\rangle=\exp(iX_N^2/N)|0^N\rangle .
$$
The copy then flips each pointer with active data and preserves the data. Each monomial in $X_N^2$ flips zero or two bits. The state has even parity. In the $X$ basis the amplitudes for no changes and all changes respectively are
$$
 A_r=2^{-N}\sum_{j=0}^N{N\choose j}(-1)^{rj}\exp(i(N-2j)^2/N),\qquad r=0,1.
$$
Squaring and taking real parts leaves only cosines with arguments bounded by $N$. For $N=64$ the Taylor polynomial at zero through degree 240 gives error at most $64^{241}/241!$ per cosine. The absolute weights sum to one. [Integer evaluation](finite.py) gives

```math
 0.44551713<|A_0|^2<0.44551714,\qquad |A_1|^2<1.1\,10^{-13}.
```

Thus $\Pr(A)>0.55448$ for this reference. Its expected data flip count is
$$
 \langle J\rangle=\frac N2[1-\cos(4/N)^{N-1}]\le4 .
$$
Indeed, reversing one $X$ sign changes the quadratic phase by $4/N$ times the signed sum of the others. Averaging gives the displayed power. The bound follows by telescoping and $1-\cos u\le u^2/2$.

## 2. The actual window operators

Set $\chi=\lambda\beta^2 B_2/8$. In a control of amplitude $s$, Taylor's theorem for $\sqrt{1+u}$ gives operator norm error of the phase relative to the linear approximation at most
$$
 \frac{N\lambda s^2 B_2}{8(1-|s|)^{3/2}}.
$$
Here $u=s b S_O/N$, with $`\|S_O\|\le N`$. The differences of the exponentials are bounded by the same errors. The two preparation rotations and copy therefore cost at most $6N\chi(1-2\beta)^{-3/2}$ together. The factor six is $1+1+4$.

The opposite middle terms cancel through the odd orders. Taylor through the cubic, with fourth derivative of magnitude $15/[16(1+u)^{7/2}]$, gives the phase remainder
$$
 |F_N(m)-m^2/N|\le \frac{5}{16}\frac{\eta^2}{(1-\eta)^{7/2}}\frac{m^4}{N^3}.
$$
This uses $B_4\le B_2$ and the exact calibration. Telescoping unitary products at 64 constituents gives a total state-vector error $e_0<0.00057$. Discard overall phases throughout. The probability change for any event is bounded by the vector error, by pure state trace distance. For an event of zero reference probability project the difference first and square its norm. Consequently

```math
 \Pr(A)>0.5539,\qquad\Pr(B)<3.3\,10^{-7}.
```

These are analytical bounds on the five physical operations. The [numerical simulation](counts.txt) uses symmetric occupations and diagonalizes each pulse in its own basis. Conditional on $j$ data ones, the pointer rotation acts on $j$ blank pointers with the energy denominator still set by all $N$ particles. The orthogonal data sectors give an ordinary sum of these conditional count laws. The computation truncates a convergent square-root series at degree twelve and is illustrative.

## 3. What if the clock is imperfect?

First consider window weights $1+e_j(t)$ multiplying the reduced generator. Remove scalar phases before comparing them. Assume

```math
 |e_j(t)|\le10^{-4}=\epsilon,\qquad
 B_1^{-1}\left|\int b(e_2-e_3)\,dt\right|\le10^{-6}=\mu .
```

The model permits correlated errors and arbitrary shapes subject to both bounds. A common rate error need not meet a one-part-per-million absolute tolerance. The tighter requirement is on the **difference** of the two signed areas. A single affine stretch of the entire profile, including its support, changes all integrated weights equally. Translating it through a complete passage leaves the integrals unchanged in the flat model.

Taylor remainders from §2 increase at most by $1+\epsilon$. The remaining vector errors are as follows. In a telescoping product evaluate each difference on its ideal incoming state.

* The linear angles of the first, fourth and fifth operations have errors bounded by $\epsilon$ times their intended magnitudes. The norms of their summed generators on the reference inputs are bounded by $\sqrt N$, $\sqrt{18N}$ and $2$. For the fourth use commutation with the ideal reversal and $Y_N^2\le N(N+2)-Z_N^2$ on the final symmetric data state, with $Z_N=N-2J$ and $\langle J\rangle\le4$. For the copy the squared norm is $\langle J\rangle$ because distinct blank flips are orthogonal.
* In the middle, on the ideal plus product, $`\|Z_N\psi_+\|=\sqrt N`$ and $`\|Z_N^2\psi_+\|\le\sqrt3 N`$ from the second and fourth moments of fair signs. The residual linear phase costs at most $\lambda\eta B_1\mu\sqrt N/2$. The quadratic error costs at most $\sqrt3\epsilon$.
* The uncancelled cubic costs at most $2\epsilon N\lambda B_1\eta^3/16$. The replay uses a slightly larger coefficient of $0.064$ in place of $1/16$.

The sum is below $0.010$. This gives $\Pr(A)>0.544$ and $\Pr(B)<0.0001$. Removing the mismatch restriction breaks the conclusion. For constant weights $1.0001$ and $0.9999$ in the middle with the other windows ideal, [replay](counts.txt) gives about **45.66% odd**.

## 4. A conditional decision rule

In a product of identical constituents with pointer success probability $p$, the score has mean
$$
 (1-2p)^N-(1-p)^N-p^N\le0
$$
for even $N$, since $|1-2p|\le\max(p,1-p)$. Mixtures over $p$ retain this inequality. Common-rate evolution of any mixture of identical products with identical controls preserves this null class. This includes unknown common classical rotations varying from trial to trial. A pattern of two predetermined flips at two distinct sites would defeat this test without any quantum interaction. General classical correlated arrays and arbitrary separable states are outside the null.

Run 24 trials. Require at least seven $A$ events **and no $B$ event**. Incomplete trials count as $B$. Suppose all null biases together give $\mathbb E(W_i\mid\text{past})\le0.01$. Iterated conditioning bounds $\mathbb E\prod(1+W_i)$ by $1.01^{24}$. The rule requires the product to be at least $2^7$, so the null rejection probability is below 0.01. Protection against a bias of this size requires independent calibration.

Under the two conditional bounds in §3 at every trial, success probability is at least
$$
 \Pr(\mathrm{Binomial}(24,0.544)\ge7)-24(0.0001)>0.994 .
$$
Use uniform random draws to dominate the lower binomial count and a union bound on odd outcomes. The unperturbed bound exceeds 0.997. These are design probabilities. Detector losses, decoherence, correlated state preparation and uncertainty in the act of counting are not included in the numerical power unless the conditional bounds have been established with them present.

## 5. An actual change in the gravitational constraint

The weights of §3 multiply the generator. Spatial curvature instead acts **inside** the square root. Consider the homogeneous curvature term $`-Nkx/(\kappa n_*)`$ added to the constraint in Main, so the Friedmann term is $-k/x^2$. Write $`\omega=k/(\kappa n_* E)`$. On the expanding interval the reduced generator is now
$$
 N\lambda\sqrt{1-\omega x^2+s b S_O/N}.
$$
Keep the same local couplings, starting and ending densities and physical number. This compares homogeneous cells, without inferring their global topology. Take $|\omega|\le10^{-7}$, so $`y=1-\omega x^2\ge a=1-36\,10^{-7}`$. No extra error from §3 is assumed here.

Subtract the new scalar phase. The linear, quadratic and cubic terms acquire factors $y^{-1/2},y^{-3/2},y^{-5/2}$. On $y\ge a$ their absolute slopes are below 0.501, 1.501 and 2.501. The two corresponding middle positions differ in squared scale by $(3+t)^2-(2+t)^2\le7$. It follows that

* the three linear control angles have relative errors below $`2\,10^{-6}`$,
* the middle linear mismatch is below $`3.6\,10^{-7}`$,
* the relative quadratic error is below $`6\,10^{-6}`$,
* the difference of cubic factors is below $`2\,10^{-6}`$.

In the bounds of §2 one can replace $1-2\beta$ and $1-\eta$ by $a-2\beta$ and $a-\eta$ while keeping the same numerical upper factors 1.001 and 1.02. In §3 replace the rotation, linear, quadratic and cubic error factors by the four bounds just given. [Exact arithmetic](finite.txt) yields vector error below 0.0027, $\Pr(A)>0.5517$ and $`\Pr(B)<7.3\,10^{-6}`$. The common-rate control remains a product of identical constituents. Its angles need no longer cancel exactly. The product-mixture score bound remains valid.

The dimensionless curvature range is a sufficient tolerance for this specified device. Neither the value of curvature in nature nor errors from spatially varying density modes are estimated by this calculation.
