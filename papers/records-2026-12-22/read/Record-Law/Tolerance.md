[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Tolerance.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much of the gravitational law can a finite record resolve?

**21 December 2026 · Conditional estimates and counterexamples**  
[Guide](README.md) · [Numerical checks](../../collection/Record-Law/tolerance.py) · [Results](../../collection/Record-Law/tolerance.txt)

The two orders of a clock adjustment can agree within every available detector's tolerance while the gravitational response to momentum is very different at a particular load. There is a way to bound this ambiguity if an independent calibration limits spatial variation. The distinction is between a mixed response averaged over an extended region and the same response at its centre.

## 1. A restricted class where the conversion is explicit

Use three spatial rod coordinates $\phi_a=x^a$, initially constant clock field $T$, free rods $h_r=q^2/2+W$ and clock $h_0=q_0\sqrt{1+2W_0}$ on $q_0>0$. The clock's rate derivative with respect to its momentum is not needed. Its Hamiltonian has $\partial_{q_0}h_0=1$ at $W_0=0$, so there is no lapse conversion factor there. Take a flat test patch, $h_{ij}=\delta_{ij}$, and

```math
F=K(X)+2\gamma\mathrm{tr}\,Y,\qquad
Y=\mathrm{Ric}-\tfrac12R I,\quad X=\pi/\sqrt h,\quad \gamma>0.
```

Here $K$ is smooth and rotation invariant. Assume access to the local preparations below. Spatial flatness is chosen only for the test. On this patch $q_a=2\partial_iX^{ia}$ and $q_0=-K(X)-\sum_a(q_a^2+1)/2$. Thus the signs of the allowed energies matter. A constant in $K$ can place a bounded test range on the regular branch.

Work on symmetric matrices with the Frobenius inner product and corresponding operator norms. Define

```math
Q(X)=\mathrm{tr}(X^2)-(\mathrm{tr}\,X)^2/2,\qquad
C_I U=(\mathrm{tr}(U)I-U)/2,\quad
B(X)=2\gamma C_I K_X(X)+2X.
```

The reduced mixed response has $J^j=\partial_i B^{ij}$, since the gravitational flux is $2\gamma\partial_i(C_I K_X)^{ij}$ and the three material fluxes supply $2\partial_iX^{ij}$. For the integrated first rod momentum, with its translation window constant over the supports of the updates, the coefficient of the order difference is, up to a common sign,

```math
D[V]=\int V_j p^j\,d^3x,\qquad p^j=\partial_1 J^j,\qquad V=f\,dg-g\,df.
```

All profiles have compact support. Take the opposite commutator ordering to [Charge, section 6](Charge.md) to give this positive sign. All stated error bounds are unchanged by a sign reversal. This is a mixed derivative at zero duration. No exact finite-duration flow is inferred here.

## 2. Extract point values with a quantified error

Take a smooth cutoff $\chi_\rho$ supported within radius $\rho$, equal to one inside radius $\rho/2$. For component $j$ choose $f=\chi_\rho$, $g=(c+x^j)\chi_\rho$, $c>\rho$. Then $V=\chi_\rho^2 dx^j$. Write $`m_\rho=\int\chi_\rho^2\,d^3x\ge\pi\rho^3/6`$. Three such trials read one vector average. For pulse duration $s>0$ divide the three measured order differences by $s^2 m_\rho$ to obtain $\widehat p$.

Suppose the vector error of those differences is at most $\eta$, the norm of the neglected time terms at most $A_\rho s^3$, and $p$ is spatially Lipschitz with constant $L$ on the support. The triangle inequality gives
$$|p(0)|\le|\widehat p|+\frac{\eta+A_\rho s^3}{s^2 m_\rho}+L\rho =:\epsilon.$$
The constants must cover the preparations actually used. Shorter pulses amplify readout noise. Smaller patches reduce averaging bias but reduce the charge signal as well. The model has supplied no empirical values for $A_\rho,L$ or $\eta$. For example, in common dimensionless units with $\widehat p=0$, $\rho=0.1$, $s=0.01$, $m_\rho\ge\rho^3/2$, $\eta=10^{-12}$, $A_\rho=10^{-5}$ and $L=0.002$, the bound is $0.00042$.

## 3. Bound two derivatives using the same charge

Fix $X_0$. In the following let $\epsilon$ bound all the vector estimates at the centre. Use the six Frobenius-orthonormal directions $U$ consisting of three unit diagonal slots and three symmetric off-diagonal pairs divided by $\sqrt2$. Make three preparations per direction,
$$X=X_0+U f_i,\qquad
f_1=(x^1)^2/2,\quad f_i=x^1x^i\quad(i=2,3).$$
The first derivatives vanish at zero. Hence $p^j(0)=(B'(X_0)U)^{ij}$. The bound on each of three rows gives $`\|B'U\|_F\le\sqrt3\epsilon`$. Summing squared column norms gives $`\|B'\|_{\rm op}\le\sqrt{18}\epsilon`$. Since $2 C_I Q''=-2I$ as a map and $2C_I$ has eigenvalues $2,-1$ on trace and trace-free directions,

```math
\boxed{\|K''(X_0)-Q''/\gamma\|_{\rm op}\le\sqrt{18}\epsilon/\gamma.}
```

The conversion factor $1/\gamma$ from $`\|B'\|_{\rm op}`$ is attained by errors acting only on trace-free directions. The preliminary estimate by the sum of column norms can be conservative.

Now take $`X=X_0+U\,b\cdot x`$. At zero $p^j=b_1\sum_i b_i(B''[U,U])^{ij}$. First use $b=e_1$ and then $b=e_1+e_i$ for $i=2,3$. Subtract the first result from the others to recover rows 2 and 3. Row errors are at most $\epsilon,2\epsilon,2\epsilon$, so $`\|B''[U,U]\|_F\le3\epsilon`$. Repeat for each pair of basis matrices $U,V$ in directions $(U\pm V)/\sqrt2$. Polarization gives $`\|B''[U,V]\|_F\le3\epsilon`$ for all basis pairs. Cauchy–Schwarz on each coefficient vector yields

```math
\|K'''(X_0)\|_{\rm op}\le18\epsilon/\gamma.
```

If the Hessian estimate holds on a net of covering radius $r$ in a convex domain and an **independent uniform** third-derivative bound is $M$, add $Mr$ to obtain a uniform Hessian error $E$ there. The point tests by themselves do not supply $M$ between samples. Integrating along segments from a chosen isotropic centre controls the errors in $K_X$ and $K$ by $E d$ and $E d^2/2$ at distance $d$, after removing the constant and linear Taylor terms of $K-Q/\gamma$. Rotation invariance makes the linear term proportional to $`\mathrm{tr}\,X`$.

For comparison, recording just the local metric in rod coordinates gives a mixed variation $`-B'(X)^*\,\mathrm{sym}\nabla V`$ at the point, up to sign. This follows by integrating $\int V_j\partial_i B^{ij}$ once and varying $X$ at fixed spatial metric. The six independent Hessian profiles directly test $B'$, while a profile with $\nabla V=0$ sees no $B''$ in this class. The charge and metric tests have different sensitivity.

## 4. A fixed-size experiment for the first derivative without a spatial regularity bound

The integrated charge can recover a **difference of values of $B$**, even when no uniform Lipschitz bound on $p$ is known. Two integrations by parts give $`D[V]=\int B^{ij}\partial_1\partial_i V_j\,d^3x`$. Choose a unit direction $n$, write $u=n\cdot x$, and vary $X$ along $u$ only. Use a smooth transverse cutoff $\psi$ normalized by $`\int\psi^2\,d^2x_\perp=1`$. Let $v$ be the convolution of the tent $`(l-|u|)_+`$ with a nonnegative smooth unit-mass bump supported in $(-l/4,l/4)$. Its second derivative is three disjoint copies of the bump centred at $-l,0,l$ with weights $1,-2,1$.

Prepare $X=X_a$ over the two outer bumps and $X=X_b$ over the middle bump. Use smooth transitions only in the gaps. Assume a patch large enough to contain these preparations with a regular clock branch throughout. Increasing $l$ decreases the required momentum gradients on a fixed load path, but also increases the required extent of the preparation.

Take $V=v(u)\psi^2 dx^j$. This uses only differences of allowed trials. Choose a smooth compact $\theta=1$ on the support of $v$ and $c>\max|v|$. Put $f_\pm=\theta\psi(c\pm v)$, $g_\pm=f_\pm(c'+x^j)$ with $c'$ large enough on the support. Then $(V_+-V_-)/(4c)=V$. Integrating the transverse derivatives away gives exactly

```math
D_j(n)=-2n_1\sum_i n_i\,[B(X_b)-B(X_a)]^{ij}.
```

The shapes of the transitions drop out because the remaining weight is $v''$. Choose three orthonormal vectors with first coordinates $1/\sqrt3$, for example $(1/\sqrt3,\sqrt{2/3}\cos t,\sqrt{2/3}\sin t)$ for $t=0,2\pi/3,4\pi/3$. If the three-component vector $`(D_j(n))_j`$ has norm at most $\epsilon_B$ in each orientation, including all measurement and finite-duration errors after differencing and normalization, then

```math
\|B(X_b)-B(X_a)\|_F\le 3\epsilon_B/2,\qquad
\|\nabla_X(K-Q/\gamma)(X_b)-\nabla_X(K-Q/\gamma)(X_a)\|_F\le3\epsilon_B/(2\gamma).
```

If this holds from a fixed isotropic base to every point along a load segment of length $d$, integration controls the value error up to affine terms by $3d\epsilon_B/(2\gamma)$. A finite list of comparisons only controls the tested gradient differences. No estimate here takes $l$ to zero or controls the Hessian by dividing by an arbitrarily small load difference.

## 5. Failures when a calibration is missing

**Fixed spatial resolution.** Set $\gamma=1$ and

```math
K_\delta(X)=Q(X)-\delta\sqrt{(\mathrm{tr}\,X-12)^2+\delta^4},\qquad 0<\delta\le1.
```

At all $X$, $B=bI$ with $|b|\le2\delta$. Two integrations by parts give the uniform bound

```math
|D[V]|\le2\delta\,\|\partial_1\mathrm{div}\,V\|_1.
```

This holds on the flat test patch for arbitrary smooth preparations, even those with rapid spatial variation. Any family with bounded profile norm and a fixed nonzero absolute tolerance on $D$ can miss this perturbation. Yet at $X=4I$ the trace eigenvalue of $K_\delta''$ is $-1-3/\delta$ and the five trace-free eigenvalues are 2. The Hessian keeps its signature and every singular value stays at least one throughout the domain. The discrepancy from the specified kinetic Hessian is unbounded. Even fitting a new Einstein coefficient leaves operator error at least $2/\delta$. Indeed for target eigenvalues $(-t,2t)$, twice the signed trace error plus the trace-free error has magnitude $6/\delta$, at most three times the largest absolute error. The example evades the bound in section 3 by violating uniform spatial regularity of $p$. A sufficiently resolved point metric measurement can expose it.

**Only finitely many central states.** For measured central traces $a_j$, add $`-\lambda\prod_j(\mathrm{tr}\,X-a_j)^4`$ to $K$ with $\lambda>0$. Derivatives of orders zero through three of the change vanish at every tested state. The point coefficients above are identical there while the value elsewhere can differ without bound. This concerns point data. A nonzero-width average can sample intermediate traces.

**Unknown gravitational scale.** Put $`K=(Q+\delta(\mathrm{tr}\,X)^2/12)/\gamma`$ with $0<\delta\le0.1$, $0<\gamma\le1$. Then $`\|B'\|_{\rm op}=\delta`$ and $B''=0$. Its Hessian has trace eigenvalue $(-1+\delta/2)/\gamma$ and trace-free eigenvalue $2/\gamma$. The same signed-error argument gives distance at least $\delta/(3\gamma)$ to every Einstein coefficient. On the unit Frobenius ball centred at $4I$ even a fit allowing any affine shift of $K$ has uniform value error at least $\delta/(12\gamma)$, by second differences at the centre and the two unit endpoints in a worst eigenvector direction. Taking $\gamma=\delta^2$ sends that lower bound to infinity as the point defects vanish. The cost is large clock energy. A uniform energy ceiling or an independent lower bound on $\gamma$ changes the experiment.

All counterexamples have a regular clock branch for the stated local tests near $4I$. On the unit ball $Q\le-24+4\sqrt3+1$ and the positive trace correction in the last example is less than 1.6 before dividing by $\gamma$. The reference rod energy at the centre is at most $3/2+4$ in the linear preparations and $3/2$ in the quadratic ones. Shrink the patch if necessary. These examples concern initial responses in the specified separable family. They neither furnish global alternatives to general relativity nor bound arbitrary joint dependence on momentum and curvature.
