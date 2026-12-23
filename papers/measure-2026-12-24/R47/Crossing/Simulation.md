# When a shorter pulse stops working

**Six-dimensional diagnostic** · [Python calculation](small.py) · [Results](small.txt) · [Four-window analysis](Windows.md)

An increasingly narrow, fixed-area pulse can fail even as two different background calculations agree to eight decimal places. The reason is the square root acting on the drive itself. Its response to a tall pulse depends on the product of the background scale and the pulse duration.

This test uses three pulses and measures level $A$ directly. The four-window construction uses a fourth pulse to record the result on a tag, different scales and an oscillator background. The example below isolates pulse calibration and time ordering. It supplies no empirical test or estimate for the full oscillator.

## Finite model

Use $\alpha=-\log y$ increasing from $-\log2$ to zero, $C=0.00034124$, $A_0=0.00080594$, $k=2.5\sqrt C$ and $s=8$. Put

$$
 H(y)=\sqrt{A_0+C y^3},\quad L_0=P/\sqrt C,\quad
 S(y)=L_0 H(y)/y^3,\quad S^2=P^2/y^3+(A_0/C)P^2/y^6 .
$$

For $P\ge128$ take a positive background square
$$
 R_b^2=S^2 I_2+T,\qquad T=I_2/s+P(Z/y^3+4X/y^6).
$$
Here $Z,X$ are the Pauli matrices. The background orientation changes with $y$, so generators at different times generally fail to commute. The chosen scalar scaling is an input. The state begins in the positive $Z$ eigenstate tensored with $B$.

In the order $B,C,A$, let $`M_d=k y\,\mathrm{diag}(1+2y^2,9,3y^2)`$. The first pulse takes the first $w$ of log time, the second is centered at $-\log\sqrt3$ and the third takes the last $w$. In each window add $\pi H(y_j)\Pi_j/w$ to $M_d$ with $y_j=2,\sqrt3,1$ respectively. Here $\Pi_j=(I-U_j)/2$, with $U_j$ successively a Hadamard on $B,C$, an exchange of $C,A$ and a Hadamard on $B,A$. Each acts as the identity on the unused level.

The four columns of probabilities in [the output](small.txt) implement the following generators.

* **Full** uses $\sqrt{R_b^2\otimes I_3+(2L_0/y^3)I_2\otimes M}$.
* **Scalar** sets $T=0$ and retains the square root.
* **Linear** uses $M/H$ with the common phase removed.
* **Adjusted** repeats the full calculation with a positive pulse strength correction derived below.

The code diagonalizes each instantaneous matrix and composes unitary midpoint steps, splitting exactly at every rectangular edge. To retain precision it computes the eigenfrequency relative to $S$ as $\lambda/(\sqrt{S^2+\lambda}+S)$, where $\lambda$ is an eigenvalue of the perturbation of $S^2 I$. Each reported row uses 128 steps per segment. All probability changes from 64 to 128 steps were below $6\times10^{-6}$. This refinement check is a numerical diagnostic.

## The three different limits

At fixed $P$, shortening a pulse makes its integrated root generator $O(\sqrt w)$ because the squared generator is $O(1/w)$. All three gates approach the identity. Between them the free generator preserves the individual levels. Consequently the unadjusted final probability in $A$ tends to **zero**.

For the joint limit $P\to\infty$, $w\to0$, the free evolution after removing $S$ has generator
$$
 T/(2S)\otimes I_3+ I_2\otimes M_d/H + O(1/P).
$$
Indeed the perturbation is $O(P)$ and $S$ is bounded below by a positive multiple of $P$ uniformly. The background can therefore rotate without affecting the limiting readout in each free interval.

Inside a pulse the terms $T$ and $(2L_0/y^3)M_d$ change the generator by only $O(1)$, uniformly in width. To see this, both squared matrices $F,G$ with and without these terms have minimum eigenvalues bounded below by $cP^2$ for some $c>0$. The difference of roots solves $`\sqrt F\,D+D\sqrt G=F-G`$. Integrating $e^{-t\sqrt F}(F-G)e^{-t\sqrt G}$ over positive $t$ bounds its norm by $`\|F-G\|/(2\sqrt c P)`$. Integrating the resulting generator error over the pulse bounds the unitary error by $O(w)$.

The remaining generator relative to $S$ acts only on the projector. Multiplying it by $w$ gives

```math
 \sqrt{(w S(y))^2+2\pi w S(y)\, H(y_j)/H(y)}-w S(y).
```

This tends uniformly within the shrinking window to a rotation angle

```math
 \theta_j=\sqrt{b_j^2+2\pi b_j}-b_j,\qquad
 b_j=\lim (Pw)\frac{H(y_j)}{\sqrt C\,y_j^3}.
```

The continuous endpoint values are $0$ and $\pi$ at $b_j=0$ and $+\infty$, the latter by rationalizing. Thus the limiting gate is $I+(e^{-i\theta_j}-1)\Pi_j$. For a finite positive product these are partial rotations, generally different at each crossing.

When $Pw\to\infty$ the ideal gates recover the [phase integral](Resolution.md). The probability in $A$ is

```math
 \sin^2\!\left[\frac{k}{2}\int_1^2\frac{\min(y^2-1,8-2y^2)}{H(y)}\,dy\right]
 \simeq0.20294531 .
```

At $Pw=5.12$ the limiting three partial rotations instead give **0.07498396**. The code evaluates the diagonal phases separately between the gates by Gaussian quadrature and compares the ideal product with the integral above.

## A positive calibration and its price

For the adjusted column multiply the pulse in $M$ by
$$
 1+\frac{\pi}{2w S(y_j)}.
$$
Squaring $S(y_j)+\pi/w$ proves this exactly compensates the scalar square root at the crossing, ignoring the free terms. For $b=wS(y_j)$, $u=S(y)/S(y_j)$ and $v=H(y_j)/H(y)$, the modified angle across the support is
$$
 \sqrt{(bu)^2+2\pi buv+\pi^2uv}-bu .
$$
Since $u,v\to1$ uniformly, this tends to $\pi$ for every finite limiting $b$, including zero, and also for $b\to\infty$ by rationalizing. Thus in this finite model the adjusted joint limit recovers the ideal gates even for bounded $Pw$. At fixed $P$ the free evolution still has its original square-root response. This correction requires a known crossing scale and can raise the proper energy to order $1/(Pw^2)$ on top of the $1/w$ drive. It does not supply the controller.

| $P$ | $w$ | Full | Scalar | Linear | Adjusted |
|---:|---:|---:|---:|---:|---:|
| 128 | $6.104\times10^{-7}$ | 0.000112 | 0.000112 | 0.202944 | 0.162942 |
| 8,388,608 | $6.104\times10^{-7}$ | 0.074987 | 0.074987 | 0.202944 | 0.202940 |
| 134,217,728 | 0.0025 | 0.203712 | 0.203712 | 0.203730 | 0.203730 |

The second row is the important control. Replacing the rotating background by its scalar part barely changes the answer. Linearizing the response to the pulse shifts the probability by about **12.8 percentage points**. The corrected drive restores the ideal result at these scales.
