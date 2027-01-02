# When the pulse metric is also a propagation metric

**R578 · An exact front and a finite test in periodic unitary networks**  
[Matrix and site calculations](front.py) · [Output](front.txt)

A pulse acts on internal states. A position detector counts arrivals. Why should the two yield the same geometry? We give one sufficient condition with a finite test. It constrains an entire band of dynamics by comparisons after $m$ and $2m$ ticks. Under that condition a covariance extracted from displacements fixes both the squared pulse response and the fastest front outside which arrival probabilities decay exponentially. The test permits hidden states if they are invisible to the specified launches. A separate example shows how badly the geometry can otherwise be misread.

For the R576 walk the answer is especially simple. A launch moves to a corner with nonzero probability even though that corner lies outside the asymptotic round front. This distinction is essential for deciding what a finite observer sees.

## 1. A finite test from translations

Use a homogeneous unitary walk $W$ with finite internal space and finite integer translations in $d\ge2$ coordinates. The coordinates label cycles or translations. No lengths are supplied. Write the matrix symbol as a finite Fourier sum in $e^{ik\cdot r}$. Work on the covering lattice, or on a periodic cell with a continuum of boundary characters. A finite position experiment gives the same result when the relevant paths cannot wrap. The large-time claim requires a cover or a sequence of growing rooms.

Fix $m\ge1$, put $T(k)=W(k)^m$ and $B=(T+T^\dagger)/2$. Write $`[F]_r`$ for a Fourier coefficient. The proposed real scalar comparison is

```math
 D(k)=s\,\mathbb E\cos((k-k_0)\cdot R),\qquad s=\pm1 ,
```

where $R$ has a proposed finite probability distribution on integer displacements, symmetric under reversal and with positive definite second moment. It is immaterial if one starts with a nonsymmetric distribution and symmetrizes. The comparison weights are inputs or fitted parameters to be checked. They need not be the probabilities of measuring the actual walk after $m$ ticks.

For a unit internal launch $g$ at the origin form

```math
 \Delta_g=\frac{1+\mathrm{Re}\,\langle g,[W^{2m}]_0 g\rangle}{2}
 -2\mathrm{Re}\,\sum_r\overline{[D]_r}\langle g,[W^m]_r g\rangle
 +\sum_r|[D]_r|^2 .
```

Only finitely many amplitudes occur. They use interference against an unchanged launch at the indicated translated site. The required controls include a relative phase, coherent translation of a reference and a full-site detector. Counting occupations alone need not suffice.

**Certificate.** Exactly

```math
 \Delta_g=\int\|(B(k)-D(k)I)g\|^2\,dk\ge0
```

with normalized Haar measure. Indeed $`B^2=(I+\mathrm{Re}\,T^2)/2`$ and the integrated cross term is the real part of the coefficient pairing. Continuity implies that a zero certifies $B(k)g=D(k)g$ everywhere. Any positive mixture of launches with zero mean defect certifies each member. A full-rank mixture certifies the whole internal space. An exact comparison on the cover requires no assumed common bandwidth beyond the stated finite range of each candidate. Aliasing on one fixed finite torus is a real limitation.

Since $T$ commutes with $B$, zero defect gives

```math
 T^{j+1}g=2D\,T^jg-T^{j-1}g \qquad (j\ge1).
```

The entire complex amplitude of the first block $Tg$ stays a separate input. This mechanism is related to the compressed echo test in R576. Here the comparison concerns the whole spatial wave from a launch and the same comparison supplies a pulse calibration.

**Small nonzero defect.** Starting with the actual $g,Tg$, use the displayed recurrence as a predictor even if the test misses zero. The norm of its error after $j$ blocks, summed in squares over all sites and then square-rooted, is at most

$$
 j(j-1)\sqrt{\Delta_g}.
$$

The forcing at index $h$ is $2T^h(B-DI)g$. Its norm on the torus is $2\sqrt{\Delta_g}$. The response after another $u$ steps is multiplied by a second-kind Chebyshev polynomial of degree $u$, of magnitude at most $u+1$ on $[-1,1]$ by the sine quotient or its finite exponential sum. Summing gives the bound. Finite error therefore gives a finite prediction window. It does not certify the asymptotic front at arbitrary times.

## 2. How it supplies gain without a mode count

Let $P$ project onto the eigenvalue-one space of $S_0=s T(k_0)$. For an input direction $u$ set $S(t)=s T(k_0+t u)$ and

$$
 X(u)=-i S_0^\dagger S'(0),\qquad L(u)=P X(u)P/m
$$

