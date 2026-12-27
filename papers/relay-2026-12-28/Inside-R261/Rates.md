# The least visible input has the same exponential rate

**R261 · A finite certificate and the two leading constants for a receding receiver**

[Guide](README.md) · [Model and upper bound](Walk.md) · [Signed moments](moments.txt) · [Independent quadrature](circle.txt)

Launch an unknown unit polarization $(a,b)$ at the origin. Use the constant real coin $C$ of [the walk](Walk.md), with $c=2/5$ and $s=\sqrt{21}/5$. Denote by $P_-(L)$ and $P_+(L)$ the minimum and maximum probabilities, over unit polarizations, of ever reaching the absorbing cut. These are the two eigenvalues of the Gram matrix of the arrival map.

For $A=1120/81$ the leading terms are

$$
\boxed{\quad
P_-(L)\sim\frac{4}{119\sqrt{\pi A}}\frac{16^{-L}}{L^{3/2}},
\qquad
P_+(L)\sim\frac{85}{21\sqrt{\pi A}}\frac{16^{-L}}{\sqrt L}.
\quad}
$$

The leading coefficients are approximately 0.00510002 and 0.61412700. The exponent is common. The ratio of best to worst grows linearly with depth. This is a paper derivation. The [finite bound](#finite) gives a separate route to the common exponent.

## 1 · An identity for the recorded amplitudes

The ceiling in the cut position rises on each odd tick. Only a right-moving component at an even tick $2k$ can reach the cut, then precisely at $x=L+k$. Write $y_k$ for that amplitude before removal. Let $\psi_t$ be the survivor after removal.

Choose nonzero $z,\beta$ with $\beta-\beta^{-1}=c(z-z^{-1})$ and put

$$
w(z)=z(\beta-zc)/s,\qquad F_t(z)=\sum_x z^x(1,w(z))\psi_t(x).
$$

The row is an algebraic left eigenvector of $\mathrm{diag}(z,z^{-1})C$ with eigenvalue $\beta$. Use ordinary multiplication with no complex conjugation in this identity. Telescoping through even $T$ gives exactly

$$
a+w(z)b=z^L\sum_{k=1}^{T/2}(z/\beta^2)^k y_k+R_T(z),
\qquad R_T=\beta^{-T}F_T(z).
$$

**Sign check.** The [direct evolution](walk.py) uses a rotation with opposite second row to $C$. Each left step changes sign. Every path to $L+k$ at time $2k$ has exactly $(k-L)/2$ left steps. Multiply the recorded row by $(-1)^{(k-L)/2}$ when this is an integer. All other rows vanish. This leaves the Gram matrix unchanged. An initial check omitted this sign and failed. For $L=1$ and right initial polarization, the uncorrected zeroth moment after scaling is about 0.51854 instead of one. The [test](moments.py) retains that failure as a control.

<a id="finite"></a>
## 2 · A finite bound for every polarization

For real $z$ near 4 choose positive $\beta$. At 4 the values are

$$
\beta=2,\quad \beta'=17/50,\quad w=8/\sqrt{21},
\quad w'=4/(5\sqrt{21}),\quad
\frac{d}{dz}\log(z/\beta^2)=-9/100.
$$

Evaluate the identity and its derivative at 4. The two measured combinations are $4^L\sum y_k$ and $4^L\sum(L/4-9k/100)y_k$. Up to their remainders they equal $u=a+8b/\sqrt{21}$ and $v=4b/(5\sqrt{21})$. Since $a=u-10v$ and $|b|\le6|v|$, normalization gives $1\le |u|+16|v|$. At least one magnitude is at least $1/17$.

Take $T=400L$. Both remainder magnitudes at 4 are bounded by

$$
1000L\left[2(729/800)^{200}\right]^L<1/100 .
$$

To see this, use the [weighted norm](Walk.md) at 2. It gives $`\|\psi_T\|_2\le\sqrt2(27/20)^T`$ since $\beta(2)<27/20$. In this paragraph the subscript 2 denotes tilt 2. The remaining positions satisfy $`-T\le x<L+T/2`$. Factor $4^x$ into $2^x2^x$ and apply Cauchy–Schwarz, using $`\sum_{x<B}4^x=4^B/3`$ for integer $B$. Differentiating the prefactor of each row costs at most $|x/4-17T/100|\le168L$. The row $(1,w)D_2^{-1}$ has norm less than 2 and its derivative has norm below one. Combining gives the displayed bound. The bracket is less than $10^{-7}$, and $Lq^L\le q$ for $0\le q\le10^{-7}$ and integer $L\ge1$.

One measured combination has magnitude at least $1/25$. There are $200L$ terms and each coefficient inside the scaled sums has modulus at most $20L$. A second application of Cauchy–Schwarz proves

```math
\frac{16^{-L}}{50\,000\,000 L^3}\le
\sum_{k=1}^{200L}|y_k|^2\le P_+(L)\le4\,16^{-L}.
```

The lower bound holds for every polarization, so it also bounds $P_-(L)$ below. All of this uses finitely many steps.

## 3 · Whole lifetime on the unit circle

Set $q=z/\beta^2$ and take $|q|=1$. Choose the unique root with $|\beta|>3/2$ of

$$
c q^2\beta^4-q\beta^3+q\beta-c=0,\qquad z=q\beta^2 .
$$

Here is a justification for the branch. For $r=|\beta|>1$, the weighted singular-value calculation at $|z|=r^2$ gives $r-r^{-1}\le c(r^2-r^{-2})$. The phases of $z$ contribute only a diagonal unitary after the weighted matrix. Thus $1\le c(r+r^{-1})$. This excludes $`1<r<2`$ for all $0\le c\le2/5$, with the corresponding $s=\sqrt{1-c^2}$. In the reciprocal variable $\xi=1/\beta$ the polynomial is $cq^2-q\xi+q\xi^3-c\xi^4$. At $c=0$ it has precisely one zero in $|\xi|<2/3$. No zero crosses the circle as $c$ increases. Counting multiplicity, the desired root remains unique and simple. It varies analytically near each point of the unit circle.

Equality $r=2$ requires the top singular direction of the real symmetric weighted matrix at 4. It has two nonzero components and a simple top singular value. The extra diagonal phases must therefore be equal for that vector to remain an eigenvector of modulus 2. This forces $z=\pm4$, with $\beta=\pm2$ respectively, hence $q=\pm1$.

The remainder goes uniformly to zero. In the argument of section 2, replace 4 by $|z|$ in the first factor, giving a geometric sum in $|z|/2\ge2$. The time-dependent factor is bounded by $(\beta(2)/\sqrt2)^T$ because $|\beta|=\sqrt{|z|}$. All remaining constants are bounded around the circle at each fixed depth. Consequently

$$
Y(q)=\sum_{k\ge1} y_k q^k=z^{-L}(a+w(z)b).
$$

Parseval yields the probability by integrating $|Y|^2$ over angle with measure $d\theta/(2\pi)$. This also gives the complete two-by-two Gram matrix before choosing the input.

## 4 · Extracting the constants

There are two identical peaks, interchanged by $(q,\beta,z)\mapsto(-q,-\beta,-z)$, which leaves $w$ unchanged. Near $q=e^{i\theta}=1$ put $u=\log(z/4)$. Then $\log\beta=\mathrm{asinh}(c\sinh(\log4+u))$ locally. The first two derivatives of $\log q$ in $u$ at zero are $-9/25$ and $-2016/3125$. Inverting the analytic series gives

$$
\log|z/4|=\frac{560}{81}\theta^2+O(\theta^4),\qquad
w=\frac8{\sqrt{21}}-\frac{80i}{9\sqrt{21}}\theta+O(\theta^2).
$$

Real coefficients imply conjugation symmetry at opposite angles. Write $w_0=8/\sqrt{21}$ and $D=1+w_0^2=85/21$. Use the orthonormal basis $(1,w_0)/\sqrt D$ and $(-w_0,1)/\sqrt D$. At the peak the first squared response is $D$. The second starts with $6400\theta^2/(81\cdot21D)$. The linear off-diagonal term integrates to zero by odd symmetry.

Away from fixed small peak neighbourhoods, compactness gives an exponentially smaller contribution. Within them, after extracting $16^{-L}$ and rescaling $\theta$ by $1/\sqrt L$, a Gaussian dominates the integrand because the quadratic coefficient is positive. The combined zeroth moment is $1/\sqrt{\pi A L}$ and the second moment is smaller by $1/(2AL)$ to leading order. The integrated off-diagonal is $O(16^{-L}L^{-3/2})$. Its squared magnitude divided by the diagonal gap contributes only $O(16^{-L}L^{-5/2})$ to the smaller eigenvalue. This proves the constants above.

The [circle calculation](circle.py) tests signed amplitudes against direct propagation through depth 16 and compares two angular grids. At depth 32,768 the scaled low and high values differ from their respective leading constants by about 0.017% and 0.006%. These are numerical checks of a model calculation. The asymptotic result relies on the homogeneous coin, the given motion of the boundary and the stated collection rule.
