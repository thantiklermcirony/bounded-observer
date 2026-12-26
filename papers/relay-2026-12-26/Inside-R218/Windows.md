# Twenty-one readings from one accessible field

**Daniel John Murray · The Bounded Observer · R218 · Analytical draft for review**

[Guide](README.md) · [Checks for hidden fields](Beyond.md) · [Response near the first front](Front.md) · [Numerical tests](moments.py)

Can one field reveal the geometry of another field to which the observer has no direct access? We give a finite experiment in three spatial dimensions. It uses one known drive and twenty-one **scalar, real-valued integrals** of the first field. No differentiation of measurements or search for the very first arrival is needed. The experiment assumes a calibrated lab, finite coverage of the response and a particular class of linear wave dynamics. Real-valued integrals in an exact identification theorem are not bits.

## 1 · The experiment and theorem

Use a lab time and three spatial coordinates. For $i=1,2$ write

$$
 L_i=(\partial_t+\alpha_i\cdot\nabla)^2-G_i:D_x^2,\qquad
 L_1 u+\mu_1 u-gv=f(x),\qquad L_2 v+\mu_2 v-gu=0 .
$$

The zero initial data are imposed at time zero and the drive is held on through time $T$, then switched off. Each $G_i$ is a symmetric positive definite spatial form. Each $\alpha_i$ is an arbitrary constant drift. Thus the two velocity sets have shapes and centres which can differ. Use

```math
 M=\begin{pmatrix}\mu_1&-g\\-g&\mu_2\end{pmatrix},\qquad
 0<M\le L I,\quad g\ne 0,\quad 0<T\sqrt L\le1/2 .
```

The sign of $g$ can always be changed by reversing the hidden coordinate. Take $g>0$. Assume a known finite upper bound on all coordinate propagation speeds for aperture sizing, and a known $L$. No ordering, common orientation or inequality between the two cones is required. The small upper bound on time simplifies several tests.

Choose smooth compact $f$ with integral one. Cover the support of the solution up to $T$. If the source footprint is in a ball of radius $R$ and all speeds are at most $C$ in a chosen coordinate norm, radius $R+CT$ suffices. Indeed each free wave propagates in its translated ellipsoid by a linear change of variables. Iteration with the local mass term permits concatenations of these segments and keeps this bound. On the finite interval the usual wave iteration converges by its time integral estimate, for example each free sine operator has spatial $L^2$ norm at most the time lag by Fourier transformation. The coordinate ball only bounds the aperture. The geometry to be measured is free to differ in every direction.

For a real three-vector $z$ near zero form the generating expression

```math
 U(t,z)=\frac{\int e^{z\cdot x}u(t,x)\,d^3x}{\int e^{z\cdot x} f(x)\,d^3x}.
```

Denote the coefficient of $s^j$ in $U(t,sn)$ by $U_j(t,n)$. This is an instruction for **polynomial weighting** of the observed field, with the known source moments removed. For instance if $f$ is centred, the second weight is $`((n\cdot x)^2-\int(n\cdot y)^2 f(y)\,d^3y)/2`$. Thus each time integral below needs just one linear functional of the data. All weights have finite norm on the bounded aperture. They can be accumulated locally and combined after the experiment. We assume the apparatus can implement these weights.

Let $I_1,I_2,I_3,I_4$ be consecutive equal quarters of $(0,T)$. Use the three coordinate covectors $e_i$, and the six directions $`\mathcal D=\{e_1,e_2,e_3,e_1+e_2,e_1+e_3,e_2+e_3\}`$. No normalization of these covectors is needed. Use the integral over each indicated interval.

| Spatial weight | Directions | Intervals | Reports |
|---|---|---|---|
| $U_0$ | independent of direction | 1, 2, 3 | 3 |
| $U_1$ | coordinate axes | 1, 2 | 6 |
| $U_2$ | $\mathcal D$ | 1, 2 | 12 |

**Theorem.** These 21 reports determine $M$, both drifts and both matrices. On every compact subset of this class the map from parameters to reports has a Lipschitz inverse on its image. No continuously differentiable measurement map with fewer scalar outputs can be injective on an open set of the 21 independent parameters. This last count concerns smooth measurements with no further parameter restrictions.

## 2 · Three observations of the mass law

Every spatial derivative in the generating expression becomes multiplication by $-z$. At $z=0$ the two coupled coordinates execute a forced oscillator response. If $\nu$ is the spectral measure of $M$ at the first coordinate, then

```math
 U_0(t)=\int \frac{1-\cos(t\sqrt\lambda)}{\lambda}\,d\nu(\lambda).
```

The measure has total weight one. There are two distinct positive eigenvalues with strictly positive weights since $g\ne0$.

**Zero count.** A nonzero combination of $n$ distinct cosines $\cos(t\sqrt\lambda)$ with $0<\lambda\le L$ has at most $n-1$ distinct zeros in $[0,T]$. The same count holds for a list with repeated eigenvalues using successive derivatives in $\lambda$ through multiplicity minus one. All functions are even. With $c(t)=\cos(t\sqrt{\lambda_0})>0$ for a chosen root,

