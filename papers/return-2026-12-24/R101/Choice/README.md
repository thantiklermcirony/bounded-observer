# Two boundaries distinguish the order of operations

[R101](../README.md) · [One boundary](../Port/README.md) · [A working observer](../Engine/README.md) · [Lean](Choice.lean) · [Log](Lean-log.txt) · [Check](check.py) · [Results](results.txt)

## The physical question

We assumed that only one independent amplitude can pass a division in the ordered volume labels for the **density** operator. Does the same statement remain true when that density enters the **whole constraint**? There is a reason to ask twice. Volume and its conjugate phase do not commute. The order in which operators are applied can create an extra way to cross a boundary.

**Conditional result.** In the [one-channel family](../Port/README.md) impose a second requirement. The undensitized classical constraint is $D/V - V\rho_c y(\theta)=0$ with constant positive matter coefficient $D$. This is the stiff-fluid scaling $\rho=D/V^2$. Multiply by $V$ on the positive-volume chart. Require the quantum gravitational term in this choice of constraint to be the square of a real-velocity, symmetric first-order transport generator in the phase coordinate, with no extra phase potential. If it too has at most one crossing channel at two consecutive nonnegative cuts, then **$q=0$**. The converse holds. With a different quantum ordering the conclusion fails.

This is a selection among candidates, conditional on both the physical cut and the choice of transport law. Multiplication by volume is a choice of lapse before quantization. Rank need not be invariant under unrestricted changes of clock or basis.

## 1. One first-order generator

On $0<\theta<2\pi$ use $P=-i\partial_\theta$, and let $f=\sqrt y>0$. The classical momentum conjugate to $\theta$ is $V/\delta$. The symmetric derivative with speed $f$ is

