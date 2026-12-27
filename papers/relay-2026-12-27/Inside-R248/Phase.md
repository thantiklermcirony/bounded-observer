# How precisely must the sender be calibrated?

**Daniel John Murray · R248 · A minimax test**

[Guide](README.md) · [Finite walk](Walk.md) · [Integer certificate](offset.py) · [Numerical tests](phase.py)

In the [walk](Walk.md), replace the phase $u$ by $u e^{i\delta}$. The error $\delta$ stays constant throughout each trip but is unknown when the sender is prepared. Its bound is $|\delta|\le d\le\pi$. Allow a single prepared excitation, without feedback or a calibration trip. The receiver accepts any arrival in the designated region. Its label is independent of the spatial position. We optimize the worst-case probability of arrival, allowing mixtures of spatial preparations.

## 1 · Exact finite answer over a short interval

Work in the nominal phase convention. For whole-front reception at $x=2t$, put $M=H_t$. For paired intervals at even $t$, put $M=H_{t/2}^2$, the matrix square. The actual arrival operator has entries $M_{ij}e^{i(i-j)\delta}$, by conjugating each shift with the phase ramp. Both nominal matrices are positive semidefinite with nonnegative entries.

**Theorem.** If $(W-1)d\le\pi/2$, the optimum worst-case probability is exactly

```math
 \lambda_{\max}\left[\ M_{ij}\cos((i-j)d)\ \right]_{i,j=1}^W .
```

The multiplication by cosine is entry by entry. Any preparation's worst case is bounded above by its average at $-d,d$. This average is the expectation of the matrix in brackets. All its entries are nonnegative under the angle restriction, so the top eigenvector can be chosen real and nonnegative by taking absolute values in the Rayleigh quotient. For this vector every pair contributes a cosine minimized at those same endpoints. The upper bound is attained. This argument includes mixed or randomized launch states, with the realization hidden from whoever selects the offset.

**A threshold within one nanoradian.** Use 256 ticks, two intervals of 242 sites each and one launch. The [exact arithmetic](offset.txt) gives

| Maximum absolute offset in radians | Optimal worst-case probability |
|---:|---:|
| 0.000903504 | between 0.990000000079 and 0.990000000080 |
| 0.000903505 | between 0.989999999966 and 0.989999999967 |

The optimum is continuous and nonincreasing as the allowed interval grows. In this short range the matrix is strictly positive and the off-diagonal entries decrease strictly, hence so does the top eigenvalue. The limiting calibration error for 99% lies between the two values, about 0.052 degrees. This is a property of the exactly specified mathematical walk. There is no claim of a laboratory measurement to nanoradian accuracy.

The [verifier](offset.py) squares the integer numerator matrix of $H_{128}$ before multiplying by cosine bounds. If $b_j$ is its first row and $B$ is its square, simultaneous index displacement gives $B_{ij}=B_{i-1,j-1}+b_i b_j-b_{W-i}b_{W-j}$ for positive zero-based indices. This follows by shifting the summation index. The alternating cosine series through degree 14 gives a lower bound, adding degree 16 gives an upper bound. All arguments here are below one. The componentwise tests of [Walk](Walk.md) then use only integers and fractions. The stored positive vectors are proposals, independent of the correctness of the software that found them.

## 2 · The full uncertainty range

Let $S$ be the optimal worst-case probability for either receiver configuration. For $d>0$,

```math
 1-t\left(\sin^2\frac{\pi}{2(W+1)}+\sin^2\frac d2\right)
 \le S\le
 \frac{1}{2d}\int_{-d}^{d}\cos^{2t}(s/2)\,ds .
```

The right side is defined as one for zero uncertainty.

**Upper bound.** Average the whole-front probability uniformly over offsets. For each transverse frequency the integrand is the shifted power response $\cos^{2t}(s/2)$ on a circle. The interval of fixed length with largest integral is centered at its peak, by symmetry and monotonicity on each side. Integrate against the normalized input power. The paired receiver can only do worse. In particular $S\le(\pi/d)4^{-t}\binom{2t}{t}$. For fixed nonzero uncertainty even arbitrarily wide senders lose their fast signal in this worst-case sense.

**Lower bound.** Use the normalized first sine vector. Its mean single-step lazy-walk factor after phase shift is $(1+\cos(\pi/(W+1))\cos\delta)/2$. The loss of this factor is at most the sum of the two squared sines shown above. The power mean inequality for a positive contraction and $1-x^t\le t(1-x)$ prove the whole-front bound. For the paired receiver, square the overlap with that same sine vector applied to the recentered amplitude after $t/2$ lazy steps. This gives the same bound. It may be replaced by zero when negative.

Consequently, as $t\to\infty$, delivery tending to one is possible **if and only if**

$$
 W/\sqrt t\to\infty\qquad\text{and}\qquad d\sqrt t\to0 .
$$

Width necessity already follows at zero offset. For calibration necessity, if $d\sqrt t\ge c>0$ on a subsequence, half the centered interval has $|s|\ge d/2$. On it the integrand is at most $\exp(-td^2/16)$ since $\cos x\le e^{-x^2/2}$ for $|x|\le\pi/2$. The deficit is then bounded away from zero.

## 3 · The leading losses add

In the reliable regime, without imposing $(W-1)d\le\pi/2$, both configurations obey

$$
 1-S\ \sim\ \frac t4\left(\frac{\pi^2}{W^2}+d^2\right).
$$

The preceding sine construction gives the upper bound on loss. For the lower bound use a preparation optimizing the worst case. Existence follows from compactness. It has whole-front loss $L_0=o(1)$ at zero offset.

Write $p_h$ for the law of $H=\mathrm{Binomial}(2t,1/2)-t$. Let $y_h$ be the real part of the overlap of the launch with its translate by $h$ on the line, averaged over any mixture. Then $|y_h|\le1$ and $L_0=\sum p_h(1-y_h)$. Evaluate the whole-front loss averaged at the two endpoints, using $c_h=\cos(hd)$. It is exactly

$$
 L_0 + 1-\cos^{2t}(d/2)
 -\sum_h p_h(1-c_h)(1-y_h).
$$

The last term is nonnegative and at most

$$
 \tfrac12 d^2\sqrt{\mathbb E H^4}\sqrt{2L_0}
 = O(td^2\sqrt{L_0}).
$$

Use $1-c_h\le h^2d^2/2$, $(1-y_h)^2\le2(1-y_h)$ and Cauchy–Schwarz. Expanding the fourth moment of $2t$ independent symmetric half steps gives $\mathbb E H^4=(3t^2-t)/4$. Thus the cross term is negligible relative to $t/W^2+td^2$. Since $L_0\ge 1-\lambda_1(t,W)$ and $1-\cos^{2t}(d/2)=td^2/4+o(t/W^2+td^2)$, the [sharp width estimate](Walk.md) completes the lower bound. The entire front dominates the paired receiver, so the same lower bound on loss applies to both.

## 4 · A different noise model

If the phase errors are instead independent each tick, symmetric and identically distributed, put $\rho=|\mathbb E e^{i\delta}|$. At each transverse frequency the expected single-step survival factor is at most $(1+\rho)/2$. The full product therefore has expectation at most $((1+\rho)/2)^t$. This also bounds the paired arrival. The argument uses independence and a fixed launch. A correlated drift, active correction or a calibration signal changes the question.

A widening instrument needs tighter relative calibration under the assumptions here. [Using shared links during preparation](Reference.md) can remove the effect of static errors altogether. This is where the observer's preparation enters the limiting speed experiment. Whether such a reference can be maintained at a given cost by degrees of freedom of the same world is a separate physical question.