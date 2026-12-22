[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Gravity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which clock drives a wave? Ask the geometry

[Chapter guide](README.md) · [Earlier clock model](../Return-Law/ClockCost.md) · [Calculations](../../collection/Local-Record/gravity.py) · [Output](../../collection/Local-Record/gravity.txt)

Two laws can give exactly the same geometry and every first-order wave response on one background. The previous test read a hidden scalar field directly. **Two ordinary elapsed times suffice** for the same comparison in this model. A launch site and a quiet site each time the growth of the same geometric area. In one law the ratio of durations is 1.105293. In the other it is about 1.087809. A proven separation tolerates an absolute error of 0.006 in the ratio.

A second question is how many independent clock variables the data require. Sections 3–7 show how to place a lower bound on this number using local measurements in the classical model. Recovering a dimension from a measured response requires more assumptions than simply observing an agreement with a travelling wave.

## 1. Two elapsed times on one solution

Use [ClockCost §5](../Return-Law/ClockCost.md) with gravitational normalization $K=1$, a single canonical scalar clock $\chi$, no handed term and $s=\log t$ where $t=R$ is area. The material matrix is $M_0((1-b)s+b\chi)$, $0\le b\le1$, with the same calibrated two-field loop $M_0$ as there. Area controls the law at $b=0$ and the scalar controls it at $b=1$. Every member has the same passive solution $\chi=s$ and the same entire linear wave equation on that solution.

On the longitudinal circle of length 6 start at $t=1$ with $\chi=0,\chi_t=1$, constant carrier values and zero spatial gradients. Launch the velocity $e_1$ in the two carrier fields on $|x|\le0.8$, tapered smoothly to zero for $|x|\ge1$ in the periodic chart. Thus the longitudinal momentum is zero and the initial logarithmic lapse $\sigma$ is constant, its value arbitrary. The gravitational rate constraint is imposed including the launch energy. The reference site is $x=3$. Follow $x=0$ and $x=3$ up to $h=1/2$ in log area. Their domains of dependence remain in their respective homogeneous plateaux since $e^h-1<0.65$. The base coordinates have unit characteristic speed. Both constant-position curves are geodesics there since $\sigma_x=0$. The plateau solution also suffices locally on each causal diamond. The comparison assumes that records can later be brought together.

In each plateau put $z(s)=\sigma(s)-\sigma(0)$. At the quiet site $z=0$ exactly. At the launch site the conserved carrier momentum is $e_1$. Use primes for log-area differentiation along the solution and for ordinary differentiation of single-argument functions. From the clock equation and the gravitational constraint,

```math
 \begin{aligned}
 \xi_b&=(1-b)s+b\chi_b,\qquad \nu=2/\sqrt5,\\
 g(\xi)&=e_1^T M_0(\xi)^{-1}e_1
       =1+(1-\cos(\nu\xi))/\nu^2+\sin(\nu\xi)/\nu,\\
 \chi_b''&=-b e^s g'(\xi_b)/2,\qquad
 4z_b'=(\chi_b')^2+e^s g(\xi_b)-1,\\
 \xi_b''&=-b^2 e^s g'(\xi_b)/2,\qquad
 4z_b''=e^s\big[g(\xi_b)+(1-b)g'(\xi_b)\big].
 \end{aligned}
```

In the last equation the parts proportional to $b\chi_b'$ cancel. The initial data are $\chi_b(0)=\xi_b(0)=z_b(0)=0$, $\chi_b'(0)=\xi_b'(0)=1$ and $z_b'(0)=1/4$. Each observer records proper time between the two local area values 1 and $\sqrt e$. The common initial normalization cancels in

```math
 \boxed{\,F(b)=\frac{\tau_{\rm launch}}{\tau_{\rm quiet}}
            =\frac{\int_0^h e^{s+z_b(s)}\,ds}{e^h-1}\,.}
```

Only a ratio is needed. There is no reading of $\chi$ or of its derivatives. Local recognition of the two area values and comparable proper-time standards are assumed. The calculation treats those standards as ideal probes. A simulation of clocks of nonnegligible mass would need to include their stress.

| Scalar fraction in the specified law | Scalar at $h$ | log lapse change | Duration ratio |
|---:|---:|---:|---:|
| 0 | 0.500000 | 0.212850 | 1.105293 |
| 1/4 | 0.478444 | 0.202005 | 1.100904 |
| 1/2 | 0.456961 | 0.191063 | 1.096520 |
| 3/4 | 0.435624 | 0.180060 | 1.092152 |
| 1 | 0.414512 | 0.169037 | 1.087809 |

These are numerical integrations. The following inequalities certify the separation independently.

## 2. A quantitative inverse for every mixture

On $0\le s\le h$, $0\le\xi_b\le s$, $1\le g'(\xi_b)\le 3/2$ and $`0<g''(\xi_b)\le1`$. Indeed $g''(\xi)=\cos(\nu\xi)-\nu\sin(\nu\xi)\ge1-\nu^2\xi^2/2-\nu^2\xi>0$ on this range. While $\xi_b\in[0,s]$ we have $1-3(e^s-1)/4\le \xi_b'\le1$, which maintains the range by continuation.

Choose $`0\le b<c\le1`$, $d=\xi_b-\xi_c$ and $\delta=c^2-b^2$. Then
$$
 d''+a(s)d=\tfrac12\delta e^s g'(\xi_c),
 \qquad 0\le a(s)\le e^s/2
$$
by the mean value formula, with $d(0)=d'(0)=0$. Initially $d''>0$. As long as $d\ge0$, integrating twice gives $d\le3\delta(e^s-1-s)/4<0.112\delta$. This upper bound forces $d''>0$ throughout that same interval, so $d$ cannot return to zero. Consequently
$$
 (c-b)e^s/4\ \le\ z_b''-z_c''\
 \le\ 1.56(c-b)e^s/4 .
$$
For the upper estimate the two variations with $\xi$ together cost at most $(3/2+1)d$, with $d<0.224(c-b)$. Every $z_b$ is nonnegative and bounded by
$$
 z_0(s)=\frac{e^s[1+(1-\cos(\nu s))/\nu^2]-1}{4}
 \le z_0(h)<0.213.
$$
Thus $1\le e^{z_b}<1.24$. Integrate the estimates for $z''$ twice and use the mean value formula in the two proper times. The lower slope is at least
$$
 L=\frac{\int_0^h e^s(e^s-1-s)ds}{4(e^h-1)}
 =\frac{e-1-\sqrt e}{8(\sqrt e-1)}.
$$
The upper slope is bounded by $1.24(1.56)L$. In particular
$$
 \boxed{\quad 0.0134(c-b)< F(b)-F(c)<0.026(c-b).\quad}
$$
Even if the instruments read no hidden field, the duration ratio determines the mixing fraction uniquely within this one-parameter family. An error interval of width $w$ for the ratio gives a compatible interval of width at most $w/0.0134$ for $b$, intersected with $[0,1]$.

[The rational calculation](../../collection/Local-Record/gravity.py) encloses $`1.1052<F(0)<1.1054`$ by the midpoint rule with 64 panels. The integrand $f=e^{s+z_0}$ satisfies $|f''|\le10$ since $z_0'\le0.75$, $z_0''\le1.35$ and $e^{z_0}<1.24$. Thus the absolute integral error is at most $10h^3/(24\cdot64^2)$. The finite Taylor bounds and outward rounding appear in the script. Hence $F(1)<1.0920$. With total absolute ratio error at most 0.006, the two **endpoint** predictions fall on opposite sides of **1.0985**. This is a sufficient precision, inclusive of preparation and calibration effects expressed in the final ratio. No result rules out intermediate mixtures or other matter laws.

## 3. Isolate the area contribution by curvature

Return to the full classical assumptions of [ClockCost §1](../Return-Law/ClockCost.md). Use $n$ carrier fields, a finite set of clocks with kinetic matrix $N(\chi)>0$, a positive kinetic matrix $M(t,\chi)$ and an antisymmetric term $B(t,\chi)$. There are no other matter fields. Normalize $s=\log(t/t_0)$, and use partial derivatives with respect to $s$ at fixed $\chi$ unless a total derivative is indicated. Set
$$
 X=\chi_t,\quad Y=\chi_x,\quad u=\phi_t,\quad v=\phi_x,\qquad
 L=\tfrac12(u+v)^T(M-B)(u-v).
$$
Here $L$ is the carrier Lagrangian density in area coordinates. Keep $u,v$ fixed when differentiating $L$ with respect to the background. The energy and longitudinal momentum densities are

```math
 E=\tfrac t2(|X|_N^2+|Y|_N^2)+E_\phi,\quad
 E_\phi=\tfrac12(u^TMu+v^TMv),\quad
 P=t\langle X,Y\rangle_N+u^TMv .
```

The field equations give two local balances,

```math
 P_t=E_x,\qquad E_t-P_x=-\tfrac12(|X|_N^2-|Y|_N^2)-L_s/t.
```

The first follows from spatial translation invariance. For the second the clock contribution contains $+\partial_\chi L[X]$ and the carrier contribution contains $-\partial_\chi L[X]$. The partial area derivative alone survives. Equivalently this is minus the explicit time derivative of the total Lagrangian. All these are local statements about the symmetry reduction.

For the circle used in §1 these equations also justify continuing the two records until comparison. In that family $|L_s|\le E_\phi$ by the normalized speed bound, so $|E_t-P_x|\le E/t$. The characteristic derivatives $(\partial_t\mp\partial_x)(E\pm P)$ equal that same source. The maximum of the two nonnegative energies is bounded by $t$ times its initial maximum by the integral inequality. The loop is smooth, periodic, uniformly positive and bounded. Thus all first derivatives stay bounded on any finite time interval. As in [Handed §5](../Return-Law/Handed.md), the first-order characteristic equations have smooth right sides on bounded sets. Successive spatial derivatives obey linear estimates with bounded lower-order sources. Smooth data therefore extend to every finite time. The integral of $P$ remains zero, and the constraints reconstruct a periodic $\sigma$. The elapsed times can be compared causally afterwards.

In the area gauge $\gamma=e^{2\sigma}(-dt^2+dx^2)$ and the constraints are $\sigma_t=E/(2K)-1/(4t)$ and $\sigma_x=P/(2K)$. Put $A^2=-\nabla_a R\nabla^a R=e^{-2\sigma}$ and use the scalar curvature $\mathcal R_\gamma=2e^{-2\sigma}(\sigma_{tt}-\sigma_{xx})$ of the **two-dimensional base**. It follows that

```math
 C:=Kt\,\mathcal R_\gamma/A^2-K/(2t)
  = t(E_t-P_x)=-\tfrac t2(|X|_N^2-|Y|_N^2)-L_s .
```

All local retests below assume one can repeat the clock data on the initial slice while changing carrier data. The metric constraints must be solved anew. This is an intervention on initial data. It does not give a physical mechanism for resetting unknown clock states.

For a launch from zero carrier derivatives let $\Delta$ denote the change at the same area and location. With the clock data fixed,

```math
 E_\phi/K=-\Delta\partial_t\log A^2,\qquad
 \boxed{\,\frac{-t\,\Delta(\mathcal R_\gamma/A^2)}
              {-\Delta\partial_t\log A^2}=\frac{L_s}{E_\phi}\,}.
```

Both metric quantities are evaluated in the actual solution of each run. The normalization of $K$ cancels. In §1, with the unit first-component velocity at launch, this ratio is $-(1-b)$. A single such curvature experiment determines $b$ exactly in the ideal family. Section 2 avoided this use of local derivatives.

More generally one can calibrate $M/K$ by $n(n+1)/2$ energy preparations with $v=0$ and polarization of the quadratic form. Prescribe equal-length incoming vectors
$$
 r=M^{1/2}(u+v),\qquad l=M^{1/2}(u-v),\qquad
 |r|=|l|>0 .
$$
These have zero carrier momentum. Their common length cancels, so $M/K$ suffices. With hats denoting normalization, the measured ratio is
$$
 \widehat r^T H_s\widehat l,\qquad H_s=M^{-1/2}\partial_s(M-B)M^{-1/2}.
$$
Choosing each unit coordinate direction on each side recovers the entire, potentially nonsymmetric matrix in $n^2$ preparations. On the circle initial gradients can be compensated outside the measured neighbourhood to preserve periodicity. The momentum constraint is preserved, for example, by continuing $r,l$ with equal lengths on the velocity support, then compensating residual gradients at zero velocity. A purely one-way wave gives $r=0$ or $l=0$ and misses the test.

## 4. Count the clock directions already visible

Use the carrier-free background, $h_\pm=t(X\pm Y)$, $D_\pm=\partial_t\pm\partial_x$ and the matrix of inner products

```math
 G_{ij}=\langle h_i,h_j\rangle_N/K,\qquad i,j\in\{+,-\}.
```

It is determined by geometry,
$$
 G_{\pm\pm}=1+4t D_\pm\sigma,\qquad G_{+-}=-2t C/K .
$$
The longitudinal orientation and normalization of the area-coordinate frame must be known. Define $H[w]=M^{-1/2}\partial_\chi(M-B)[w]M^{-1/2}$. The two infinitesimal wavefront transports $U_\pm$ starting from identity have
$$
 -2 M^{1/2}\frac{dU_+}{ds}M^{-1/2}=H_s+H[h_+],\qquad
 -2 M^{1/2}\frac{dU_-}{ds}M^{-1/2}=(H_s+H[h_-])^T
$$
at the launch point by [the transport equation](../Return-Law/ClockCost.md). The derivatives are along the respective rays. Thus the two clock contributions are separately determined, even if no clock field can be seen directly.

For a nonzero test $\alpha=(u,v)$ write $Q_\alpha=N^{-1}\partial_\chi L$ for the clock force, viewing the differential as a column. The clock equation gives $`t\,\Delta\chi_{tt}=Q_\alpha`$ at launch with the spatial clock data held fixed. For a balanced test define the observable vector $a_\alpha$ by

```math
 (a_\alpha)_i=\widehat r^T H[h_i]\widehat l
     =\langle h_i,Q_\alpha\rangle_N/E_\phi .
```

Projecting $Q_\alpha$ onto the span of $h_\pm$ gives

```math
 a_\alpha^T G^+ a_\alpha\ \le\ K|Q_\alpha|_N^2/E_\phi^2 ,
```

where $G^+$ is the Moore–Penrose inverse. Equality holds exactly when $Q_\alpha$ lies in that span. With one clock and nonzero background gradient, or two clocks with independent gradients, all force norms are already known up to normalization. Other clock directions can be invisible here. A small inferred singular value is sensitive to errors and needs a precision bound before interpreting it as a physical dimension.

## 5. A carrier measurement that reaches the hidden directions

The clock force is quadratic in carrier derivatives. It leaves a cubic contribution to the next time derivative of the carrier. Consider two smooth preparations scaling the entire initial carrier profile by $\lambda$ and $\mu$, both nonzero with distinct squared magnitudes. The initial clock profile is the same, as are its first time derivatives. At a point where the unit-amplitude derivatives are $u,v$, form

```math
 T(u,v)=-\frac{tM}{K}\,
 \frac{\phi_{ttt}^{(\lambda)}/\lambda-\phi_{ttt}^{(\mu)}/\mu}
      {\lambda^2-\mu^2}.
```

Then

```math
 \boxed{\ T(u,v)=\nabla_u W(u,v),\qquad W(u,v)=\frac{|Q_\alpha|_N^2}{2K}.\ }
```

To verify this, use the carrier equation, with total derivatives of the material matrices,
$$
 M(\phi_{tt}-\phi_{xx})=(B_x-M_t)u+(M_x-B_t)v .
$$
At the reset slice everything on the right scales linearly. In its time derivative the terms with $M_{xt}, B_{xt}$ have the same coefficients in every preparation since $\chi_{xt}$ is fixed. The only nonlinear terms arise from $-M_{tt}u-B_{tt}v$ via the force contribution $\lambda^2 Q_\alpha/t$ to $\chi_{tt}$. Consequently $T=(\partial_\chi M[Q_\alpha]u+\partial_\chi B[Q_\alpha]v)/K$. Differentiating the quadratic force in $u$ gives exactly the displayed gradient. This uses finite changes of the initial amplitude and an instantaneous third time derivative, with no expansion in amplitude.

The missing integration constant can be found with a pure velocity preparation because $Q_{(0,v)}=-Q_{(v,0)}$. Euler's identity for degree four gives $W(0,v)=v^TT(v,0)/4$. Along the line from $(0,v)$ to $(u,v)$ the integrand is cubic. Hence Simpson's formula is exact,
$$
 W(u,v)=\frac{v^TT(v,0)}4+
 \frac{u^T\big[T(0,v)+4T(u/2,v)+T(u,v)\big]}6 .
$$
Intermediate data can have nonzero local momentum. Remote compensation can cancel its integral on the circle by a disjoint pulse with suitable velocity and gradient, then a correction of the integrated gradient at zero velocity. This is again a statement about permissible initial data.

In particular the coupling sensitivity in [ClockCost §4](../Return-Law/ClockCost.md) can in principle be recovered from carrier data alone once the kinetic calibration is given,
$$
 K\mathcal A^2=\sup_{\alpha\ {\rm balanced}}
          \frac{2W(u,v)}{(E_\phi/K)^2}.
$$
All inputs to this formula use $M/K$, carrier derivatives and the area coordinates. A finite number of exact values determines the entire quartic polynomial, for instance by interpolation on a grid with five distinct coordinates along every axis. The optimization still requires coverage of all carrier directions. A few special polarizations generally give only a lower bound.

## 6. A second local interrogation gives a dimension bound

The norms of individual responses need not determine all their mutual angles. A stronger ideal experiment begins with the launch $\alpha$ above and a carrier-free control. At a short area-time interval $h$ after launch interrogate the material locally in both histories. At that later slice, within each history, prepare different carrier data keeping the evolved clock data fixed. This is a stronger repeatability assumption than §5. The individual re-preparations need only solve the constraints forward from the interrogation slice. No instantaneous substitution of a field throughout an already evolving spacetime is implied.

In each history the same wave equation identifies $(M_t-B_t)/K$ without knowing the clock state. First obtain $M/K$ from differences of local energies relative to a zero-carrier test at that slice. Then vary $u,v$ separately in
$$
 \frac MK(\phi_{tt}-\phi_{xx})=A u+D v,\qquad
 A=(B_x-M_t)/K,\quad D=(M_x-B_t)/K.
$$
Symmetry and antisymmetry give $`(M_t-B_t)/K=-\mathrm{sym}\, A+\mathrm{skew}\, D`$. This is a total time derivative, so it is sensitive to the motion of hidden clocks. No value for a constant offset of $B$ is required.

For another test $\beta=(p,q)$ put
$$
 B_\beta^{\rm obs}(t)=
   \frac{1}{2K}(p+q)^T(M_t-B_t)(p-q)
$$
using a fixed coordinate basis and fixed $p,q$ in this contraction. At the original launch the two histories agree on $\chi,\chi_t$, while $\Delta\chi_{tt}=Q_\alpha/t$. Their difference at infinitesimal delay therefore gives
$$
 \boxed{\ \lim_{h\downarrow0}\frac{t}{h}
     \left[B_{\beta,\alpha}^{\rm obs}(t+h)-B_{\beta,0}^{\rm obs}(t+h)\right]
     = \frac{\langle Q_\beta,Q_\alpha\rangle_N}{K} .\ }
$$
Indeed the term from the changed clock position is $O(h^2)$ and the clock velocity difference is $hQ_\alpha/t+O(h^2)$. For bounded second derivative $L_2$ of the **difference observable** over the interval and absolute errors below $\epsilon$ per measured value, the resulting entry error is at most $t h L_2/2+2t\epsilon/h$. Decreasing the interval alone cannot ensure accuracy.

### A way to avoid the second intervention

A fourth time derivative can replace the later re-preparation. This variation is useful because only initial carrier data change between runs. It requires higher time resolution.

Write $D=M-B$, $A[w]=\partial_\chi D[w]$ and, in this subsection, use the **unnormalized** incoming vectors $p=u+v$, $q=u-v$. Define the bilinear clock force $J$ by
$$
 \langle w,J(p,q)\rangle_N=p^T A[w]q/2 .
$$
This is $Q_\alpha$ expressed in the two incoming arguments. Hold $p,q$ fixed at the launch event but change their initial spatial derivatives from zero to $p_x=a,\ q_x=0$. These data are possible since one can choose $\phi_{tx}$ and $\phi_{xx}$ independently on the initial slice. In each case scale the whole profile as in §5. Write $`[\,\cdot\,]_3`$ for the coefficient cubic in launch amplitude and $\delta_a$ for the difference of the two gradient preparations. Define

```math
 V=-\frac{t M}K\,\delta_a[\phi_{tttt}]_3 .
```

Then for any carrier direction $d$,
$$
 \boxed{\ 
 \frac{d^TV}{2}
 =\frac{\langle J(a,d),J(p,q)\rangle_N}{K}
  +\frac{\langle J(d,q),J(a,q)\rangle_N}{K} .
 \ }
$$
The second term is known by polarizing the force norm of §5 with its second argument fixed to $q$. Thus the first term gives the entire force Gram matrix. Both third and fourth carrier time derivatives at launch have only linear and cubic terms, so two distinct nonzero squared amplitudes suffice.

For a derivation put $D_\pm=\partial_t\pm\partial_x$. The equation is
$$
 M(\phi_{tt}-\phi_{xx})=-\tfrac12\big[(D_-D)^T p+(D_+D)q\big] .
$$
At unit amplitude the gradient change adds $a$ to $p_t$ and zero to $q_t$, since the undifferentiated right side has no dependence on the changed gradients. The term quadratic in amplitude in $\chi_{tt}$ is $J(p,q)/t$ and its gradient change is zero. The quadratic terms in both $\chi_{ttt}$ and $\chi_{xtt}$ change by $J(a,q)/t$. This follows by differentiating the clock equation once. The initial clock profile is fixed and all changed terms in the force arise by differentiating its first incoming argument.

Now differentiate the carrier equation twice in time. On the left the mixed derivative $\phi_{xxtt}$ is linear in amplitude. The cubic terms from differentiating the coefficient are independent of the gradient change since the initial wave operator depends only on $p,q$ and the clock data, and its first time derivative has the gradient-independent cubic part of §5. On the right, the changed quadratic contributions of $\partial_t^2(D_-D)$ cancel and those of $\partial_t^2(D_+D)$ add to $2A[J(a,q)]/t$. Differentiating a coefficient once and $p$ once contributes twice $A[J(p,q)]^Ta/t$ in the bracket. The cubic parts of $p_{tt},q_{tt}$ do not change. Hence
$$
 V=\big(A[J(p,q)]^Ta+A[J(a,q)]q\big)/K,
$$
which gives the stated identity. [The independent Taylor check](../../collection/Local-Record/gravity.py) solves the initial field equations to fourth order for 25 local affine matrix laws. None of the derivative reconstructions claims the finite error margin of the duration comparison.

### Reading off the rank

Choose the $n^2$ balanced preparations of §3 as a basis of bilinear tests. Their forces span all possible $Q_\alpha$ because the two arguments $u+v,u-v$ are independent vectors. Form the joint Gram matrix in $N/K$ of
$$
 h_+,\ h_-,\ Q_1,\ldots,Q_{n^2}.
$$
The upper block is $G$, the cross entries are $`(E_{\phi,j}/K)(a_j)_i`$ and the lower block follows by either of the two tests above. Thus **the rank counts the independent clock directions sampled by gradients and interventions at this event**. Any model of the stated class reproducing these data needs at least that many scalar components. Positive definiteness of $N$ makes the rank equal to the dimension of the span. Orthogonal rotations of its internal basis leave all the products unchanged. If every entry has absolute error at most $\rho$, the matrix error in operator norm is at most $(n^2+2)\rho$ by the row and column sum bounds. The number of eigenvalues of the symmetric estimated matrix above this value is a certified lower bound on rank by the variational characterization. A negative eigenvalue below its negative rejects the common positive Gram representation at the stated tolerance.

There is no matching upper bound on the total number of clock fields without extra assumptions. One may append a decoupled canonical scalar with spatially and temporally constant data. Its gradients, stress and force vanish throughout all these tests. This also shows why fitting the measured rank cannot prove uniqueness of the underlying action.

## 7. When geometry alone can see a hidden response

For **pure clock control**, $M$ and $B$ have no explicit area dependence in a neighbourhood, so $C$ in §3 is exactly $`-t(|X|_N^2-|Y|_N^2)/2`$. With the scaled initial data of §5 let $`C''_\lambda`$ here denote the second derivative in ordinary area time, at the same launch event. It is a polynomial in $\lambda^2$ of degree at most two and

```math
 \boxed{\quad
 -\frac{t}{12K}(C''_2-4C''_1+3C''_0)
       = |Q_\alpha|_N^2/K .
 \quad}
```

To see this, $\chi_{tt}$ has a term $\lambda^2 Q_\alpha/t$ and $\chi_{xt}$ does not. In the once differentiated clock equation $\chi_{ttt}$ is at most quadratic in $\lambda$ since $\phi_{tt}$ is linear at launch. The same holds for $\chi_{xtt}$ by spatial differentiation. Derivatives of $N$ introduce at most degree two in this second derivative of the squared speeds, apart from the square of $\chi_{tt}$ itself. Thus the quartic coefficient is precisely $`-|Q_\alpha|_N^2/t`$. The three amplitudes isolate it. This is a high derivative of a geometric measurement. It is potentially ill-conditioned and does not inherit the finite ratio tolerance of §2. Explicit area dependence would add quartic terms from $L_s$.

For example choose two canonical clocks, one scalar carrier, $M=\exp(\chi_1+c\chi_2)$, $B=0$ and background $(\chi_1,\chi_2)=(s,0)$. Every $c$ gives the same passive geometry, linear wave, initial curvature test and projected response of §4. On the unit velocity test at $t=1$ the force is $(1,c)/2$. The quartic coefficient of $C''$ equals $-(1+c^2)/4$. It distinguishes an additional coupled direction when $c\ne0$. It cannot fix the sign of $c$ since reflecting the second clock leaves the supplied data invariant. [The numerical checks](../../collection/Local-Record/gravity.txt) include this example, a rational enclosure of the duration test and 120 finite-dimensional local checks. They provide consistency checks for the written analysis.

All of these are inverse statements conditional on a reduced classical kinetic action and specified access to initial data. The base curvature, clocks, preparations and carrier probes have to be physically realizable for the corresponding test to apply. The results do not identify the field content of nature.