$$
A=-i(f\partial_\theta+f'/2),\qquad
A^2=P y P+U,\qquad U=-y''/4+(y')^2/(16y).
$$

Integration by parts fixes the half derivative for the flat phase inner product. A real additive potential in $A$ would add a first-derivative phase term to its square. We exclude it. The complete dimensionless gravitational term is $A^2$, with prefactor $\delta^2\rho_c$. Fourier labels run over signed integers in a kinematic representation. We examine the positive bulk. A projection to a truncated ladder before squaring need not give the same matrix.

The choice has a precise meaning. The amplitude transported by $A$ satisfies a first-order continuity equation with local density and speed $f$. Changing coordinates by $d x/d\theta=-\sqrt B/(2f)$ and multiplying wave functions by $\sqrt{|d\theta/dx|}$ gives $A=-(\sqrt B/2)P_x$ on the whole real line. This change is unitary and supplies the self-adjoint realization, starting with compactly supported smooth functions in the open interval. The endpoints are infinitely far apart in $x$. Fourier waves are in the square's domain after this transformation. The construction selects a travelling branch later. It does not impose a hard wall on nonnegative Fourier indices.

## 2. Why a single amplitude survives twice only at zero tail

Let $y_r$ and $u_r$ be Fourier coefficients of $y$ and $U$ respectively. For $r\ge1$ we have $y_r=Yq^{r-1}$ with $Y=-(1-q^2)/4$. The matrix of the square is

```math
G_{nm}=n m\, y_{|n-m|}+u_{|n-m|}.
```

Suppose $q\ne0$. Then for real constants $a,b$ independent of $r$,

$$
u_r/y_r=7 r^2/32+b r+a,\qquad r\ge1 .
$$

**Proof.** Put $z=e^{i\theta}$ and $`L=z\,d/dz`$. As a rational function $y$ has simple poles at $q$ and $1/q$, a double zero at 1 and nonzero finite limits at zero and infinity. There are no other zeros, by writing $y$ proportional to $(z-1)^2/[(z-q)(1-qz)]$. Now $U=L^2y/4-(Ly)^2/(16y)$. At either simple pole the cubic pole of $(Ly)^2/y$ is half that of $L^2y$. At the double zero the quotient is regular. Hence $U-(7/32)L^2y$ is bounded at infinity and has at most double poles at the two original locations. On the annulus $|q|<|z|<1/|q|$ only the exterior pole contributes to positive Laurent coefficients of the remainder. Its simple and double fractions give an affine function of $r$ times $q^r$. Division gives the formula. This argument assumes the entire geometric family, not a fitted finite prefix.

Take rows $k,k-1$ and columns $k+1,k+2$ across a cut, in that order. Write $M_k$ for the determinant. Substitution gives the cancellation

$$
\boxed{M_{k+1}-M_k=\frac78(k+1)Y^2 q^2 .}
$$

Neither unknown coefficient remains. Two zero minors force $q=0$. For $q=0$ one has $U=(1-3\cos\theta)/32$, so the operator is tridiagonal, proving the converse. A tolerance $\epsilon$ on each determinant implies $7(k+1)Y^2q^2\le16\epsilon$. The factor $Y$ becomes small near either endpoint of the parameter range. There is no uniform bound on the tail from uncalibrated absolute errors.

At $k=2$ the predicted difference is $7/486$ for either sign of $q=1/3$ in magnitude. A coherent comparison of those matrix elements could test the condition in an implementation. These are constraint entries, not direct expansion observations. [Lean](Lean-log.txt) checks the determinant cancellation, implication, error bound, alternative ordering identity and a canonical scaling identity. [Numerical integration](results.txt) tests the Fourier reduction. The analytic pole argument is outside Lean.

## 3. A surviving rival

Order the same classical symbol as $P y P$ alone. This is a positive quadratic form with the positive self-adjoint realization given by form closure. Across a cut the factors $n,m$ simply rescale the two sides. Every geometric tail still has rank at most one. In particular both minors vanish at $q=1/3$. Neither classical positivity nor the two rank tests by themselves force the transport square. The selection question has moved to whether the first-order transport rule is required and whether this is the observable notion of a boundary.

## 4. Common clock, different physical reading

With $z=-\log\tan(\theta'/4)$, where $\tan(\theta'/2)=\sqrt B\tan(\theta/2)$ on the continuous increasing branch from 0 to $2\pi$, $y=\mathrm{sech}^2 z$. Choose $x=0$ at the maximum. On the expanding side $z>0$,

```math
\frac{dx}{dz}=\frac{1}{1-c\,\mathrm{sech}^2 z},\qquad
x(z)=z+\begin{cases}
h\arctan(h\tanh z)&c>0\\
0&c=0\\
-h\mathrm{atanh}(h\tanh z)&c<0
\end{cases},\quad h=\sqrt{|c/(1-c)|}.
```

For every $q$ the transformed constraint is $D-\gamma P_x^2=0$ with $\gamma=\rho_c\delta^2 B/4=6\pi G$. With positive classical volume $P_x=-2 f V/(\delta\sqrt B)<0$. Use the corresponding positive-frequency reduced quantization $`i\partial_x\psi=\sqrt{D/\gamma}\,\psi`$ and the ordinary matter inner product at fixed $x$. The physical solutions are generalized waves, not normalizable states on the whole clock line. The spatially homogeneous medium and the continuum clock sector are additional assumptions beyond the finite return law.

Classically the volume at this clock reading is $\sqrt{D/\rho_c}\cosh z$. At fixed $x$ define the reduced positive volume observable by the same spectral formula, so $`D/V^2=\rho_c\,\mathrm{sech}^2 z`$ for every positive matter eigenvalue. This is an explicit relational observable prescription, rather than the spectrum of the unrestricted kinematic derivative. The statement about density comparisons depends on it.

The different $q$ values give **identical internal evolution as functions of $x$**. Only an independent calibration of density or phase distinguishes them. The [autonomous reader](../Engine/README.md) uses that distinction. If every available clock measured only $x$, the three predictions at a specified density would not be operationally separable. For background on the related logarithmic change of variable see [Ashtekar, Corichi and Singh, Eq. 3.11](https://arxiv.org/pdf/0710.3565#page=13). Our matter and clock prescriptions differ.