on the range of $P$. These are Hermitian. $L$ gives the first phase slopes in this contact divided by the number of ticks. For any launch $z$ with zero defect,

$$
 Pz=z,\qquad
 L(u)^2z=q(u,u)z,\qquad q(u,v)=\mathbb E[(u\cdot R)(v\cdot R)]/m^2.
$$

**Proof.** At the centre $`\mathrm{Re}\,S_0 z=z`$ gives $S_0 z=z$ by unitarity. Differentiate $(S+S^\dagger)z=2sD z$ at the centre. The right derivative vanishes. The left derivative is $i(S_0-I)X(u)z$, hence $X(u)z$ belongs to the same contact. Finally multiply

$$
 (S-I)^\dagger(S-I)z=2(1-sD)z
$$

by $P$ on the left. At second order in $t$ the left coefficient is $P S'(0)^\dagger S'(0)z=P X(u)^2 z$. The right coefficient is $\mathbb E[(u\cdot R)^2]z$. This proves the identities.

For a full-rank ensemble this yields the complete equal-speed condition and the common gain required by R577. A full-rank ensemble is stronger than needed for a dimension test.

**Only one launch and its first responses.** Test $g$ and the normalized nonzero $L(e_j)g$ for a basis of the accessible directions, with the same $D$ in every test. Then the squared identity holds on their linear span. For a $q$-orthonormal triple write $A,B,C$ for the three generators and measure

```math
 T_g=\mathrm{Im}\,\langle Cg,ABg\rangle,\qquad
 Q(x)=\mathrm{Im}\,\langle CXg,ABXg\rangle,\quad X=L(x).
```

If an additional orthogonal unit input $x$ exists, **$Q(x)=-T_g$**. Polarization gives $CXg=-XCg$, $BXg=-XBg$ and $AXBg=-XABg$. Thus the two vectors compared in $Q$ are $-XCg$ and $XABg$. Transfer both copies of $X$ to the first vector and use $X^2 Cg=Cg$. In particular, if $T_g\ne0$ and every unit preparation preserves its strict sign, there are exactly three independent inputs. This replaces a global gain or mode-count hypothesis by spatial comparisons on selected launches. It does not replace the need to access all candidate directions and prepare the first responses.

## 3. Exact rate of an arrival record

Let $Y_n$ be position after $n$ ticks from a localized unit launch with $\Delta_g=0$, without observing intermediate positions. Then

```math
 \boxed{\quad
 \Lambda(\lambda)=\lim_{n\to\infty}\frac1n\log\mathbb E_g e^{\lambda\cdot Y_n}
 =\frac2m\mathrm{arcosh}\,\mathbb E\cosh(\lambda\cdot R/2).
 \quad}
```

The outer front has support function $\sqrt{q(u,u)}$ in every direction $u$. For a covector $u$ this is the positive first-order slope of $\Lambda(tu)$ at $t=0$. In particular speeds exceeding it in the measured direction have exponentially small probabilities. No smaller value has that property. In coordinates the corresponding velocity ellipsoid is $v^\top q^{-1}v\le1$ where $q$ is the matrix of the form. This is an outer exponential threshold. It need not describe every velocity strictly inside it, or the set of all nonzero amplitudes after a finite time.

### Proof of the complex maximum

A tilt $\lambda$ replaces $k$ by $k-i\lambda/2$ in Parseval's identity for the squared amplitude. Throughout this continuation use the Laurent inverse of $T$, equal to the adjoint on the real torus. The polynomial recurrence continues identically. Put $H=\mathbb E\cosh(\lambda\cdot R/2)$ and $`h=\mathrm{arcosh}\,H`$. The complex values of $D$ lie in the filled ellipse with semiaxes $\cosh h,\sinh h$.

Indeed $\cos(x-iy)$ belongs to the ellipse with semiaxes $\cosh y,|\sinh y|$. Its support in plane direction $(\cos\theta,\sin\theta)$ is bounded by

$$
 F_\theta(\cosh y),\qquad F_\theta(r)=\sqrt{r^2-\sin^2\theta}.
$$

The function is concave on $r\ge1$, since its interior second derivative is $-\sin^2\theta/(r^2-\sin^2\theta)^{3/2}$. Averaging over $R$ bounds the support by $F_\theta(H)$ for every $\theta$. The overall sign just reflects the ellipse. At $k=k_0$ the real endpoint $sH$ is attained.

