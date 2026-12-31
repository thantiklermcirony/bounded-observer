# Two changes in the same region

The leading price in [the main result](Main.md) does **not** multiply automatically by the degree. For smooth steps converging in $L^2$ to the identity, define $C_2$ to be the infimum of the limiting inferior cost over sequences with absolute degree two. Then

```math
 c_*<C_2<1.994\,c_*<2c_* .
```

Two shrinking changes kept at distinct fixed locations cost at least $`2c_*`$ if each carries a nonzero local degree and the field is exactly the identity off the two separated shrinking balls. The gap and the explicit upper bound are different arguments. The sharp two-unit constant is open here.

## A pair below the sum

On $\mathbb R^3$ put $q_a(y)=((|y|^2-a^2),2ay)/(|y|^2+a^2)$ and $O=\mathrm{diag}(1,-1,-1)$. Use

```math
 F_t(y)=q_1(y)q_t(Oy),\qquad 0<t<1.
```

Both factors have degree $-1$. The [first variation](Bubble.md) already predicts a saving for a truncated inner factor as $t\to0$, since the derivative of the translated outer factor at zero is $-2I$ and $\mathrm{tr}(-2O)=2$. Here is a separate explicit bound for the untruncated pair.
$$
 \frac{\mathcal E(F_t-1)}{12\pi^2}=
 2-\frac{4t}{3(1+t)^2}+
 \frac{64t^2}{3(1-t^2)^2}\log\frac{(1+t)^2}{4t}.
$$
At $t=1/100$ it lies strictly between $1.9938401578$ and $1.9938401580$. Cut off both angles at large radii. The discarded difference and derivatives of order $j\le2$ have bounds $C r^{-1-j}$ there, giving vanishing cubic seminorm by the gradient and Hessian product estimate. Fix a finite cutoff preserving the strict inequality below $1.994$. Shrink the compact pair into the torus using the [periodic comparison](Bubble.md). Orientation reversal gives the other sign.

**Derivation.** Let $s=|\xi|$, $\omega=\xi/s$, and use the Fourier transform conventions of the single change. For $a=1,t$ let
$$
 (f_a,B_a,W_a,T_a)=e^{-as}
 \left(\frac1s,\frac{as+1}{s^2},\frac{as+1}{s^3},
 \frac{a^2s^2+3as+3}{s^3}\right),\qquad
 \Delta F=(F_t-F_1)/(1-t^2)
$$
where the last notation acts on these radial functions only. The transform of $1/(|y|^2+a^2)$ divided by $2\pi^2$ is $f_a$. Its gradient is $-B_a\omega$ and Hessian $T_a\omega\omega^\mathsf T-W_a I$ off zero. Use partial fractions for the two denominators before differentiation so the common singular distribution in their Hessians cancels. Put
$$
 A=-2f_1-2t^2f_t+4t^2\Delta f+4t\Delta W,\quad K=4t\Delta T,\qquad
 L=-2B_1+4t^2\Delta B,\quad J=-2tB_t+4t\Delta B .
$$
Multiplying quaternions and transforming shows the scalar part after division by $2\pi^2$ is $A+K\omega^\mathsf TO\omega$. The vector part is $i(L\omega+JO\omega)-K(\omega\times O\omega)$. The cross-product convention does not affect the squared modulus. Its spherical average combined with the scalar square is $A^2+K^2+L^2+J^2-2(AK+LJ)/3$ by $`\mathrm{tr}\,O=-1`$. Integrate against $s^5 ds/6$ for the displayed ratio.

For a reproducible simplification, multiply $(A,K,L,J)$ by $s^3$ and collect each exponential into a vector polynomial of degree two. For each pair of exponentials with rates $a,b$ the coefficient of degree $j>0$ contributes $(j-1)!/(a+b)^j$ times that coefficient before division by six. The constant coefficients sum to zero and contribute $-\log(a+b)$ times their values by integrating exponential differences over $ds/s$. This yields the formula. [Exact arithmetic](cluster.py) carries out the coefficient operations at the stated rational input and bounds the logarithm by the positive series $2\sum z^{2j+1}/(2j+1)$ for $z=(1-t)^2/(1+6t+t^2)$ with a geometric tail. It also directly integrates the squared components. [Results](cluster.txt).

## Why two cannot get arbitrarily close to one

Here are details of the compactness argument. Suppose smooth $v_j\to1$ in $L^2$, $|\deg v_j|\ge2$, $`E(v_j)\to c_*`$. Set
$$
 U_j(p,t)=\int v_j(p+tz)d\mu(z),\qquad U_j(p,0)=v_j(p).
