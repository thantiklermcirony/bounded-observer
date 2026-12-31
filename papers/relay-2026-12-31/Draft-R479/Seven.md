# Three signs and seven distinguishable cases

**Daniel John Murray · R479 · Finite calculation**

[Main result](Main.md) · [Integer certificate](joint.py) · [Bounds](joint.txt) · [Synthetic test](experiment.py) · [Log](experiment.txt)

Consider three labelled banks A, B, C. There is one device at each bank. The unknown source is fixed throughout. There are two possibilities for the hidden ages.

1. All three are independent uniform integer counts.
2. Two are independent uniform integer counts and the remaining one is their exact sum. Which one is the sum is unknown.

Each independent count has at least 524,288 consecutive nonnegative choices. Starts are arbitrary. Make six million independent trials under the same assignment and source. The statistics require neither timestamps nor offsets. This is a promise on the data generator. Other relations, imperfect steps and drifting clocks may invalidate the classifier.

The independent case receives one answer irrespective of the source, because that sign is lost in the limiting experiment. With a sum, the three possible assignments and the two possible sources give six more answers. The following test has error below one in 50,000 for each case with the stated **finite** windows.

## 1. Prepare and measure

Use the product spin $w$ on both flip branches, as in [the finite timing test](Triple.md). The carrier starts at vertex zero in route $v$. Set $X_b=+1$. At bank $j$ launch display $a$ in
$$
 \big(|X_a=-1\rangle+(c_j-i s_j)|X_a=+1\rangle\big)/\sqrt2 .
$$
The three pairs $(c_j,s_j)$, in order, are
$$
 (153,-104)/185,\qquad (99,-20)/101,\qquad (4,3)/5.
$$
Each has unit norm. They were chosen by a numerical search for separated expected values. We verify the actual rational settings below without assuming they are optimal.

Read only $Z_a$ on each device. Multiply the three signs and keep a running sum of these products. Divide by the trial count and choose the nearest entry in the centre column. Ties may be broken by row order.

| Decision | Centre | Synthetic mean |
|---|---:|---:|
| Independent, source undetermined | 0 | 0.000300 or −0.000049 |
| A is the sum, positive source | 0.022530 | 0.022087 |
| B is the sum, positive source | 0.033375 | 0.033480 |
| C is the sum, positive source | 0.013788 | 0.013530 |
| A is the sum, negative source | 0.028864 | 0.029402 |
| B is the sum, negative source | 0.042126 | 0.041242 |
| C is the sum, negative source | 0.018174 | 0.018637 |

The last column contains simulated draws rounded to six decimals. The two independent cases use positive and negative sources respectively. The decoder uses only the sum of the products and the trial count. This test asks more of the statistics than [the smaller test](Triple.md), which knows the source, assumes a sum and uses 72 devices together.

## 2. Expected product and finite windows

In [the spectrum formulas](Circuits.md) replace the eigenvalue of the spin by $-\sqrt6$, so $h=-\sqrt6/8$. For the positive source the four leaf weights are now $(1+(-\sqrt6+14\delta/(3\sqrt6))/\lambda)/4$. For the negative source the two leaves are $-\sqrt6\pm2$ with equal weight. This follows by the same commuting projection, since the initial eigenvalue is negative and the expectation of the vertex flip at the origin is zero. Use $F_k=a_k,G_k=i b_k$ with this substitution. This sign convention for $b$ is the negative of the one in [Triple](Triple.md). Both take $G$ to be the physical imaginary part.

The mean at bank $j$ is $c_j F+s_j G$. Put $A=\sum_k a_k^3$ and $B=\sum_k a_k b_k^2$. If $j$ is the sum of $i,l$, time averaging retains a mode $k$ at $j$ paired with $-k$ at each other bank. Terms with an odd number of imaginary parts cancel by reversal. The limiting mean is
$$
 A c_i c_l c_j+B(s_i c_l s_j+c_i s_l s_j-s_i s_l c_j).
$$

For a check at finite widths, bound each coefficient magnitude by $m_{jk}=|c_j a_k|+|s_j b_k|$. Write $z_k$ for its unit phase, $N=524288$. For independent clocks the absolute product mean is at most
$$
 \prod_j\sum_k\frac{2 m_{jk}}{N|1-z_k|}.
$$
For the sum case use
$$
 U_i(k)=\sum_{h\ne-k}\frac{2m_{ih}}{N|1-z_h z_k|}.
$$
In the two independent geometric averages, a surviving opposite mode contributes its exact coefficient and the remaining terms have modulus bounded by $U_i(k)$ or $U_l(k)$. Multiplying gives an absolute error at most
$$
 \sum_k m_{jk}
 \left[U_i(k)m_{l,-k}+U_l(k)m_{i,-k}+U_i(k)U_l(k)\right].
$$
The [integer verification](joint.py) uses [outward intervals](../Draft-R478/clock.py) at spacing $2^{-192}$. The absent leaves of the negative source are padded with zero coordinates. The phase coordinates refer to the active angles for that source. With rounding to the stated centres included, every finite mean is within $0.000150$ of its centre. Earlier bounds using 65,536 and 262,144 as minimum widths did not certify this tolerance for every case.

## 3. Sampling error and cost

The smallest distance between the listed centres exceeds $0.004300$. A sampling error of at most $0.002$ therefore preserves the nearest centre. For a sign of arbitrary mean the tilted variance is at most one. Twice integrating the second derivative of the centred log moment generating function bounds it by $s^2/2$. Independence and the exponential Markov bound at $s=0.002$ give
$$
 \Pr(\text{wrong decision})\le 2\exp(-6000000\cdot0.002^2/2)
 =2e^{-12}<1/50000 .
$$
The [script](joint.py) verifies a sufficient partial sum for the last inequality. [Joint.lean](Joint.lean) checks the phase arithmetic, nearest-centre implication and exponent. The resource count is 18,000,000 signs for one classification. The full eight-case diagnostic uses 144,000,000 synthetic signs and separately compares all three launches at both sources to the full motion matrices for ticks 0 through 2,048.

At each trial three devices suffice. Two cannot distinguish which of the three assignments generated the limiting data, since no two rates in this family satisfy a nonzero relation using one copy apiece. This lower bound concerns joint device count in the limiting experiment. It is not a lower bound on trials or a claim about finite-window optimality.