The two roots of $z+z^{-1}=2D$ therefore have modulus at most $e^h$. In fact a root $z=e^{r+i\theta}$ maps to the ellipse of parameter $|r|$, and these ellipses are nested. For any fixed tilt put $`K=\sup_k\|T(k-i\lambda/2)\|`$. The recurrence and the geometric sum for the second-kind polynomials give

$$
 \mathbb E_g e^{\lambda\cdot Y_{mj}}\le
 j^2(1+K)^2 e^{2jh}\qquad(j\ge1).
$$

This supplies a finite tail bound by multiplying by $e^{-\lambda\cdot y}$ for the event $\lambda\cdot Y_{mj}\ge\lambda\cdot y$.

### Why the upper exponent is attained

At nonzero tilt the two roots at $k_0$ are distinct with larger modulus $e^h>1$. Near this point write $T^j g=z_+^j v_++z_-^j v_-$ using the two initial vectors $g,Tg$ and local roots ordered by modulus. If $v_+$ were zero throughout an open neighbourhood, $Tg$ would be collinear with $g$ there. Fourier uniqueness would imply collinearity on the whole real torus, with scalar Laurent polynomial of modulus one. Such a polynomial is a monomial. Indeed for a generic ordering of its finite support the largest minus smallest frequency occurs just once in its modulus squared, contradicting constancy if those frequencies differ. But the real part of a monomial has displacement second moment of rank at most one, excluded by positive definiteness and $d\ge2$.

Thus arbitrarily close to the maximizer a positive-measure patch has $|z_+|>e^{h-\epsilon}$ and $`\|v_+\|`$ bounded away from zero. Its smaller-root contribution decays uniformly on a sufficiently small closed patch. Integrating there gives the matching lower exponent. The zero tilt is trivial. A remainder of fewer than $m$ ticks changes the tilted norm by at most fixed upper and lower factors since the tilted Laurent unitary and its inverse are bounded at a fixed tilt. This proves the limit.

### Exact half-space tails

For any nonzero $u$, let $f(t)=\Lambda(tu)$, $c=\sqrt{q(u,u)}$ and $C=\max_R|u\cdot R|/m$. Then for $`c<v<C`$,

$$
 \lim_{n\to\infty}\frac1n\log\Pr_g(u\cdot Y_n\ge nv)
 =-\sup_{t>0}(tv-f(t)).
$$

The upper bound is exponential Markov. For the lower bound, $f$ is convex by Hölder on each finite expectation and is analytic for $t>0$. Its slope runs continuously from $c$ to $C$, by expansion at zero and the largest exponential at infinity. Under the probability reweighted by $e^{t u\cdot Y_n}$ and normalized, $u\cdot Y_n/n$ concentrates exponentially about $f'(t)$. Apply exponential Markov on either side with small additional exponents $\pm h$ and use differentiability of $f$. Choose $f'(t)$ just above $v$, undo the weighting on a small interval around that slope and shrink the interval and slope to $v$. This yields the stated lower bound. The same argument with $t$ tending to zero shows that a threshold below $c$ cannot have exponential decay, including when $C=c$.