$$
For every $0<\epsilon<1$ these converge uniformly to one on $\epsilon\le t\le1$ by the uniformly bounded periodized densities. The degree difference between the lower and upper faces forces a zero at some $(p_j,t_j)$ with $t_j\to0$. Indeed without zeros normalization is a homotopy. With just one simple interior zero the difference has absolute value one, by removing a small ball and applying the boundary degree identity.

**Each zero consumes the leading price.** Write $v_j(p_j+t_j z)=f_j(z)$. Truncate to $R_j\to\infty$ with $t_jR_j\to0$, center and normalize as in [the endpoint argument](Endpoint.md). Call the test $h_j$ and its full sphere extension $w_j$. The truncated mean vanishes in the limit because the full mean is zero. Thus $`\|w_j-f_j\|_{L^2(\mu)}\to0`$. The spectral estimate of [the averaging lemma](Averages.md) gives

```math
 1-o(1)\le E(v_j)\left(\frac{2\pi}{3m_{R_j}}-\frac{\pi}{2m_{R_j}}\|\Pi_{\ge2} w_j\|^2+o(1)\right).
```

Consequently along a subsequence $f_j$ tends strongly in spherical $L^2$ to $My(z)$ in the finite-dimensional first harmonics. Pointwise length one passes to the limit almost everywhere, so $M$ is orthogonal by continuity and the quadratic identity on the sphere.

**Separated zeros are impossible at this price.** Each centered test gives a Fourier functional with representing vector of squared norm $`\le 1/c_*+o(1)`$ in the weighted pairing, and pairing with the energy vector of $v_j$ equal to $1-o(1)$. In coordinates its components are the Fourier integrals of the translated scaled test measure times $|n|^{-3/2}$, $n\ne0$, with conjugation chosen for the pairing. Two such vectors are asymptotically orthogonal in either of the following cases.

* Scale ratio $t_1/t_2\to0$. Split at $N=(t_1t_2)^{-1/2}$. The smaller scale's squared norm below $N$ is $O((t_1N)^2)$ by zero mean, bounded first moment and $\sum_{0<|n|\le N}|n|^{-1}=O(N^2)$. The larger scale's squared norm above $N$ is $O((t_2 N)^{-3})$ by Parseval and the squared density norm $O(t_2^{-3})$ of its bounded test.
* Distance $d$ between centers divided by $\max t_i$ tends to infinity. Choose a common truncation radius growing so slowly that $R\max t_i=o(d)$. In the cross pairing subtract the constant kernel value at the center difference. The rest is $O(R\max t_i/d)$ by smoothness away from zero and the local logarithm. Both tests have bounded total variation.

Cauchy–Schwarz with the sum would give $`4-o(1)\le E(v_j)(2/c_*+o(1))`$, impossible. These estimates also give the lower bound $`2c_*`$ whenever there are two such separated zeros and bounded cost, without assuming near equality.

**Comparable zeros coalesce into a simple one.** In coordinates $(p_j+t_j z,t_j s)$ the averages converge in $C^1$ on compact subsets of $s>0$ to $\int My(z+sx)d\mu(x)$. Indeed after changing integration variable the translated scaled density and its parameter derivatives are bounded by a constant times the original density there. Strong spherical $L^2$ convergence suffices. Remove $M$ by rotation. For $z\ne0$ the vector part dotted with $z$ is positive, by reflecting the integration variable across $z^\perp$ and using strict radial decrease of the shifted density away from its center. At $z=0$ its derivative in $z$ is a positive scalar times identity, by differentiating the shifted density. The scalar part at $z=0$ is strictly increasing in $s$ with positive derivative, and vanishes at one by spherical symmetry. Thus the limiting zero $(0,1)$ is unique and simple. In a small convex neighborhood the derivative of the approximants is uniformly close to the same invertible matrix, which gives injectivity by integration along segments.

Any second zero along a subsequence is either separated as above or remains in a compact rescaled region and must converge to this unique zero, contradicting local injectivity. The first zero is simple as well. This contradicts $|\deg v_j|\ge2$. If the infimum were $`c_*`$ a diagonal choice of one term per sequence would give precisely this contradiction. The main lower bound excludes smaller values.

Finally, for two disjoint shrinking supports separated by a fixed distance, split departures from one into their two components. The cross energy tends to zero since the kernel of $|D|^3$ is smooth off the diagonal (apply $(-\Delta)^3$ to the lattice kernel there), and each $L^1$ norm tends to zero. Each nonzero-degree component costs at least $`c_*`$ in the limit by the main theorem. Separate shrinking single changes attain this sum.
