# A clock carried by dust fails under an arbitrarily small counterflow

[Overview](../README.md) · [Geometry](../../R92/Medium/README.md) · [Earlier neighborhood test](../../R92/Neighbour/README.md) · [Replay](check.py) · [Results](results.txt)

**A light-speed clock wave and exact pressureless fluid behavior conflict in this class.** Even touching light speed at a single interior density forces a pair of nonreal longitudinal speeds when the clock gradient tilts slightly relative to the matter. The failure survives every smooth correction of order four or higher in the spatial clock gradient. Section 5 gives one way out that keeps the homogeneous background and changes the linear waves.

## 1 · Hypotheses and the aligned test

Freeze the first derivatives in a local matter rest frame with signature $-+++$. Take three material labels $\chi$ with spacelike gradients of full rank. Use $B^{IJ}=\partial\chi^I\cdot\partial\chi^J$, $n=\sqrt{\det B}=b^3$, the future unit vector $U$ annihilating the labels, $y=U\cdot\partial\alpha$ and $P=\partial\alpha\cdot\partial\alpha+y^2$. Here $P$ is the **unscaled** spatial gradient squared. Consider a smooth first-derivative fluid action

$$
L=n f(y)-\tfrac12 G(n,y)P+P^2 H(n,y,P).
$$

The aligned constitutive law is imposed on an open set of $(n,y)$. For a fluid the aligned spatial pressure is $L-n L_n$, so zero pressure on that set gives the first term. This excludes strain dependence, additional fields, higher derivatives and constraints that forbid relative motion. Assume $y\ne0$ and