For context see [Cedzich, Joye, Werner and Werner, section 5.4](https://doi.org/10.1007/s00023-025-01598-4) on exponential upper tails and the product-of-cosines example, and [Ahlbrecht and colleagues](https://arxiv.org/abs/1009.2019) on asymptotic group velocities. The support-function proof here gives an analytic maximization in the setting of equations (5.20)–(5.21) of the first paper, whose figure uses numerical maximization, and handles a general scalar recurrence with a visible launch. No priority claim is made.

## 4. The R576 waves, with and without rest mass

Use the full spatial walk of R576, including its branch. On each momentum

```math
 U(k)=\begin{pmatrix}0&W_+\\W_-&0\end{pmatrix},\quad
 W_+=e^{ixX}e^{iyY}e^{izZ},\qquad W_-=e^{izZ}e^{iyY}e^{ixX}
```

where $X,Y,Z$ are the Pauli matrices. Its multiplication rule gives

$$
 \mathrm{Re}(U^2)=\prod_j\cos(2k_j)I .
$$

For the selected local rest coupling $W=aU+i b M$, assume $`0<a\le1`$, $a^2+b^2=1$, $M=M^\dagger$ and unitarity as in R576 Mass. Then $`\mathrm{Re}\,W=a\mathrm{Re}\, U`$, so

```math
 \mathrm{Re}(W^2)=2(\mathrm{Re}\,W)^2-I
   =\big(a^2\prod_j\cos(2k_j)-b^2\big)I .
```

This spatial identity holds even when the rest coupling is staggered, since its derivation is an operator identity. For applying the homogeneous theorem to such a coupling one can explicitly double the system. At $b\ne0$, $M$ is an involution with $MUM=U^\dagger$. The homogeneous pair with diagonal entries $aU,aU^\dagger$ and both off-diagonal entries $ibI$ becomes, by conjugation with $\mathrm{diag}(I,M)$ and a fixed branch Hadamard, the direct sum $aU\pm ibM$. The conjugations are site-local and preserve total position probabilities. Every localized input to the original system therefore corresponds to a localized input to the doubled system.

Use $m=2$, $s=-1$, $k_0=(\pi/2,0,0)$, and $R$ equal to zero with probability $b^2$ and a uniform triple of signs times two with total probability $a^2$. Then

$$
 q=a^2 I_3,\qquad
 \Lambda(\lambda)=\mathrm{arcosh}
 \left(b^2+a^2\prod_{j=1}^3\cosh\lambda_j\right).
$$

Thus the radius of the fastest exponential front is exactly $a$ in lattice units. At zero mass this equals the Pauli metric at the origin. With nonzero mass the original low-frequency node is gapped. The saturated speed now comes from different states at phase $\pm\pi/2$ for the single step. In the doubled description $W^2=-I$ at $k_0$. Treating a gapped dispersion at the origin alone as the complete dynamics would miss the fastest front. Equality of limiting speeds for all matter at fixed microscopic spacing does not follow. The finite-mass parameter $a$ remains supplied.

**Radial probability.** For $`a<v<\sqrt3`$, the exact exponent of $\Pr(|Y_n|\ge nv)$ is

```math
 I_a(v)=\sup_{t>0}\left\{tv-
 \mathrm{arcosh}\left[b^2+a^2\cosh^3(t/\sqrt3)\right]\right\}.
```

At fixed $|\lambda|$ the product of coshes is largest at equal coordinate moduli because $\log\cosh\sqrt{x}$ is concave for $x\ge0$. Its slope is proportional to $\tanh r/r$, decreasing because $\sinh r\cosh r\ge r$. A diagonal half-space gives the lower probability bound. For the upper one use a finite angular net. A displacement of length at least $nv$ projects to at least $nv(1-\epsilon)$ on some net ray. The finite sum does not change an upper exponential rate. Take $\epsilon$ to zero. This calculation uses the Euclidean norm picked by the covariance in these lattice coordinates.

| Travel amplitude | Outer radius | Exponent at speed 1.1 | Exponent at speed $\sqrt3$ |
|---:|---:|---:|---:|
| 1.0 | 1.0 | 0.052491156 | 1.386294361 |
| 0.8 | 0.8 | 0.272558880 | 1.832581464 |
| 0.3 | 0.3 | 1.503221269 | 3.794239970 |

An exponent $I$ means probability $\exp(-n I+o(n))$. No finite-time prefactor is inferred from this notation. The unit-travel value at 1.1 is half the exponent from applying the cosines example in the cited article directly, because here the Fourier angle doubles and the phase halves per tick.

**The strict propagation set is different.** At speed $\sqrt3$ each corner can be reached only by repeating its corresponding mark. The coefficient $U_r$ of that mark has off-diagonal blocks $P_i^X P_j^Y P_k^Z$ and its adjoint, for three Pauli projections with signs $i,j,k$. The rank-one product has singular value $1/2$. Hence $U_r^\dagger U_r$ is a projection times $1/4$, and $U_r$ is Hermitian. Summing over the eight corners gives the exact probability

```math
 \Pr(|Y_n|=\sqrt3\,n)=4^{1-n}a^{2n}.
```

Indeed the squared norm of $U_r^n$ on each launch is $4^{1-n}$ times that of $U_r$ and $\sum_r U_r^\dagger U_r=I$. These amplitudes are small, not absent. The convex hull of the full reachable displacements over all launches is the cube. The ball is the outer front for exponential suppression. The maximum number of independent trials an observer can afford matters. A subexponential number cannot overcome a fixed positive exponent by repetition. With $\exp(nh+o(n))$ independent trials the probability of at least one arrival tends to one when $h>I_a(v)$ and to zero when $`h<I_a(v)`$, by the independent no-arrival probability.

## 5. A failure even when the low-frequency ruler looks right

Drop the scalar spatial test and keep the ordinary three-site measurements. On the plus and minus branch subspaces use

$$
 V(k)=U(k)\left(P_+\otimes I+e^{4iy}P_-\otimes I\right),
 \qquad P_\pm=|\pm\rangle\langle\pm|.
$$

This finite-range unitary preserves the entire plus launch, including the Bell pilot, at the first step for every twist. At every $y$ a multiple of $\pi/2$ it agrees as a full symbol with $U$. Its slow plus space at the origin has the identical Pauli tangent because the extra derivative annihilates every plus input. Yet along $k=(0,y,0)$ the minus block is $-e^{4iy}e^{iyY}$ with phase slopes $3$ and $5$, whereas the reference front radius is one.

At a generic nearby point the fast band is visible even to a plus Bell launch. To see this, for $z=0$ the off-diagonal block mixing the two branches in the plus/minus basis is a nonzero scalar times $Z$ when $\sin x\sin y\ne0$. Thus no eigenvector can be purely minus. A plus Bell pilot has positive weight on every velocity eigenvector with nonzero plus projection. Take $y=0.31$ where the four eigenvalues at $x=z=0$ are simple. By continuity, an open patch close to this point has speed larger than four and nonzero pilot weight. By the group-velocity limit for homogeneous walks, such a patch contributes to the limiting ballistic distribution. The [numerical example](front.txt) also checks a nearby off-axis point. Thus matching the ruler and a finite set of twist readings need not even bound visible speeds.

## 6. A restriction on longer paths without a range ceiling

Suppose the competing walk has the calibrated plus launch at every twist and an unchanged record as in R577 Range. Write the plus/minus spin symbol as

```math
 V=\begin{pmatrix}A&BD_*\\-B&-AD_*\end{pmatrix},
 \quad A=(W_++W_-)/2,\quad B=(W_--W_+)/2,\qquad D_*(k)\in U(2).
```

Here $`D_*`$ may depend on every momentum. It is an unknown matrix and is separate from the proposed scalar $D$ in the spatial test. Write $A=\alpha I+i u\cdot\sigma$, $B=\beta I+i v\cdot\sigma$ with real coefficients. Assume just the **Bell plus launch** passes the zero-defect test of section 1 for $m=2$, $D=\prod_j\cos 2k_j$. Then $`D_*=I`$ on every coordinate plane $k_j=0\bmod\pi$, regardless of the displacement range of this completion.

Indeed the two independent record components imply that $`\mathrm{Re}\, V^2`$ agrees with $`\mathrm{Re}\, U^2`$ on the whole plus spin space. Equating the upper-left blocks gives

```math
 \mathrm{Re}(BD_* B)=\mathrm{Re}(B^2).
```

On a coordinate plane $\beta=-\sin x\sin y\sin z=0$. Generically there $v\ne0$, so $B^\dagger=-B$ is invertible. Removing the two factors gives $`\mathrm{Re}\, D_*=I`$, and unitarity implies $`D_*=I`$. Continuity supplies the remaining points. In particular, any hidden factor depending on only one or two coordinates in this model is eliminated **globally**.

There is an additional interior condition. For $`H=\mathrm{Re}\,V`$ the upper diagonal block is $\alpha I$, the lower is $`-\mathrm{Re}(AD_*)`$ and the off-diagonal is $`J=(BD_*-B^\dagger)/2`$. The action of $H^2$ on the plus sector is fixed by the same spatial test. Its upper block gives $JJ^\dagger=|v|^2 I$ by comparison with $`D_*=I`$. Its lower-left block gives $`(\alpha I-\mathrm{Re}(AD_*))J^\dagger=0`$. Thus $`\mathrm{Re}(AD_*)=\alpha I`$ wherever $v\ne0$, and everywhere by continuity. The [finite-range proof](Rigid.md) settles the full three-coordinate question. The [error analysis](Stable.md) explains why a stronger experiment is needed at finite precision.

## 7. What remains

Three distinctions are necessary.

* Coordinates of $R$ must correspond to actual spatial displacements for the detector in question. A three-site ring with two hidden marks is not itself a three-dimensional network.
* The measured scalar recurrence is a restrictive condition. It can hold on selected launches while a wholly dark direct summand propagates faster. In an interacting or spatially inhomogeneous system the Fourier reduction, common translation reference and probability model require separate justification.
* A large periodic network before wraparound, an infinite cover and a single fixed finite room at arbitrarily late time are different experiments. The asymptotic exponent describes the first two only.

[The script](front.py) checks the product and massive symbols, the ellipse bound on unrelated supports, the fourth-direction sign change and the faster-band example. It also advances the staggered system directly on a period-24 lattice for ten ticks, including all 240 individual corner probabilities over three launch cases. Use Python 3 with NumPy and assertions enabled. The proofs here are written arguments. No physical run, hardware test or formal verification is claimed.
