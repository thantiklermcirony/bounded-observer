[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R113/Decode/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A finite inverse for a gravitating instrument

[R113](../README.md) · [Observation map](../Trigger/README.md) · [Exact arithmetic](../../../../papers/observation-2026-12-24/Inside-R113/Decode/solve.py) · [Corner tests](../../../../papers/observation-2026-12-24/Inside-R113/Decode/solve.txt) · [Phase examples](../../../../papers/observation-2026-12-24/Inside-R113/Decode/probe.txt)

**An observer with 39 calibration entries can recover the matter coupling, the starting expansion and the active clock fraction by twelve fixed updates.** This chapter bounds the numerical problem including the finite resolution of the quantum read. It assumes the stated family and access to the calibrated constants.

## 1. What is stored

Use the [finite clocks](../Read/README.md) in the [common material](../Material/README.md). The following two designs have different tolerances.

| Design | Phase labels in acquisition order | Maximum phase error per label | Joint tail bound |
|---|---|---:|---:|
| Two 36-qubit registers, known full load | $J_1,J_2$ | $10^{-10}$ | $1.5\cdot10^{-11}$ |
| Three 40-qubit registers, unknown fraction | $J_3/4,J_1-J_3/4,J_2$ | $6.25\cdot10^{-12}$ | $2.2\cdot10^{-11}$ |

Both assume exact mean occupations and the stated phase displacement budgets. For the second row use $D=2^{40}$ and $m=2^{35}$ in the shaped packet, $b=1+2^{-73}$, $a=2.30\cdot10^{-10}/16$ and $\delta=7.5\cdot10^{-11}/16$. Allow systematic phase displacement $2.5\cdot10^{-11}/16$. The [probe](../../../../papers/observation-2026-12-24/Inside-R113/Decode/probe.py) verifies the bounds and integer normalization at this size. The single-register bounds in Read are half the pair bounds by their construction. The sum for three is at most 1.5 times the displayed pair calculation. The [38-qubit variant](../Material/Resources.md) addresses a looser tolerance. The stated inverse guarantee here uses 40. Recover $J_1$ by addition and $J_3$ by multiplying the first reading by four. A common calibration of the period and launch is assumed.

Write $x=(\eta,z,\lambda)$ with $z=10^6\xi$. The box is $[0,12]\times[-50,50]\times[0,1]$. At zero fraction the forward map is an analytic continuation of the records of an active element. The inference task presumes an element exists. For two inputs fix $\lambda=1$. Put $Z=-10^6J$ using the reconstructed order of the durations.

## 2. A finite map from parameters to predicted records

[The table](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/results.txt) stores $J_1,J_2,J_3$ at full load for every integer $\eta$ and $z=-50,0,50$. Each integer multiple of $10^{-13}$ has error below $10^{-13}$ and its integer fits in 40 bits. This needs $39\cdot3\cdot40=4680$ bits excluding coefficients, constants and working memory.

On each interval $[2k,2k+2]$ use quadratic interpolation at its endpoints and midpoint. Use the same scheme in $z$ over the whole range. On a normalized interval with coordinate $v\in[-1,1]$ the three weights are
$$
 v(v-1)/2,\quad 1-v^2,\quad v(v+1)/2 .
$$
Their sum of absolute values is at most $5/4$. The interpolation remainder is bounded by the supremum of the absolute third derivative divided by six, times the cube of the physical half-width and $|v(1-v^2)|\le2/5$. The latter follows by factoring $4/27-v^2(1-v^2)^2$. The [Lean file](../../../../papers/observation-2026-12-24/Inside-R113/Bridge.lean) checks these weight estimates.

In the original variables the [third-order calculation](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/check.py) gives normalized third-derivative bounds $6\cdot10^{-14},3.5\cdot10^{-11},6\cdot10^{-14}$ for the three records in $\eta$ and 0.8 for all in $\xi$. Decomposing the tensor error as the first interpolation error plus the interpolated second error gives
$$
 E_j\le0.4M_{\eta,j}+1.25(0.4)(0.8)(5\cdot10^{-5})^3+1.25^2\cdot10^{-13}.
$$
This yields $E_1,E_3<3\cdot10^{-13}$ and $E_2<1.5\cdot10^{-11}$. Multiply by $-10^6$ for the scaled prediction. Correct that full-load prediction by adding
$$
 (\lambda-1)(-0.008271,-0.034135,-0.0022525).
$$
These are the midpoints of the certified scaled load slopes. Since $|\lambda-1|\le1$, the extra errors are at most the half-widths. This approximation requires no additional nodes. Including the phase errors gives the following conservative **scaled** errors for a step, entry by entry.

| Design | 1 | 2 | 3 |
|---|---:|---:|---:|
| Two | 0.0001003 | 0.000115 | — |
| Three | 0.000017 | 0.000047 | 0.000027 |

## 3. Why twelve updates are enough

Let $y$ be the observed scaled vector and $\widehat Z$ the preceding finite calculation. Start at the box center and repeat twelve times

```math
 x\ \leftarrow\ {\rm round}_{10^{-7}}\left[{\rm clip}_{\rm box}\{x+Q(y-\widehat Z(x))\}\right].
```

The matrices are fixed rational decimals,

```math
 Q_2=\begin{pmatrix}-10.303&4.478\\15.657&-0.727\end{pmatrix},\qquad
 Q_3=\begin{pmatrix}
 -34.544&5.473&43.905\\
 -21.864&0.813&67.958\\
 -358.360&14.707&649.049
 \end{pmatrix}.
```

Take the maximum norm after dividing components by $w=(1,1,10)$ or $(1,1)$. For each matrix $M$ in the [response box](../Trigger/README.md) bound entry $ij$ of $I-QM$ by the largest absolute value over the corners of column $j$. The entry is affine in that column. The weighted row sums use factors $w_j/w_i$. Exact rational arithmetic in [solve.py](../../../../papers/observation-2026-12-24/Inside-R113/Decode/solve.py) gives maximum row sums below 0.24 and 0.32 respectively. This applies to the true secant between any two candidate inputs.

For true data and the true map the update fixes the true parameter. Clipping is nonexpansive. Perturbing by the errors in section 2 and rounding adds at most the largest weighted row of $|Q|$ times that error vector plus half a grid spacing in the corresponding units. The distance $r_k$ from truth therefore satisfies
$$
 r_0\le50,\qquad r_{k+1}\le q r_k+b,\qquad
 r_{12}\le50q^{12}+b/(1-q).
$$
The two-clock parameters are $(q,b)=(0.24,0.0017)$, giving $r_{12}<0.0023$. The three-clock pair is $(0.32,0.0025)$, giving $r_{12}<0.0038$. Thus in the three-clock case absolute errors are below **0.0038 in coupling, $3.8\cdot10^{-9}$ in initial rate and 0.038 in active fraction** on the joint phase success event. The estimated fraction is an absolute fraction of the total, so its error can be large relative to a very small true value.

All constants are rational. Finite Fourier labels, rounding to a bounded grid on every iteration and the fixed update count make the computation finite. [solve.py](../../../../papers/observation-2026-12-24/Inside-R113/Decode/solve.py) implements it using fractions, with no call to a differential equation solver. A diagonal control on the frozen Fourier labels can in principle write this function reversibly into a blank finite register by controlled modular addition. This specifies an operation. Its gate complexity, preparation, erasure and material cost have not been included in the gravitational solution.

## 4. An example and a failure criterion

For the test input $(6.275,27.6,0.75)$, rounding the true phases to their nearest Fourier labels produces $(4764068114,33508657347,88990194846)$. The decoder gives $(6.27496980,27.59991840,0.74929490)$. These are possible synthetic labels. The guarantee accounts for the probability of other labels.

An observer can also check consistency. A proposed parameter is excluded if any predicted scaled mark lies outside the allowed observation and prediction errors. A best-fitting parameter by itself cannot confirm the assumed matter family. A fourth independent response or an external data set would provide a stronger test of model adequacy.