$$
K=n f''>0,\qquad W=n(y f'-f)>0,\qquad G>0,\qquad R=W-y^2G>0.
$$

Let $\mathcal Q(c,p)$ be the two-by-two longitudinal principal matrix for wave speed $c$ along unit $e$ and clock gradient $(y,p e)$, with signed $p$. On alignment

```math
\mathcal Q(c,0)=
\begin{pmatrix}R c^2&-Gy c\\-Gy c&Kc^2-G\end{pmatrix},
\qquad
\det\mathcal Q(c,0)=c^2(KR c^2-GW).
```

There is a double zero and a propagating pair. A causal aligned pair needs

```math
G\le G_*=\frac{KW}{W+y^2K}.
```

**Theorem.** Suppose equality holds at one density $n_0$ and the inequality holds for all nearby densities on both sides at the same $y$. Then every sufficiently small $0<|p|<|y|$ produces a nonreal longitudinal pair at $(n_0,y)$. In particular this holds for an aligned light-speed wave throughout an open set. No assumption of strong hyperbolicity at the double zero is needed.

## 2 · The double zero splits

Write $A=\partial_i\chi^I$ in rest axes. Perturb the gradients by $s(Au e,\pi)\otimes(-c,e)$ in field order $(\chi,\alpha)$, where $u,\pi$ are scalar amplitudes. This block decouples from transverse polarizations by rotations around $e$. Directly,

$$
N^2=(1+su)^2-s^2c^2u^2,\qquad n_s=nN,
\qquad y_s=\frac{(1+su)y+sc(pu-\pi)}{N},
$$

$$
P_s=(p+s\pi)^2-(y-sc\pi)^2+y_s^2.
$$

The second $s$ derivative of $L$ at zero is the quadratic form of $\mathcal Q$. The first term alone gives $c^2[Wu^2+K(pu-\pi)^2]$. For the remaining terms use $`P'_0=2p(\pi+yc u)`$ and

```math
\tfrac12 P''_0=(\pi+yc u)^2+p^2c^2u^2-2pc^2u\pi-2pyc u^2.
```

Resolve the small roots by $c=p\lambda$. For bounded $\lambda$,

```math
\begin{aligned}
\mathcal Q_{uu}&=p^2\left[R\lambda^2+2(G-nG_n)y\lambda-\frac{n^2G_{nn}}2\right]+O(p^4),\\
\mathcal Q_{u\pi}&=-p(Gy\lambda+nG_n)+O(p^3),\\
\mathcal Q_{\pi\pi}&=-G+O(p^2).
\end{aligned}
```

The $P^2H$ term first enters at the respective remainder orders. Completing the square gives

$$
p^{-2}\det\mathcal Q(p\lambda,p)=
-G\left[W\left(\lambda+\frac{Gy}{W}\right)^2+\Delta\right]+O(p^2),
\qquad
\Delta=\frac{n^2G_n^2}{G}-\frac{n^2G_{nn}}2-\frac{G^2y^2}{W}.
$$

Whenever $\Delta>0$ the limiting polynomial has two simple nonreal roots. Its coefficients extend smoothly in $p^2$. Continuation of simple roots gives

$$
\boxed{\displaystyle c_\pm=p\left[-\frac{Gy}{W}\ \pm i\sqrt{\frac{\Delta}{W}}\right]+O(p^3).}
$$

At fixed $y$, $`G_*`$ is linear in $n$. At an interior contact from below, $nG_n=G$ and $G_{nn}\le0$. Hence $\Delta\ge GR/W>0$, proving the theorem. More generally even a strictly subluminal $G=n g(y)>0$ has $\Delta=GR/W$. Reducing the speed while retaining this density scaling leaves the instability.

The unstable eigenvector has $u\ne0$ and changes the density. At wave number $q$ the growth rate is $`|q|\,|\mathrm{Im}\,c|`$. This unbounded high-frequency growth is a failure of the frozen continuum equations. A microscopic cutoff or constraints relating tilt to other fields would require a separate model. Constant gradients are themselves homogeneous solutions of the shift-symmetric flat-space equations without gravity.

## 3 · The quadratic clock fails at every timelike tilt

Take $f=I y^2/2$ with $I>0$, $G=nI/3$, $H=0$. Scale the phase amplitude by $y$, divide the form by $n I y^2$ and write $r=p/y$. The exact matrix becomes

```math
\begin{pmatrix}
(1+5r^2)c^2/6 & -(2rc^2+c+r)/3\\
-(2rc^2+c+r)/3 & c^2-1/3
\end{pmatrix}.
```

Eighteen times its determinant is

$$
D=(1+5r^2)c^2(3c^2-1)-2(2rc^2+c+r)^2
=(3+7r^2)c^4-8rc^3-(3+13r^2)c^2-4rc-2r^2 .
$$

For $`0<r<1`$ the coefficients have one sign change and $D(1)=-12r-8r^2<0$. The unique positive root exceeds one. The first expression gives $D<0$ on $[-1/2,0]$. In descending powers of $x$, $D(-x-1/2)$ has coefficients

$$
3+7r^2,\quad 6+8r+14r^2,\quad
(3+24r-5r^2)/2,\quad
(-3+20r-19r^2)/2,\quad
(-9+48r-77r^2)/16.
$$

The first three are positive and the last is negative. Again there is one sign change, giving precisely one negative speed. The two remaining roots are nonreal. Reversing $r$ reverses the speeds. At $r=0.1$ they are about $1.20239$, $-0.81084$ and $-0.06548\pm0.04893i$. The kinetic matrix stays positive. Testing that matrix alone would have missed both failures.

## 4 · Two boundaries of the result

**Exceptional clock kinetics.** On an open light-speed branch let $k=f''$, $w=y f'-f$, $`g=G_*/n`$. At $c=1$ the aligned null polarization is $(u,\pi)=(yk/w,1)$. Evaluating the linear term in $p$ of its quadratic form divided by $n$ gives

$$
2[-k u+(1+yu)g']
=\frac{2(f'''-3y k^2/w)}{1+y^2k/w}.
$$

Unless this vanishes, one sign of tilt gives a negative null value. The kinetic matrix stays positive at small tilt, so a speed above one follows by continuity. Vanishing throughout a $y$ interval requires $k=Cw^3$ since $w'=yk$, giving $w^{-2}=a-Cy^2$. Equivalently $f=\ell y-m\sqrt{1-\tau y^2}$ for positive $m,\tau$ on the allowed interval. Even the completion $\ell n y-m n\sqrt{1+\tau(P-y^2)}$, which has the specified $`G_*`$, still has the slow instability of §2.

**Strict margin and different density scaling.** Let $G$ be a positive constant strictly below $`G_*`$ locally and $H=0$. Then $\Delta<0$. At $c=0$ in any propagation direction the spatial form is exactly $-G\pi^2$ because $n_s$ is affine, $U_s$ stays fixed and $y_s=y$. The kinetic and both light-speed matrices remain positive for small tilt by continuity, uniformly in direction. Contracting with any complex polarization and its conjugate gives a real upward quadratic with nonpositive constant and strictly positive values at $\pm1$. All characteristic speeds are real and subluminal. Degenerate zero speeds persist, so this argument gives no strong hyperbolicity guarantee.

## 5 · A local escape with shear

An elastic material can preserve pressureless homogeneous expansion while supporting a nonzero longitudinal restoring force. The following example retains the quadratic proper-time clock, changes its spatial coefficient, and supplies additional waves. It belongs outside the fluid class of §1.

Set $S=\mathrm{dev}(B/b^2)$, $w=B^{-1/2}(\partial\chi\cdot\partial\alpha)$, with $w^\top w=P$. Here $w$ denotes a vector. Take $f=Iy^2/2$ and

```math
\begin{aligned}
L_{\rm el}={}&n I\left[
\frac{y^2}{2}-\frac{P}{10}-\frac{3y^2}{64}\mathrm{tr}\,S^2
+\frac{3}{40}w^\top S w-\frac{3y^2}{512}\mathrm{tr}\,S^3\right]\\
&+M n I y^2\left(P/y^2+\mathrm{tr}\,S^2\right)^2 .
\end{aligned}
```

For sufficiently large fixed $M>0$, around each aligned isotropic state with $y\ne0$ there is a neighborhood with real, diagonalizable and causal frozen characteristics in every direction. Here is the local existence proof.

* At $w=S=0$ the longitudinal matrix of §1 has $G=nI/5$, $R=3nI y^2/10$, with $n I y^2/4$ subtracted from its upper left element. The transverse form per polarization is $R c^2-3nI y^2/16$. The squared speeds are $1,1/6,5/8,5/8$. Kinetic and negative spatial matrices are strictly positive. The null matrix at $c=1$ has a single kernel line $(u,\pi)=(4/y,1)$ along $e$.
* In material axes aligned with the rest axes by polar decomposition, rotational symmetry permits only $w_e$ and $S_{ee}$ at first order in the null form at that kernel. Before the two cubic terms their coefficients divided by $nI$ are $-8/y$ and $-3$. For the strain coefficient, insert $B/b^2=\mathrm{diag}(1+\sigma,1-\sigma/2,1-\sigma/2)+O(\sigma^2)$ along $e$. Under the null wave the axial eigenvalue of $S$ becomes $`\tfrac23[(1+\sigma)(1+2su)-(1-\sigma/2)]\,(1+2su)^{-1/3}+O(\sigma^2)`$. Differentiating twice yields the stated strain coefficient. The tilt coefficient follows from §2 with $c=1$.
* The first wave derivatives at the kernel are $w'=5e$ and $S'=(8/y)\mathrm{dev}(ee^\top)$. The cubic terms contribute $+8/y$ and $+3$ in total, canceling both coefficients. Changes in $n,y$ preserve the aligned null identity throughout an open set.
* Write $x=(w/y,S)$ with squared norm $`P/y^2+\mathrm{tr}\, S^2`$. At the kernel the last term adds, to quadratic order in $x$, the positive expression $M n I y^2[4|x|^2|x'|^2+8(x\cdot x')^2]$, where $x'$ is the nonzero wave derivative at alignment. The orthogonal block of the null matrix is strictly positive. Eliminating that block subtracts a quadratic correction independent of $M$ to this order because the quartic contributes no linear mixing. Every other quadratic coefficient is bounded locally, uniformly in $e$ by compactness. Choose $M$ to dominate those bounds, then shrink the neighborhood to control higher orders. This proves nonnegativity at $c=1$ and reversal of $e$ gives $c=-1$.
* Strict kinetic and negative spatial signs persist. The symmetric linearization and null criterion in the [previous neighborhood test](../../R92/Neighbour/README.md) give the claim.

All added strain and gradient terms vanish with their first variations on homogeneous isotropic comoving data for every $n,y$. The homogeneous phase momentum remains $nIy$. This example trades the dust perturbation spectrum for shear and altered clustering. A causal local principal symbol does not establish realistic growth of structure, global evolution, quantization or uniqueness.

## Replay

Run `python -B check.py` in this folder with NumPy installed. Exact rational Taylor jets check the slow coefficients, the quadratic example and the two first-order shear cancellations. Numerical roots illustrate the instability even with large, opposite quartic coefficients. The neighborhood proof is analytic and supplies no numerical radius.
