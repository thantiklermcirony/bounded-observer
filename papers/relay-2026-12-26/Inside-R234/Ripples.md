# Where the record loses information

**Daniel John Murray · The Bounded Observer · R234 · Exact examples**

[Experiment](index.html) · [Classification](Resolution.md) · [Code](ripples.py) · [Report](ripples.txt)

## 1 · A sequence with conserved positive energy

Work in fixed geometric units with periodic spatial coordinates of period $2\pi$. Use

$$
 ds^2=dt^2-dx^2-a_N(x)^2dy^2-dz^2,\qquad
 a_N=1+\lambda N^{-2}\cos Nx,\qquad 0<\lambda<1 .
$$

The transverse scale and slope depart from the flat values by at most $\lambda/N^2$ and $\lambda/N$. This gives $C^1$ convergence of the metrics. The Gaussian curvature of the positive $x,y$ surface is $q=-a_N''/a_N$. The two-dimensional curved factor has Ricci tensor $q h_{xy}$ in the sense of its positive metric, while the $t,z$ plane is flat. Contraction in the spacetime metric gives $R_g=-2q$ and

$$
 G=q(dt^2-dz^2).
$$

Compare this linear response with a trial tensor $T_{ab}=G_{ac}g^{cd}G_{db}$, using a unit reference curvature to fix dimensions. On these products alone

$$
 T=q^2(dt^2-dz^2).
$$

This source is conserved since the plane form is parallel and the coefficient varies only across the plane's transverse directions. Its energy is nonnegative, the longitudinal pressure is minus the energy, and both transverse pressures vanish. For a future timelike velocity the mixed tensor returns $q^2$ times the projection onto the Lorentzian plane, future causal or zero. This gives the dominant energy condition, allowing saturation. It is the stress pattern of parallel strings. Positivity and conservation on this family do not imply off-shell conservation of the trial tensor. The linear comparison has sign-changing energy and serves as a mathematical comparator.

Take a normalized coordinate average over one spatial period, including the volume factor $a_N$. Since $\langle a_N\rangle=1$, this equals the proper-volume mean. With $`t_*=\lambda/N^2`$, $`s=\sqrt{1-t_*^2}`$,

```math
 \langle a_N q\rangle=0,\qquad
 \langle a_N q^2\rangle
 =\lambda^2\left\langle\frac{\cos^2\theta}{1+t_*\cos\theta}\right\rangle
 =\lambda^2\frac{1/s-1}{t_*^2}
 =\frac{\lambda^2}{s(1+s)}
 \longrightarrow\frac{\lambda^2}{2}.
```

Indeed the tangent half-angle change on $(-\pi,\pi)$ gives $`\langle (1+t_*\cos\theta)^{-1}\rangle=1/s`$ by integrating $`1/((1+t_*)+(1-t_*)z^2)`$ over the real line with normalization $1/\pi$. Polynomial division gives the next equality. The factor $1/s$ matters at low frequencies. For $\lambda=1/2$ the square-law mean is always at least $1/8$ although the limiting metric demands zero. The discrepancy also persists for fixed local smooth windows with nonzero integral by periodic averaging. Complete periodic tests can be localized by a finite partition of unity and fixed changes of scale.

**An information loss with a number.** A single decoded answer shared by flat space and any one of these square-law inputs has worst error at least $1/16$ in these units. Every positive input error radius about flat space contains such a pair. The [action-based competitor](Duration.md) has limiting shift $1/864$ for the same amplitude and a different, generally sign-changing source.

## 2 · Why the order of the input record matters

For any positive transverse factor $a$ in this product and any smooth periodic mask $w$ of slope at most one the Einstein total per unit transverse coordinate area, normalized by coordinate period, is

$$
 I(w)=\langle -w a''\rangle=\langle w'a'\rangle .
$$

A slope error at most $\eta$ changes every such total by at most $\eta$. With $|a''|\le L$, a uniform partition of mesh $h$ and noisy slope samples $d_j$ with error at most $\eta$, one finite decoder is

```math
 \widehat I(w)=\frac{1}{2\pi}\sum_j d_j\,[w(x_{j+1})-w(x_j)],
 \qquad |\widehat I-I|\le\eta+Lh/2.
```

Integrate the pointwise error $\eta+L(x-x_j)$ on each interval. For the family above $L=\lambda$ for all $N$. The encoder sends slope samples once. The decoder can apply any allowed window later. A known bound on the slopes and quantization to finite accuracy make this a finite message. If a desired tolerance is $\epsilon$, take $\eta\le\epsilon/2$ and $h\le\epsilon/L$ for $L>0$. The mesh size then has **no dependence on the frequency of the input**.

Metric values alone without a derivative prior are insufficient. Replace $a_N$ by $1+\lambda N^{-1}\cos Nx$. It tends uniformly to 1. The allowed window $w_N=(1+\cos Nx)/(2N)$ has slope at most $1/2$ and the linear mean becomes $\lambda/4$ for every $N$. Thus the Einstein density also fails a stricter $C^0$ input requirement. In the opposite direction, giving a $C^2$ error guarantee makes every smooth local second-order rule stable on small neighborhoods, including the square law. The chosen error budget does real work.

## 3 · A cancellation a fixed window can miss

In four **spatial** dimensions take two independent curved factors, with spatial line element

$$
 dx^2+a(x)^2dy^2+dz^2+b(z)^2dw^2,\qquad
 a=1+\lambda N^{-3/2}\cos Nx,\quad b=1+\lambda N^{-3/2}\cos Nz.
$$

Use the static product with time. Both first derivatives tend to zero. In the spatial curvature tensor on the normal's rest plane, consider the Euler combination $(|\mathrm{Riem}|^2-4|\mathrm{Ric}|^2+\mathrm{Scal}^2)/8$ with the positive metric. It is $q_1q_2$ on the product because the squared norms are $4(q_1^2+q_2^2)$ and $2(q_1^2+q_2^2)$, and the scalar is $2(q_1+q_2)$. Equivalently project spacetime curvature onto the rest plane and reverse its overall sign for the positive spatial convention. The measured density is

```math
 ab\,q_1q_2=\lambda^2 N\cos Nx\cos Nz .
```

Every fixed smooth window gives a vanishing limit along this sequence, by two integrations by parts. Yet the moving family $w_N=(1+\cos Nx\cos Nz)/(2N)$ has height and Euclidean slope at most one and gives the normalized mean $\lambda^2/8$, exactly $1/32$ for $\lambda=1/2$. Its contrast goes to zero. This shows the difference between fixed and selectable windows on this sequence. It does not establish that the Euler response passes every fixed-window test on all sequences.

## 4 · What was checked

The [numerical report](ripples.txt) encloses the square-law mean with rational bounds from an integer square root. The displayed endpoints are rounded outward. It independently samples the local curvature, the action in the duration paper and its divergence term. It also checks the two-surface example, the finite mesh bound, interpolation beyond a binary cube and signs of the scaling exponent. The code tests examples. The limits and general error estimates are analytical.

The free parameter $N$ is a probe of a mathematical assumption. No instrument is assumed able to manufacture or resolve arbitrarily small structures in nature.