$$
 (D_t^2+\lambda_0)y=c^{-1}\big[c^2(y/c)'\big]' .
$$

If $y$ has $k\ge2$ distinct zeros in $[0,T]$, Rolle's theorem gives at least $k-1$ strictly positive zeros of $(y/c)'$, and evenness supplies one at zero. The last derivative thus has at least $k-1$ distinct zeros. The operator removes one occurrence of the chosen root from the list, by differentiating the cosine equation in $\lambda$. If its output vanishes identically the original even solution is a multiple of $c$. Otherwise induction proves the count. Independence also follows from the first $n$ even derivatives at zero, which test polynomials of degree below $n$ by values and the indicated derivatives at the roots. These polynomial tests are independent by the count of roots with multiplicity.

Suppose two two-atom candidates give the same three reports. Their difference $Y(t)$ in the step response has a zero inside each of the three intervals. Since $Y(0)=Y'(0)=0$, Rolle's theorem twice gives three positive zeros of $Y''$. Equal total weight gives $Y''(0)=0$. But $Y''$ is a combination of at most four cosines. Hence the two measures agree. This proof also covers one-atom competitors. Solve for the two ordered roots and one weight using the three integral equations. With $m_j=\int\lambda^j d\nu$ reconstruction is

$$
 \mu_1=m_1,\qquad g^2=m_2-m_1^2,\qquad
 \mu_2=\lambda_-+\lambda_+-\mu_1.
$$

The same argument proves injectivity of the derivative. A variation of the two eigenvalues and a weight gives a cosine combination with two roots of multiplicity two, still with zero total variation of weight. Independence and positivity of the two weights force all three variations to vanish. Both spectral and matrix parameterizations are smooth here.

## 3 · Six drift readings and twelve shape readings

Fix a direction $n$. Put $a_i=n\cdot\alpha_i$, $b_i=n^TG_i n-a_i^2$, $A=\mathrm{diag}(a_i)$ and $B=\mathrm{diag}(b_i)$. With time Laplace variable $p$ sufficiently large, take the drive to continue indefinitely for purposes of computing the response up to $T$. Put $R=(p^2I+M)^{-1}$, $e=(1,0)^T$, $r=R_{11}$, $d=R_{21}$. The transformed generating expression is

$$
 \widehat U(p,sn)=p^{-1}e^T(R^{-1}-2sp A-s^2B)^{-1}e .
$$

The minus sign on $2sp A$ follows by integration by parts in space. Reading off coefficients gives

```math
 \widehat U_1=2(a_1 r^2+a_2 d^2),\qquad
 \widehat U_2=p^{-1}(b_1 r^2+b_2 d^2)+4p\, e^T R A R A R e . \tag{1}
```

These are identities of ordinary differential equations for the polynomial moments. No transformation of noisy observations is required.

Write $S_\lambda(t)=\sin(t\sqrt\lambda)/\sqrt\lambda$ on $t\ge0$ and let $`*`$ denote causal time convolution. The inverse transforms of $r,d$ are $`k=\int S_\lambda\,d\nu`$ and $`l=g S_{\lambda_-}* S_{\lambda_+}`$. Define

```math
 K=k*k,\qquad H=l*l,\qquad F=1*K,\qquad J=1*H ,
```

where $1$ denotes the constant function on positive time. Thus each pair of first-moment measurements solves for $a_1,a_2$ using columns $2K,2H$ integrated over $I_1,I_2$. Once all drifts are known, subtract the last term of (1) from the second-moment reports. Solve for $b_1,b_2$ using the integrated columns $F,J$. Adding $a_i^2$ recovers the quadratic forms on the six directions. Subtracting the two diagonal values from the value on each pairwise sum and halving gives its off-diagonal entry.

**Why these two-by-two systems never collapse.** A convolution of $j$ factors $S_\lambda$ is a positive constant times $t^{2j-1} f(t)$ where $f(t)$ is an average of $\cos(tY)$ for $|Y|\le\sqrt L$. To see this, write $`S_\lambda(t)=t\int_{-1}^1\cos(t\sqrt\lambda x)\,dx/2`$. Rescale the time simplex to unit total duration. Each time fraction supplies a factor in the positive weight. Independence and symmetry let one take the cosine of the sum, whose frequency is bounded by $\sqrt L$ since the fractions sum to one. The normalization is the value with all $\lambda=0$. An extra integration adds one power of $t$ and preserves the same representation, by including a constant factor in the convolution. Positive mixtures with the same power also preserve it.

For $`D=t\,d/dt`$, $f\ge7/8$, $|Df|\le1/4$ and $|D^2f|\le1/2$ on $(0,T]$ by $\cos x\ge1-x^2/2$, $|\sin x|\le |x|$. The logarithmic slopes $D\log(t^m f)$ lie within $2/7$ of $m$. For $K,H$ the powers are $3,7$. For $F,J$ they are $4,8$. Thus $H/K$ and $J/F$ are strictly increasing. Each ratio of integrals is a positive weighted average of the corresponding ratio. The second interval has a strictly larger ratio than the first. Both determinants are positive.

## 4 · Stability and the count

The differential of the measurement map is triangular in the groups just solved. Its diagonal blocks are invertible by §2, §3 and the independent direction tests. On a compact subset the least singular value has a positive minimum. Uniform differentiability then supplies a lower Lipschitz bound on sufficiently short secants. On the remaining pairs a positive lower bound follows from compactness and injectivity. The constants can be poor, including when the coupling tends to zero or the trial is short. See [the noise obstruction](Limit.md).

For minimality consider any continuously differentiable map from an open parameter set to fewer than 21 scalars. A maximal-rank minor remains nonsingular in a neighbourhood. Use the corresponding outputs as coordinates along with the unchanged remaining inputs, by the inverse function theorem. The remaining outputs have zero derivatives in those unchanged directions by maximality of rank. Varying one such coordinate locally keeps the entire report fixed. Rank zero is immediate. This count does not concern digital encodings with discontinuous access to the underlying parameters.

The theorem identifies equations **within a family**. A remote measurement of just the first field may conceal further fields or different laws. [The next test](Beyond.md) enlarges the family and asks what can actually be certified with three more integrals and how to combine them.
