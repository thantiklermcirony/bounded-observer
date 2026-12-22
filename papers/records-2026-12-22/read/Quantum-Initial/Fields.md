[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Initial/Fields.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What one quantum field can hide, and what its correlations reveal

[Guide](README.md) · [Matching a time interval](Interval.md) · [Pressure test](../Initial-Data/Dynamics.md) · [Classical waves](../Initial-Data/Waves.md) · [Calculation](../../collection/Quantum-Initial/fields.py)

A snapshot of one real quantum field can give the same distribution for every field measurement, the same distribution for every velocity measurement and the same mean energy, momentum and pressure everywhere. Yet the six independent components of the rate of change of pressure and shear can vary freely near a reference value. A correlation between field and velocity carries the missing information. This works even for **pure, zero-mean states** on a prescribed curved spacetime.

Allow the spacetime to respond and a second effect enters. Two geometries can agree through their accelerations and start to diverge at the next order. The universal short-distance part of the field–velocity correlation can already see that divergence on the initial slice. For a minimally coupled field, six spatial directions and a logarithmic slope suffice to reconstruct it in the ideal limit. This restricts how a calculation on a prescribed metric can be used in a theory of gravity.

How different is that ideal limit from a finite record? Section 6 derives a sharp distinction. At a point, a minimally coupled field can reproduce **any prescribed stress and first derivative compatible with conservation**, even with the statistics of an arbitrary finite list of smooth linear probes fixed in advance to a common reference. In particular, matching the semiclassical Einstein equation and its first derivative at a point does very little to test it. The neighborhood matters.

Sections 8–10 go further on a homogeneous spatial torus. With a massless minimally coupled field, sufficiently weak coupling and tailored initial states, a whole family of prescribed metrics can pass the semiclassical Einstein equation and **all of its time derivatives on the initial slice**. One state per metric suffices. The proof uses unbounded frequencies. Section 11 constructs a failure on every future interval despite these matches. The separate [interval proof](Interval.md) uses a different choice of state to achieve local evolution.

Statements about distributions concern ensembles, and stress always means its renormalized expectation. None of these arguments requires a joint measurement of noncommuting observables in a single run.

## 1. Preparations on a fixed geometry

Work in four dimensions with a smooth globally hyperbolic metric of signature $(-,+,+,+)$, a smooth spacelike Cauchy surface $\Sigma$ and a point $p$ on it. Use Gaussian normal time $t$, with $g=-dt^2+h(t)$ near $\Sigma$. Write $`q=\phi|_\Sigma`$, $`v=\partial_t\phi|_\Sigma`$, and use $`d\mathrm{vol}_h`$ for spatial smearing, so $`[q(f),v(g)]=i\int_\Sigma fg\,d\mathrm{vol}_h`$. The equation is
$$
 (\Box_g-m^2-\xi R)\phi=0,\qquad
 \ddot\phi=\Delta_h\phi-\Theta\dot\phi-(m^2+\xi R)\phi,\qquad
 \Theta=\partial_t\log\sqrt{\det h}.
$$
Take $m\ge 0$ and real $\xi$. Covariances below use the symmetrized product. A Hadamard state has the universal short-distance singularity required for local subtraction. We start with a centered pure quasifree (Gaussian) Hadamard state. For example, [Gérard, Oulghazi and Wrochna, Theorem 7.8](https://arxiv.org/pdf/1602.00930#page=46) supply such states under their bounded geometry hypotheses, which include a sufficiently short smooth Gaussian collar of a compact Cauchy surface.

**Claim.** There is a family of such states, indexed by all sufficiently small real symmetric matrices $H$ in an orthonormal spatial frame at $p$. On the entire slice their two kernels $C_{qq},C_{vv}$ and their stress tensors agree. With $\Delta$ denoting the difference from the member $H=0$, at $p$ one has

```math
 \boxed{\Delta\nabla_0\langle T_{0\mu}\rangle=0,\quad
 \Delta\nabla_0\langle T_{ij}\rangle =
 2\big((1-4\xi)\mathrm{tr}\,H\,\delta_{ij}-H_{ij}\big).} \tag{1}
```

Thus the [six matter variations](../Initial-Data/Dynamics.md) are available for every mass when $\xi\ne1/6$. In particular this works at minimal coupling $\xi=0$. The exceptional value gives rank five for this family. Section 3 distinguishes the massive and massless cases there.

### A finite set of modes inside the field

Choose a chart $x$ orthonormal at $p$ and a smooth cutoff $\chi$ supported compactly inside it, equal to one near $p$. Aim for the cross-covariance change
$$
 A_H(x,y)=\tfrac12\chi(x)\chi(y)(x-y)^T H(x-y)
$$
on this chart. Take an orthonormal basis $f_a$ of the ten functions $\chi$ times monomials through degree two. Then $A_H(x,y)=\sum_{ab}f_a(x)B_{ab}f_b(y)$ with $B$ symmetric and linear in $H$. Shrink the range of $H$ so that $`\|B\|<1`$. Copy the ten functions to a disjoint chart using a diffeomorphism and the square root of the volume ratio for an isometry of the $L^2$ spaces. The two sets give twenty orthonormal profiles for canonical variables $Q_a,P_a$ obtained by smearing $q,v$.

Start this block in canonical units with covariances $I,I/4,0$ for $QQ,PP,QP$ respectively and independent of the complement. In each member shear the momenta by $P\mapsto P+S_H Q$ where

```math
 S_H=\begin{pmatrix} B & (I-B^2)^{1/2}\\ (I-B^2)^{1/2} & -B\end{pmatrix}.
```

Symmetry makes the shear symplectic. Since $S_H^2=I$, the new covariances are $I,5I/4,S_H$. Purity is preserved and both separate marginal distributions are fixed. On the first chart the change of $C_{qv}$ from $H=0$ is exactly $A_H$. On the second it is the negative transported copy, with smooth weights. The other changes have the two arguments in disjoint supports. In particular the change and its first derivatives vanish on the **whole** spatial diagonal. The auxiliary modes belong to the same field.

### Why this block can be used in a pure Hadamard state

Here is the justification for the initial independent block, since decoupling sharply localized regions of the whole field could spoil the short-distance structure. Use the one-particle map $K$ of the initial pure Gaussian state on the real space of compactly smeared canonical observables. Twice the imaginary part of its scalar product gives the commutator form and the real part gives the covariance. The image is dense as a real space by purity. See [Khavkine and Moretti, §§2–3 on one-particle structures and purity](https://arxiv.org/pdf/1412.5945#page=24).

The images of the 40 selected canonical observables span a nondegenerate real symplectic subspace of their finite-dimensional **complex** span $V$. In $V$ extend their symplectic basis and map it by a real symplectic automorphism to a basis whose selected pairs are $e_a,i e_a/2$ for orthonormal complex vectors $e_a$ (using the sign appropriate to the inner product). Extend the automorphism by the identity on $V^\perp$ and compose it with $K$. The image of the selected real subspace is now a complex plane of dimension twenty. Its symplectic complement is complex orthogonal, so the covariances separate as required. The transformation is bounded and invertible, preserving real density. The subsequent shear has the same property.

These changes have smooth finite-rank Cauchy kernels. Indeed, matrix elements against $V$ come from smearing one argument of a Hadamard two-point function or its normal derivatives with the smooth profiles. The [Hadamard wavefront condition](https://moretti.maths.unitn.it/LectureNotesAQFT.pdf#page=102) allows restriction to the spacelike surface and gives no remaining singularity after smearing one argument. Both null covectors project to nonzero spatial covectors. Smooth Cauchy data propagate to smooth bisolutions by the linear wave equation. Thus the final states are Hadamard. This is an existence argument. It assumes no experimental ability to prepare the modes.

One can also hide this change from any preselected finite set of smooth linear Cauchy probes. Choose the cutoff, now allowed either sign outside its plateau, so that all twenty profiles are orthogonal to every probe smearing. These are finitely many linear moments of $\chi$ against smooth functions, including pullbacks from the copy. Their range on tests supported in the chart away from $p$ equals their range on all compact tests in the chart. Any annihilating linear combination would be smooth and supported at a single point, hence zero. Correct the moments away from $p$ and keep $\chi=1$ near $p$. The measured modes then belong to the unchanged complement, including their mixed correlations with one another.

## 2. The stress calculation

On **one** metric put $w=\Delta\langle\phi^2\rangle$ and $D_{\mu\nu}=\Delta\langle\nabla_\mu\phi\nabla_\nu\phi\rangle$. These are coincidence limits of smooth differences. In a common local covariant prescription, geometric counterterms and state-independent conservation corrections cancel, and terms proportional to the field equation annihilate the smooth bisolution. The result is

```math
 \Delta\langle T_{\mu\nu}\rangle=D_{\mu\nu}
 -\tfrac12 g_{\mu\nu}(\mathrm{tr}_gD+m^2 w)
 +\xi(G_{\mu\nu}+g_{\mu\nu}\Box_g-\nabla_\mu\nabla_\nu)w.
```

For the point-splitting prescription and the geometric terms see [Moretti](https://arxiv.org/abs/gr-qc/0109048) and [Hack and Moretti](https://arxiv.org/pdf/1202.5107#page=5).

On $\Sigma$ the fixed marginal kernels give $w=D_{ij}=D_{00}=0$. The diagonal and first derivatives of the cross-kernel change give $\dot w=D_{0i}=0$. The wave equation gives $\ddot w=0$ there too. This proves equality of all ten stress components across the slice. In particular changes of connection terms multiplying the stress **difference** play no role when taking the rate.

Near $p$, $[\partial_x^2 A_H]=[\partial_y^2 A_H]=H$ and $[\partial_x\partial_y A_H]=-H$, where brackets mean coincidence. Consequently

```math
 \dot D_{ij}=-2H_{ij},\qquad \dot D_{00}=2\mathrm{tr}\,H,\qquad
 \dot D_{0i}=0,\qquad w^{(3)}=8\mathrm{tr}\,H .
```

The two factors of the spatial gradient give the two mixed Hessians. For $\dot D_{00}$ it is $2\langle v\Delta_h q\rangle$ that changes. In $w^{(3)}$ the terms $2\langle q\phi^{(3)}\rangle$ and $6\langle v\ddot\phi\rangle$ contribute $2$ and $6$ times the trace. Terms involving differentiated metric coefficients multiply unchanged marginals or lower cross derivatives. The improvement contributes $-\xi w^{(3)}\delta_{ij}$ and zero normal row. This proves (1). The trace and traceless eigenvalues are $4(1-6\xi)$ and $-2$.

## 3. A solvable check with every mode present

Take a flat spatial three-torus of periods $2\pi$ and volume $V_0$ in an ultrastatic spacetime. Choose the six pairs of sine and cosine modes of wavevectors
$$
 k=L(1,\pm1,0),\quad L(1,0,\pm1),\quad L(0,1,\pm1)
$$
with positive integer $L$, using real normalization $\sqrt{2/V_0}$. For the two oscillators at each $k$ use independent centered pure Gaussians, each with the same covariance

```math
 \begin{pmatrix} a & \pm c \\ \pm c & (1/4+c^2)/a\end{pmatrix},\qquad a,c>0 .
```

Each determinant is $1/4$. Choose each pair's sign independently. Keep all unselected modes in the ultrastatic positive-frequency state, giving any centered pure Gaussian to a massless zero mode. The high-frequency factorization is the same as in [Gérard et al., §6](https://arxiv.org/pdf/1602.00930#page=34), and finite mode changes are smooth.

Flipping one pair from minus to plus gives $\Delta C_{qv}(x,y)=d\cos(k\cdot(x-y))$ with $d=4c/V_0$. Write $\omega^2=|k|^2+m^2$. Evolving $q(t)=q\cos\omega t+v\sin(\omega t)/\omega$ gives
$$
 \Delta w=\frac d\omega\sin(2\omega t),\qquad
 \Delta\langle T_{0\mu}\rangle=0,\qquad
 \Delta\langle T_{ij}\rangle=
 \big[k_i k_j-(1-4\xi)\omega^2\delta_{ij}\big]\Delta w .
$$
In particular all signs agree in stress at $t=0$. The six dyads span symmetric matrices by pair sums and differences, and have equal trace. Their shifted versions still span unless
$$
 (12\xi-2)|k|^2+(12\xi-3)m^2=0.
$$
One can choose $L$ away from a cancellation except in the massless conformally coupled case. For $\xi=1/6$ and $m>0$ the trace coefficient is $-m^2$. Here $\dot w$ can differ initially, which was excluded by the first construction. For $m=0,\xi=1/6$ the on-shell state difference has identically zero trace on a fixed geometry. The trace anomaly cancels between states, so no zero-normal-row comparison with matched initial stress can supply a sixth direction in this case.

## 4. Changing the geometry changes the admissible short-distance record

Now compare two metrics in identified Gaussian coordinates. Suppose $h,\dot h,\ddot h$ agree as fields on an open initial patch, as in the [gravity comparison](../Initial-Data/Dynamics.md). Let $L_{ij}=\Delta\partial_t^3h_{ij}$ there. The mass and coupling are fixed. Each geometry carries its own Hadamard state. Use the spatial geodesic $y=\exp^h_p(ru)$ with $`|u|_h=1`$. For $r>0$ the two arguments are spacelike. Then

```math
 \boxed{8\pi^2\Delta C_{qv}(p,y)=
 \frac{L(u,u)}{24}+\frac{\xi-1/6}{4}\mathrm{tr}_h L
 \log\frac{r^2}{2\ell^2}+C(p)+o(1).} \tag{2}
```

Here $\ell$ is a fixed subtraction length and $C(p)$ is independent of direction. The velocity derivative acts on the second argument.

**Proof.** Use the spacelike Hadamard expansion
$8\pi^2 W=U/\sigma+V\log(\sigma/\ell^2)+\text{regular}$,
where $\sigma$ is half the squared spacetime interval, with the expansion taken sufficiently far for one derivative. For $X=\exp_p^{-1}y$ in spacetime,
$$
 U=1+\tfrac1{12}\mathrm{Ric}(X,X)
 +\tfrac1{24}(\nabla_X\mathrm{Ric})(X,X)+O(|X|^4),\qquad
 [V]=\tfrac12\big(m^2+(\xi-1/6)R\big).
$$
The plus sign in the cubic term uses the **outgoing** tangent $X=-\nabla_p\sigma$. For the expansions and their restriction to a Cauchy surface see [Juárez-Aubry, Kay, Miramontes and Sudarsky, §3](https://arxiv.org/pdf/2406.01498#page=24).

The two spacetime geodesics differ too little to affect the displayed coefficients. To check this, interpolate the Gaussian metrics locally. The chord with both endpoints on the slice has normal displacement $O(r^2)$ and spatial speed $O(r)$ on a unit parameter interval. The first variation of its on-shell energy with respect to interpolation is $`\frac12\int\Delta h_{ij}\dot x^i\dot x^j\,ds`$. Since $\Delta h=O(t^3)$, this gives $\Delta\sigma=O(r^8)$, one endpoint derivative $O(r^6)$ and two endpoint derivatives $O(r^4)$, by smooth dependence of the chord on endpoints. Thus differences in $X$ and its first endpoint derivative also give vanishing contributions at the required order.

One has $`\Delta\partial_t\mathrm{Ric}_{ij}=L_{ij}/2`$ and $`\Delta\partial_t R=\mathrm{tr}_h L`$ from the Gaussian curvature formulas. Spatial derivatives of the initial Ricci tensor match. Hence only the cubic term of $U$ contributes at order $r^2$ to $\Delta\partial_{t_y}U$, giving $r^2 L(u,u)/48$. Divide by $\sigma\sim r^2/2$. The undifferentiated $U$ difference is $O(r^4)$ and $\partial_{t_y}\sigma=O(r^2)$, so differentiating the denominator adds no constant. Symmetry gives $[\partial_{t_y}V]=\tfrac12\partial_t[V]$. Differentiating the logarithm itself adds no surviving difference. The regular term contributes a direction-independent limit. This proves (2).

**Reconstruction.** Subtract two directions at equal $r$ and take the limit. The three axes and their three normalized pair sums determine all five traceless entries. Comparing $r$ with $2r$ along one fixed direction isolates the logarithmic coefficient and therefore the trace if $\xi\ne1/6$. A smooth cross-kernel difference is then possible only if $L=0$. At $\xi=1/6$ the traceless part still has to vanish. For the longitudinal example of [the earlier clock calculation](../Initial-Data/Echo.md) with $L=\mathrm{diag}(12,0,0)$, the longitudinal minus transverse limit in the normalization of (2) is $1/2$.

The limit requires access to arbitrarily short separations. A finite set of finite-resolution readings does not supply it. In particular, no uniform bound on the smooth remainder over all states has been assumed.

## 5. How far the ideal record reaches

There is a stronger conclusion when the whole singular structure is available. Restrict to smooth Gaussian collars of the same **compact** Cauchy surface, with identified $h(0)$ and future normal, fixed $m,\xi$, and arbitrary Hadamard states. Assume the differences of $C_{qq}$ and $C_{qv}$ are smooth on the initial surface product. The commutator is fixed, so the same holds for the unsymmetrized versions. Then for $\xi\ne1/6$, or for $m>0$, **all normal derivatives of $h$ agree at the surface**. For massless conformal coupling there is a genuine conformal ambiguity.

Here is a symbol argument, using classical pseudodifferential operators on functions in the same spatial chart. It compares Taylor coefficients on the slice. It makes no convergence assumption on a high-frequency series.

1. For each geometry choose the reference Hadamard state constructed in [Gérard et al., Theorems 7.8 and 7.10](https://arxiv.org/pdf/1602.00930#page=46). Replacing the given state by this reference changes its Cauchy kernels by smooth terms on that geometry. By their equations [(6.26)](https://arxiv.org/pdf/1602.00930#page=39) and (7.16), the $12$ and $22$ entries of the initial positive-frequency projector are the field–field and a constant multiple of the velocity–field kernel in their conventions. The latter is recovered by transposition and the fixed commutator. These entries are $(b^+-b^-)^{-1}$ and $b^+(b^+-b^-)^{-1}$ respectively. Since the former is elliptic, composition with its parametrix recovers the complete symbol of $b=b^+$ modulo smoothing. Hence the two symbols agree to every order at the slice.
2. Write $`\rho=|\zeta|_h`$ for spatial covector $\zeta\ne0$ and $u=\zeta^\sharp/\rho$. By [their Theorem 6.1](https://arxiv.org/pdf/1602.00930#page=34), with $`\#`$ denoting symbol composition,

```math
 b\sim\rho+b_0+b_{-1}+\cdots,\qquad
 -b\# b+i\partial_t b+i\Theta b+a=0\pmod{\text{smoothing}},
 \qquad a=-\Delta_h+m^2+\xi R .
```

Here $a$ stands for the symbol of the displayed operator. At order one all spatial terms already agree. If $L=\Delta\dot h$, then $\Delta\dot\rho=-\rho L(u,u)/2$ and $`\Delta\Theta=\mathrm{tr}\,L/2`$. Thus $`\Delta b_0=i(\mathrm{tr}\,L-L(u,u))/4`$. Its vanishing for every $u$ forces $L=0$ in three space dimensions.
3. Suppose the metrics agree through order $j-1$ as fields, $j\ge2$, and put $L=\Delta\partial_t^j h$. Then

```math
 \Delta b_{1-j}
 =\frac{i^{\,j-2}}{(2\rho)^{j-1}}
 \left[\left(\xi-\tfrac14\right)\mathrm{tr}\,L+\tfrac14 L(u,u)\right]. \tag{3}
```

For $j=2$ the order-zero equation gives $`2\rho\,\Delta b_{-1}=i\Delta\dot b_0+\xi\Delta R`$, using $`\Delta R=\mathrm{tr}\,L`$. For each higher step all symbol products and spatial derivatives use only matched lower time derivatives, apart from the new unknown multiplied by $-2\rho$. Only $i\partial_t b_{2-j}$ introduces the new metric derivative. Differentiating the preceding highest derivative term and dividing by $2\rho$ proves (3) by induction. Its angular variation forces the traceless part to vanish. Its angular mean is proportional to $`(\xi-1/6)\mathrm{tr}\,L`$. This proves the nonconformal case.

**Conformal coupling.** At $\xi=1/6$ allow a smooth mass-squared potential $M$ in place of $m^2$. In (3) add $\Delta\partial_t^{j-2} M$ inside the brackets when lower potential derivatives agree. This follows at $j=2$ directly from $a$ and at all later steps by the same recursion. Under $\tilde g=\Omega^2 g$, $\tilde\phi=\Omega^{-1}\phi$, the transformed potential is $\tilde M=\Omega^{-2}M$ by the four-dimensional conformal wave identity. This transports the two-point function by the field factors and preserves the Hadamard wavefront condition and commutator. If $\Omega=1$ and $\partial_t\Omega=0$ initially, both field and velocity data are identical.

For any finite $N$, rescale just one metric and return it to Gaussian coordinates so the traces of the differences of $\partial_t^j h$ vanish for $2\le j\le N$. This can be done successively. Changing $\Omega$ by $c(x)t^j/j!$ changes the order-$`j`$ spatial metric derivative by $2c(x)h$ and leaves lower orders fixed. The coordinate adjustment starts at order $j+1$ since the normal geodesic equation changes first at order $j-1$ in its acceleration. One can realize these finite jets with a positive smooth factor on a short collar. Now (3) with $M$ forces the entire order-$`j`$ difference and the order-$`(j-2)`$ potential difference to vanish at each step, by angular variation and averaging. If $M=m^2>0$ on both original geometries, $m^2\Omega^{-2}$ agreeing with $m^2$ through order $N-2$ forces $\Omega=1$ through that order, also in the original coordinates. The original metric derivatives therefore agree through $N-2$. Let $N$ be arbitrary. For $m=0$ the same conformal transformation instead gives exact examples of identical initial field data and different geometry, even for nontrivial $\partial_t^2\Omega$.

Agreement of every derivative alone does not imply equality off the slice for smooth metrics. For example a perturbation flat to infinite order at $t=0$ escapes this argument. Analyticity in the identified Gaussian coordinates would suffice for local equality. The symbol argument concerns **spacelike Cauchy correlations**. A related inverse problem using a different input, a timelike boundary response operator, is studied by [Stefanov and Yang](https://arxiv.org/abs/1607.08690). No priority claim is intended.

## 6. Any conserved stress and first derivative at one event

Keep the compact collar assumptions of §5 and take $\xi=0$, any $m\ge0$, and a fixed conserved renormalization prescription. Fix a point $p$ and any finite set of smooth spatial profiles. They generate probes $q(f),v(f)$. There is a common centered Gaussian state on this finite set such that **for every pair** of real target tensors

```math
 T^*_{\mu\nu}=T^*_{\nu\mu},\qquad
 J^*_{\alpha\mu\nu}=J^*_{\alpha\nu\mu},\qquad
 g^{\alpha\mu}J^*_{\alpha\mu\nu}=0
```

there exists a centered pure Hadamard Gaussian state of the full field agreeing on the probes, with $`\langle T\rangle(p)=T^*`$ and $`\nabla\langle T\rangle(p)=J^*`$. One can use the same probe state on any of the metrics with the same $h(0)$. The quantifier is important. Select any finite list first, then construct the states.

### Step A. Lower the four gradient variances at the point

Use the block argument of §1 to give the orthonormalized probe profiles standard pure covariances. At the same time reserve four independent canonical modes orthogonal to these probes, supported away from a chart about $p$, with position variances one. Such profiles exist since finitely many orthogonality conditions leave infinitely many smooth functions on a disjoint open set. Use a base state with these two blocks independent of the rest.

In spatial normal coordinates choose a nonzero real radial smooth compactly supported $\eta$ on $\mathbb R^3$ and put $`f=\eta*\eta`$. Thus $\widehat f\ge0$. Use the four $L^2$-normalized Euclidean profiles $f_0\propto f$, $f_i\propto-\partial_i f$, with positive normalization. They are orthogonal by parity and rotation. In particular $f_0(0)>0$, $f_i(0)=\partial_i f_0(0)=0$ and $\partial_i f_j(0)=b\delta_{ij}$ with $b>0$. Localize by replacing $f_a(x)$ by $\epsilon^{-3/2}f_a(x/\epsilon)$ for small $\epsilon>0$. Correct the moments against the chosen probes by functions supported away from $p$ within the chart, as at the end of §1. The coefficients of fixed correction functions are $O(\epsilon^{3/2})$ since the original moments have this size. Orthonormalize with $`d\mathrm{vol}_h`$. The change of basis is $I+O(\epsilon^2)$ by the normal coordinate volume expansion. Denote the resulting profiles by $F_a$.

For a fixed small $\tau>0$, multiply $v(F_0)$ and all three $q(F_i)$ by $1-\tau$ and their conjugates by $(1-\tau)^{-1}$. This is a symplectic squeeze, leaving the probe and reserved blocks untouched. For each positive $\epsilon$ it makes a smooth finite-rank Hadamard change.

Here is the short-distance estimate that controls the sign. In the notation of §5 the leading symbols of $C_{vv}$ and $C_{qq}$ are $\rho/2$ and $1/(2\rho)$, and symmetrized $C_{qv}$ has order at most $-1$. This follows from (6.26) and (7.16) cited there, since the order-zero mixed term is the commutator. Apply these operators at $p$ to the scaled profiles. With $\lvert D\rvert$ the Euclidean Fourier multiplier $\lvert\zeta\rvert$,

```math
 \begin{aligned}
 (C_{vv} F_0)(p)&=\epsilon^{-5/2}(A+o(1)),&
 A&=\tfrac12(|D|f_0)(0)>0,\\
 \partial_i(C_{qq}F_j)(p)&=\epsilon^{-3/2}(B\delta_{ij}+o(1)),&
 B&=\tfrac12\partial_1(|D|^{-1}f_1)(0)>0 .
 \end{aligned}
```

Indeed changing Fourier variables to $\epsilon\zeta$ gives the homogeneous principal terms. Lower symbol orders give smaller powers by rapid decay of the profile transforms and local integrability of $|\zeta|^{-1}$ in three dimensions. The fixed away-from-point corrections contribute smooth terms there. Positivity follows by integrating $\lvert\zeta\rvert\widehat f$ and $\zeta_1^2\widehat f/\lvert\zeta\rvert$ respectively. The smeared $vv$ covariances are $O(\epsilon^{-1})$ and the smeared $qq$ ones $O(\epsilon)$ by the same scaling. Mixed contributions to the change of the pointwise gradient covariance are $o(\epsilon^{-4})$.

To see the linear terms explicitly, the leading change of $v(p)$ is $-\tau F_0(p)v(F_0)$, and that of $\partial_i q(p)$ is $-\tau\sum_j\partial_i F_j(p)q(F_j)$. The conjugate changes are lower order at the point by the parity zeros of the original profiles. These point symbols are shorthand for expanding the **smooth two-point difference** before taking coincidence. The change of $\langle q^2\rangle$ is only $O(\epsilon^{-2})$. Hence for trace reversal $`\mathcal R T=T-\tfrac12 g\mathrm{tr}_g T`$, the squeezed expectation satisfies

```math
 \epsilon^4\mathcal R\langle T\rangle_{\rm sq}(p)=
 -2\tau\,\mathrm{diag}(f_0(0)A,bB,bB,bB)+O(\tau^2)+o(1).
```

The quadratic bound follows from the smeared estimates, uniformly for $0<\tau<1/2$, with $\epsilon$ taken to zero at fixed $\tau$. The original renormalized tensor is finite, and its contribution vanishes in these scaled units. Choose $\tau$ small enough and then $\epsilon$ small enough. The **ordinary real matrix** $`\mathcal R(T^*-\langle T\rangle_{\rm sq})(p)`$ is then strictly positive definite. This comparison in an orthonormal frame is a positivity condition on a bilinear form, independent of basis. There is no bound here on energy elsewhere or on the duration of the negative values.

### Step B. Supply the remaining stress and derivative

Write $`S=\mathcal R(T^*-\langle T\rangle_{\rm sq})`$ and $`D=\mathcal R(J^*-\nabla\langle T\rangle_{\rm sq})`$ at $p$, reversing the last two indices. Factor $S_{\mu\nu}=P_\mu\cdot P_\nu$ with four independent vectors in a real positive inner product space of dimension four. Define vector-valued symmetric Hessians by
$$
 B_{\alpha\mu}\cdot P_\nu
 =\tfrac12(D_{\alpha\mu\nu}+D_{\mu\alpha\nu}-D_{\nu\alpha\mu}).
$$
The trace $g^{\alpha\mu}B_{\alpha\mu}$ vanishes because its inner products with all $P_\nu$ vanish by conservation of the residual stress derivative. Also $B_{\alpha\mu}\cdot P_\nu+P_\mu\cdot B_{\alpha\nu}=D_{\alpha\mu\nu}$.

Choose four real classical solution profiles $u_a$ with values zero, gradients $P_\mu$ and covariant Hessians $B_{\alpha\mu}$ in their four components at $p$. These are legitimate Klein–Gordon data. The spatial and mixed derivatives are freely specified by the Taylor coefficients of $q,v$ after accounting for the connection. The remaining normal derivative is fixed exactly by the trace constraint since the values vanish. Give the data compact support in the chart, correcting moments off the point to make both initial data of each solution orthogonal to every probe. The sum of their classical stresses and first derivatives supplies exactly the residual, since the mass terms and their first derivatives vanish at $p$.

### Step C. Use the same quantum field for all four profiles

Let $Q_a$ be the positions of the four reserved modes. With $u_a$ now denoting the classical solutions, put

```math
 F^{\rm lin}_a=v(u_a|_\Sigma)-q(\partial_t u_a|_\Sigma),\qquad
 G_{\rm lin}=\sum_a Q_a F^{\rm lin}_a .
```

Use the linear canonical transformation generated by this quadratic expression, with infinitesimal action $`i[G_{\rm lin},\,\cdot\,]`$. It acts on a finite symplectic block, commutes with the probes and fixes the $Q_a$. On the field in the chart at the slice it adds $\sum_a Q_a u_a$ and similarly for velocity. Higher commutators there vanish since the $Q_a$ are fixed and the reserved profiles are supported elsewhere. The conjugate variables of the reserved modes change, ensuring the full transformation preserves commutators. The wave equation gives the same addition for the required derivatives at $p$. Initially the $Q_a$ are independent of the field in that chart with unit covariance. Consequently the two-point change locally is $\sum_a u_a(x)u_a(y)$. Point splitting adds exactly the stresses of Step B. The final state is still centered, pure, Gaussian and Hadamard. This completes the construction.

This argument even works for any **finite set of distinct points on one slice**, with separately prescribed conserved first derivatives. Use disjoint charts and reserve four modes per point in a remaining open set. Each canonical transformation fixes the observables local to the other charts, so their two-point functions on those charts remain unchanged. The construction is allowed to depend on the number and positions of the points, and gives no uniform energy or smoothness estimates as that number grows.

## 7. What this changes for the gravity test

For a differentiable local stress law $T=F(g,\mathrm{Riemann})$ with the matched metric data of §4, the only possible differing normal curvature rates come from $L$. If the raw Cauchy correlation changes are smooth as in §1, equation (2) forces $L=0$ for minimal coupling. The law would then require identical stress rates. **One cannot transplant the smooth fixed-metric preparation unchanged to two such self-consistent histories with different rates.**

The original pressure test only asks that the initial stress and specified metric data match. It allows geometry-dependent singular parts in the two states. Section 6 now gives an exact **pointwise** result for a minimally coupled field. Pick any finite collection of smooth geometries agreeing through the second normal derivative on the patch, with arbitrary changes $L$ at $p$. For each set the target stress and derivative equal to the value and derivative of $(G+\Lambda g)/\kappa$, $\kappa\ne0$. Conservation follows from the contracted Bianchi identity. The states of §6 realize these data, with the same finite probe statistics. The initial stresses and spatial derivatives match. The normal rate differences are zero in the normal row and $`(L-h\mathrm{tr}_h L)/(2\kappa)`$ in the spatial block. This is an invertible map of the six entries. Thus even the differentiated semiclassical equation can be satisfied at the sampled events. Each state uses its own metric's singularities, as required by §4.

There is also a way to impose the constraints on a whole slice, under a symmetry restriction. This uses a different construction.

## 8. Matching the equation through first order on a whole torus

**Reading guide.** Sections 8–11 separate the first derivative, any finite order, all orders and a counterexample to inferring evolution from them. A separate [interval argument](Interval.md) builds different states to meet the equation for a positive duration.

Use one massless minimally coupled field on spatial three-tori of periods $2\pi$. Consider a **finite family** of prescribed smooth metrics $g=-dt^2+h_{ij}(t)dx^i dx^j$ on collars, with
$$
 h(0)=I,\qquad \dot h(0)=2I,\qquad \ddot h(0)=I,
 \qquad h^{(3)}(0)\ \text{arbitrary in each member}.
$$
Choose $\Lambda=0$ and a fixed conserved covariant stress prescription independent of $\kappa$. For every sufficiently small common $\kappa>0$ there are pure centered homogeneous Hadamard states such that
$$
 G-\kappa\langle T\rangle=0,\qquad
 \partial_t(G-\kappa\langle T\rangle)=0
 \quad\text{everywhere on } t=0. \tag{4}
$$
The statistics of any preassigned finite list of Fourier modes can be kept identical across the family. In particular one can choose six independent changes of $h^{(3)}(0)$, giving all six independent spatial stress rates as differences. This statement is exact to the displayed order for the field with **all modes present**.

**Reference states.** Use translation and spatial inversion invariant pure Hadamard Gaussian states. Here is one existence argument. Start with the pure pseudodifferential covariance $C$ of §5, in canonical $(q,v)$ variables. Average its symmetrized covariance over the compact group of translations and inversion, taking the Gaussian state with that averaged covariance. The change is smoothing. Indeed the isometries preserve the Hadamard singularity and the smooth remainder can be averaged on a compact collar, or equivalently all homogeneous symbol orders are invariant by the uniqueness of the Riccati symbol. For $J$ the canonical commutator matrix, purity before averaging gives $CJC=J/4$ as an operator identity. It follows either from the pure projector in §5 or the one-particle representation. Products with the smoothing remainder are smoothing. The averaged covariance is diagonal in real sine and cosine modes, with identical two-by-two matrices for the two partners. Its mode determinants therefore differ from $1/4$ by a rapidly decreasing sequence. Divide each mode covariance by twice the square root of its determinant. Entries were at most polynomially growing by their operator orders, so the correction remains smoothing. The resulting positive covariances are pure mode by mode and give a pure Gaussian state by the direct sum of the one-particle spaces. Choose any common pure covariances for the finitely many specified modes, including both partners of any selected wavevector.

**What remains after removing twelve mode pairs.** Let $n$ run over the six vectors of §3 with $L=1$. Select modes $k=Nn$ and $k=2Nn$ with a positive integer $N$ large enough to avoid the specified list. Work with the trace reversal $\mathcal R$ of §6. On the slice
$$
 \mathcal R(G/\kappa)=\mathrm{Ric}/\kappa
 =\tfrac{3}{2\kappa}\mathrm{diag}(1,1,1,1).
$$
Indeed the three initial expansion rates are one with derivatives $-3/2$. Subtract from this target the renormalized trace-reversed stress of the reference **less** the ordinary contributions of the selected modes. Subtract the corresponding time derivatives as well. The retained terms are finite for each fixed $N$ and metric, independent of $\kappa$. Denote the remaining required spatial block, its coordinate derivative and the normal-normal entry by $X,Y,Z$. All mixed components vanish by inversion symmetry. There are unique coefficients
$$
 X=\sum_n x_n nn^T,\qquad Y=\sum_n y_n nn^T .
$$
Since $\sum_n nn^T=4I$, at fixed $N$ we have
$$
 \kappa x_n\longrightarrow 3/8,\qquad
 \kappa y_n\longrightarrow d_n,\qquad
 \kappa Z\longrightarrow 3/2
 \quad(\kappa\downarrow0),
$$
where $d_n$ are the coefficients of $`\partial_t\mathrm{Ric}_{ij}(0)`$ and are independent of $N$. In particular $x_n>0$ for sufficiently small $\kappa$.

**Exact adjustment.** Put $r=2/V_0$. For a sine–cosine pair with single-oscillator covariance entries $a,c,b$ in the order $qq,qv,vv$, its contributions to $X,Y,Z$ are $`ra kk^T,\,2rc kk^T,\,rb`$. This uses the massless minimally coupled trace reversal, and spatial coordinate components, so no orthonormal frame derivative enters $Y$. For each $n$, assign the two pairs at $Nn,2Nn$ the entries
$$
 a_1=\frac{x_n}{2rN^2},\qquad a_2=\frac{x_n}{8rN^2},\qquad
 c_1=\frac{y_n}{2rN^2}+\lambda_n,\qquad c_2=-\lambda_n/4,
 \qquad b_i=\frac{1/4+c_i^2}{a_i}.
$$
These are positive pure covariances and meet $X,Y$ for all real $\lambda_n$. At $\lambda_n=0$ the supplied normal-normal entry is
$$
 Z_0=\sum_n\left(\frac{5r^2N^2}{2x_n}+\frac{y_n^2}{2N^2 x_n}\right).
$$
First take $N$ sufficiently large that $\sum_n 4d_n^2/(3N^2)<3/2$ for every metric in the finite family. Then take $\kappa$ sufficiently small. The limits above give $`Z_0<Z`$. Vary just one $\lambda_n$ from zero toward positive infinity. The normal entry is continuous and unbounded above, so it takes the exact value $Z$. Only finitely many modes have been replaced on each metric. The reference singularities are preserved.

This matches the full initial stress and the derivative of its trace-reversed spatial block. To check the remaining derivative, set $U=\mathcal R(\langle T\rangle-G/\kappa)$. It vanishes everywhere on the slice, $\dot U_{ij}=0$, and the mixed block vanishes identically. Conservation of $\mathcal R U$ gives $`\partial_t(\mathcal R U)_{00}=0`$ there. This is $\dot U_{00}/2=0$. Thus (4) holds everywhere on the slice. There is no conflict with (2), since the unselected high modes of different reference states need not share a smooth difference across metrics.

**Boundary of the result.** The metrics in (4) are prescribed and the states are tailored to them. The proof gives a residual $O(t^2)$ for each smooth history. It provides no assertion of vanishing residual for $t\ne0$, no uniform bound as the wave numbers grow, and no controlled value of the coupling in laboratory units. A genuine evolution requires solving the coupled equations on an interval. Geometric terms can involve fourth metric derivatives and need separate treatment across backgrounds. See [Juárez-Aubry et al. on the semiclassical initial value problem](https://arxiv.org/abs/2205.11671) and [their Cauchy-surface stress calculation](https://arxiv.org/abs/2406.01498). The pointwise and homogeneous constructions address initial compatibility. Neither supplies that missing evolution theorem.

[The independent checks](../../collection/Quantum-Initial/fields.py) exercise the finite covariance construction, ranks, direction reconstruction and a homogeneous symbol recursion using exact arithmetic. The continuum arguments above are mathematical derivations for review, with no experimental test or formal proof assistant certification claimed.

## 9. Matching any prescribed finite number of time derivatives

**Result.** For the same finite family of smooth metrics, prescription and finite list of protected Fourier modes as in §8, fix any integer $m\ge 1$. For all sufficiently small common $\kappa>0$, one can choose pure centered homogeneous Hadamard states, one per metric, such that

```math
 \boxed{\partial_t^j(G-\kappa\langle T\rangle)\big|_{t=0}=0
        \quad\text{on the whole torus for every }0\le j\le m.} \tag{5}
```

Here $m$ counts derivatives. The field is still massless. The states, wave numbers and upper bound for $\kappa$ can depend on $m$. Different wavelengths allow independent adjustments of successive derivatives while keeping a positive pure covariance for each oscillator.

### Scaled mode data

As in §8 remove the ordinary contributions of selected pairs from the reference stress. Multiply the remaining targets for the replacement pairs by $\kappa$, so the leading geometric target is now $\mathrm{Ric}$. Resolve the residual spatial block in the six fixed coordinate dyads $nn^T$ of §8 at each derivative order. For one direction denote its scalar targets by $x,y,w,\ldots$ at orders $0,1,2,\ldots$. Assign to this direction one sixth of the total scaled residual normal-normal entry, denoted by $z$. Thus for any fixed selection of pairs, as $\kappa\downarrow0$,
$$
 x\longrightarrow 3/8,\qquad z\longrightarrow 1/4.
$$
The higher spatial targets tend to finite coefficients of the corresponding derivatives of $\mathrm{Ric}$, independent of the selected frequencies. This follows from smoothness of the fixed reference stress, even though its derivatives after removing modes need not be bounded uniformly in the mode numbers.

For a pair with wavevector $L n$, set
$$
 A=\kappa r L^2 a,\qquad B=\kappa r b,\qquad C=\kappa r L c,
 \qquad C=\pm\sqrt{AB-(\kappa r L)^2/4}.
$$
Here $r=2/V_0$ and $a,b,c$ are the initial covariances of §8. With positive $A,B$ and a positive radicand, either sign gives a pure positive covariance. Let $U(t)$ denote the coefficient of $nn^T$ in the scaled trace-reversed spatial contribution from this pair. Each oscillator obeys
$$
 \ddot q+\Theta\dot q+L^2(n^T h^{-1}n)q=0.
$$
Since $|n|^2=2$ and $\Theta(0)=3$, differentiating the position variance gives
$$
 U(0)=A,\qquad \dot U(0)=2LC,\qquad
 \ddot U(0)=2L^2(B-2A)-3\dot U(0).
$$
The normal-normal contribution at zero is $B$. Inversion symmetry kills the mixed entries throughout. If $E=\mathcal R(\langle T\rangle-G/\kappa)$ vanishes through order $j-1$ on the slice, differentiating conservation of $\mathcal R E$ exactly $j-1$ times gives $`\partial_t^j(\mathcal R E)_{00}=0`$ there. With $\partial_t^j E_{ij}=0$ this says $\partial_t^j E_{00}/2=0$. This proves the remaining equations by induction.

### An explicit second-order adjustment with twelve pairs

Take two pairs per direction at $L=N,2N$. Set

```math
 \begin{aligned}
 A_1&=(1-\delta)x,\quad A_2=\delta x,\\
 B_2&=\big[2x(1+3\delta)-z+(w+3y)/(2N^2)\big]/3,
 \qquad B_1=z-B_2.
 \end{aligned}
```

Choose the positive sign of $C_1$ and the negative sign of $C_2$. These formulas fix the spatial and normal entries and the combination $\ddot U+3\dot U$ summed over the two pairs. It suffices to solve $C_1+2C_2=y/(2N)$.

In the successive limits $\kappa\downarrow0$ at fixed $N$ and then $N\to\infty$, one has $B_1/x\to 2/9-2\delta$ and $B_2/x\to 4/9+2\delta$. They stay strictly positive throughout $1/100\le\delta\le1/10$. In these limits the sign of $(C_1+2C_2-y/(2N))/x$ at either endpoint is the sign of
$$
 (1-\delta)(2/9-2\delta)-4\delta(4/9+2\delta).
$$
It is positive at the left endpoint and negative at the right. Thus choose a sufficiently large integer $N$ avoiding protected modes, then $\kappa$ small enough for all radicands to stay positive and both endpoint signs to persist in every direction and metric. Continuity gives the desired solution independently in each direction. The residual is now $O(t^3)$, using the same number of adjusted pairs as §8.

### The construction for every finite order

Write $p=\lfloor m/2\rfloor$. Use $2(p+1)$ pairs per direction. Introduce $\tau=Nt$, $L=N\lambda$, and consider the scaled target vector consisting of $x,z$ and the spatial derivatives of orders $1,\ldots,m$ divided by $N^j$ at order $j$. Its limit is $(3/8,1/4,0,\ldots,0)$ in the same successive limits as above.

For the mode calculation, treat $1/N$ and $\kappa N$ temporarily as independent parameters near zero. In $\tau$ the oscillator equation has friction $\Theta(\tau/N)/N$ and squared frequency $\lambda^2 n^T h(\tau/N)^{-1}n$. Its initial position and $\tau$-velocity, both multiplied by $\sqrt{\kappa r} L$, have covariance entries $A,\lambda C,\lambda^2 B$. Therefore every fixed finite list of derivatives of $U$ at zero is smooth in those parameters, $\lambda,A,B$ on a fixed sign branch with positive radicand. At the limiting parameters zero, putting $\theta=\sqrt2\lambda\tau$, the coefficient becomes
$$
 U_{\rm lim}(\tau)=A\cos^2\theta+\sqrt2 C\sin\theta\cos\theta
                  +\tfrac12 B\sin^2\theta,\qquad C=\pm\sqrt{AB}.
$$
Consequently the limiting system, after dividing rows by nonzero constants, is

```math
 \begin{aligned}
 \sum A&=3/8,\qquad \sum B=1/4,\\
 \sum \lambda^{2j}(B-2A)&=0 &&(1\le j\le p),\\
 \sum \lambda^{2j+1}C&=0 &&(0\le j\le\lfloor(m-1)/2\rfloor).
 \end{aligned} \tag{6}
```

**Positive regular solution.** Temporarily allow the two frequencies at a node $i$ to coincide, $\lambda_{i,+}=\lambda_{i,-}=\sqrt{s_i}$, where $s_0,\ldots,s_p$ are distinct and positive. This is an auxiliary system only. At each node split positive totals $A_i,B_i$ equally into two contributions with opposite signs of $C$. All odd rows vanish. Solve for $D_i=B_i-2A_i$ by

```math
 \sum_{i=0}^p s_i^j D_i=-\tfrac12\,\mathbf 1_{j=0},\qquad 0\le j\le p.
```

The Vandermonde matrix is invertible. For $p\ge1$, take $s_0$ small with the other nodes fixed. The solution tends to $(-1/2,0,\ldots,0)$ as $s_0\to0$. Choose $A_0=5/16$, $A_i=1/(16p)$ for $i>0$. Then $B_i=2A_i+D_i$ are all positive for sufficiently small positive $s_0$. For $p=0$ take the totals $3/8,1/4$ directly.

The derivative of the output vector with respect to the individual $A,B$ has full row rank. Varying node totals with the equal split maintained varies $\sum A$ and all $p+1$ moments of $D$ freely by Vandermonde inversion. This also varies $\sum B$ since $\sum B=2\sum A+\sum D$. The odd rows stay zero. Varying $A$ oppositely within a node leaves these totals fixed and varies that node's sum of $C$ with nonzero derivative $\sqrt{B_i/A_i}$. The odd rows therefore have a separate full-row-rank matrix with columns proportional to $\sqrt{s_i}(1,s_i,s_i^2,\ldots)^T$.

**Return to physical modes.** Fix all but an invertible square set of input variables. The implicit function theorem gives solutions for all sufficiently small changes in the target vector, frequencies and the two parameters, retaining positive $A,B$ and positive radicands. First split the coincident frequencies into distinct nearby positive rational $\lambda$ values. Take $N$ sufficiently large and divisible by their denominators that all wavevectors are allowed, avoid the protected list and put the $\kappa\downarrow0$ target within the required neighborhood. Finally take $\kappa$ sufficiently small at that fixed $N$, controlling both $\kappa N$ and every scaled reference subtraction. The choices can be made common to all six directions and the finite family of metrics. Only distinct integer modes occur in the resulting states. The finitely many replacements preserve the reference Hadamard property. This proves (5).

**What this settles.** Every fixed finite test of these derivatives on the entire initial slice can be passed even with arbitrary higher metric derivatives prescribed in advance. Thus such matching alone has little power to select a history in this regime. For each fixed construction, smoothness gives a residual $O(t^{m+1})$. Taking $m$ to infinity inside that estimate is unjustified. Section 10 gives a separate argument for a single state at fixed coupling.

[Exact checks](../../collection/Quantum-Initial/fields.py) verify the second-order signs, positivity, limiting moments and ranks for example orders through 24. The arbitrary-order conclusion uses the written argument.

## 10. One state matching all time derivatives at fixed coupling

Section 9 used finitely many modes for each order. A different construction avoids needing its estimates uniformly in $m$. It uses infinitely many adjustments whose **total Cauchy covariance change is smooth**.

**Claim.** Under the hypotheses of §8 there is a common $`\kappa_*>0`$ such that for every fixed $`0<\kappa<\kappa_*`$ one can choose one pure centered homogeneous Hadamard state per prescribed metric for which (5) holds for every $j\ge0$. The protected mode statistics still agree across the family. The conclusion concerns all derivatives at one time. It does not establish the equation at any other time.

**Regular start.** Use the general construction of §9 at $m=1$. The full row rank there persists under the small perturbations in that proof. Choose a square set of covariance parameters with invertible derivative for the constraints already fitted, namely the initial normal values per direction and the spatial values and first derivatives of the scaled trace-reversed stress. Keep the initial normal budgets of §9. For each new pair count only the change from the same full reference state of §8, assigning the initial normal change to its direction's budget. The targets then stay fixed at every subsequent stage. Fix $\kappa$ in the resulting interval and treat each metric separately.

**One more order.** Suppose the spatial targets through order $j-1$ and the initial normal budgets have a regular solution using finitely many replacements, $j\ge2$. Take one unused wavevector $L n$ for every direction, with $L$ an arbitrarily large integer. In §9 notation the unmodified reference data satisfy

```math
 \frac{A}{L}\to a_*=\frac{\kappa r}{2\sqrt 2},\qquad
 \frac{B}{L}\to 2a_*,\qquad
 \frac{C}{L}\to 0 .
```

Indeed the principal symbols in §6 at $|\zeta|=\sqrt2L$ give $a\sim1/(2\sqrt2 L)$, $b\sim\sqrt2 L/2$ and $c=O(L^{-1})$ in the normalized Fourier basis. The reference is translation invariant and the corrections in its construction are smoothing.

For each direction use an independent real parameter $u$ and put $\eta=uL^{-j-1}$. Make the following changes to its reference modes, identical on both partners,

```math
 (A',B',C')=
 \begin{cases}
 (e^\eta A,e^{-\eta}B,C),& j\text{ even},\\
 (A,B+2\eta C+\eta^2 A,C+\eta A),& j\text{ odd}.
 \end{cases}
```

Both transformations preserve positivity and $AB-C^2$. The vectors $L^j(A'-A,B'-B,C'-C)$ converge to $`u(a_*,-2a_*,0)`$ and $`u(0,0,a_*)`$ respectively, together with their first $u$ derivatives on bounded parameter sets.

The spatial time derivative of order $k$ of this change equals $L^{k-j}$ times the order-$`k`$ derivative in $\tau=Lt$ of the mode response to the last scaled vector. This follows from linearity of covariance evolution. For each fixed $k$, the response operator converges to the oscillator in §9 with $\lambda=1$ by smooth dependence of the finite derivative recursion on $1/L$. For $`k<j`$ the change tends to zero. At $k=j$ the limiting response is the $`j`$th derivative at zero of

```math
 u a_*\cos(2\sqrt2\tau)\quad (j\text{ even}),\qquad
 \frac{u a_*}{\sqrt2}\sin(2\sqrt2\tau)\quad(j\text{ odd}).
```

In either case the derivative is a nonzero constant times $u$. The initial normal contribution changes by $O(L^{-j})$.

**Regularity persists.** Write $v$ for the old square set of variables and $u$ now for the six new ones. Subtract the prescribed targets from every row. The enlarged equation map converges in $C^1$ on compact parameter neighborhoods to
$$
 (v,u)\longmapsto\big(F(v),H(v)+D u\big),
$$
where $F(v_0)=0$ with invertible derivative at the previous solution, $H$ is the old order-$`j`$ residual, and $D$ is diagonal and invertible by the two derivative formulas. Thus the limit has a regular zero at $(v_0,-D^{-1}H(v_0))$. Its second coordinate is finite for this step, however large. For every sufficiently large integer $L$, the actual map has a regular zero converging to this one. For example let $P$ be the inverse derivative of the limit there. Subtract $P$ times the actual equation map from the identity. On a sufficiently small closed ball about the limiting zero the derivative norm is below $1/2$ for all sufficiently large $L$, and the displacement of the center tends to zero. This gives an interior fixed point by contraction and invertibility of the derivative of the equation map there. The ball can lie inside the old positivity domain. The enlarged square set of variables is available for the next step.

**Control of the infinite sequence.** Equip triples of initial symmetrized covariance kernels with the maximum of the suprema of all coordinate derivatives in both spatial arguments of total order at most $d$, for $qq,qv,vv$. Denote this norm by $`\|\cdot\|_{C^d}`$. For each fixed step $j$, changes of the raw coefficients $a,c,b$ in a new pair are $O(L^{-j-2}), O(L^{-j-1}), O(L^{-j})$, respectively, by the scaled limits with $\kappa$ fixed. The normalized trigonometric profiles cost at most a constant times $L^d$ in this norm. The new pairs together therefore cost $O(L^{-1})$ in $C^{j-1}$. Changes to older modes also tend to zero in this norm because there are only finitely many and their parameters tend to the previous solution. After solving the step choose $L$ large enough that the **entire change**, including all retunings, has norm below $2^{-j}$ in $C^{j-1}$. No uniform bound in $j$ on the chosen frequencies or the inverse derivatives is needed.

The series of differences then converges in every fixed $C^d$ to a smooth Cauchy kernel change. Every finite list of Fourier covariances converges entrywise. Each limiting real mode has a positive semidefinite covariance of determinant $1/4$ by continuity, hence is positive definite and pure. Translation and inversion symmetry and independence between distinct real modes persist. These covariances give a pure Gaussian state on the whole field. Indeed the direct sum of the pure one-mode one-particle maps is defined on smooth smearings by polynomial growth of the covariance entries, and its real range contains the finite-support vectors, which are dense. Propagation of the smooth Cauchy difference in both variables gives a smooth bisolution, so the state is Hadamard.

**Passing the equations to the limit.** On this fixed background each finite-order derivative of the stress difference on the initial slice is a continuous function of the smooth Cauchy differences. Point splitting uses finitely many derivatives followed by restriction to coincidence. Any extra normal derivatives reduce to finite spatial derivatives and smooth coefficients by repeated application of the wave equation. All geometric subtraction terms are unchanged. Each fitted order holds at every subsequent finite stage, hence at the limit. The remaining normal derivatives follow from the conservation argument in §9. This completes the proof.

**Why time still matters.** In this class of geometries, even the entire list of time derivatives of the semiclassical equation evaluated on a slice need not pick out the higher derivatives of the metric. Arbitrarily short wavelengths and arbitrarily small covariance changes were essential to the argument. No analytic or uniform frequency bound was imposed. The residual for the single resulting state is flat at zero, which means $O(t^k)$ for each fixed $k$. A smooth function such as $e^{-1/t^2}$ extended by zero at $t=0$ has this property too. The proof gives neither vanishing on a time interval nor a nonzero residual for a particular constructed state. One needs additional information to decide evolution. Analyticity of the metric alone would leave the regularity of the state-dependent stress to be established.

[The finite checks](../../collection/Quantum-Initial/fields.py) also verify the limiting derivative factors of both adjustments. The convergence and existence arguments here are written proofs for review.

## 11. A counterexample to inferring evolution from all initial derivatives

The construction can be made to **fail the equation on every right neighborhood of the slice**, with a specific component changing sign infinitely often. This shows why checking all the initial derivatives in §10 cannot certify evolution for smooth states.

**Statement.** Keep the hypotheses and fixed sufficiently small positive coupling of §10. Write
$$
 S=G-\kappa\langle T\rangle,\qquad E=\mathcal R S.
$$
For each metric there is a pure centered homogeneous Hadamard state with the same protected statistics as before, satisfying
$$
 \partial_t^k S(0)=0\quad(k=0,1,2,\ldots),\qquad
 (-1)^j S_{12}(t_j)>0\quad(j=1,2,\ldots)
$$
for some strictly decreasing sequence $t_j\downarrow0$. Homogeneity makes these statements valid at every point of the torus. The component $12$ is in the fixed spatial coordinates of §8.

**Uniform control of the effect at positive times.** Fix a compact forward collar $[0,T]$ of the slice. For a real solution of the mode equation with $H_n(t)=n^T h(t)^{-1}n$, its positive energy function obeys
$$
 \mathcal E=\dot q^2+L^2 H_n q^2,\qquad
 \dot{\mathcal E}=-2\Theta\dot q^2+L^2\dot H_n q^2,\qquad
 |\dot{\mathcal E}|\le C_T\mathcal E .
$$
The bound is uniform in $L$ since $H_n$ is bounded away from zero and there are only six directions. Thus the linear propagator of $(Lq,\dot q)$ has uniformly bounded norm on this collar. The covariance difference evolves by that propagator on both sides. The spatial and normal entries of the scaled trace-reversed stress difference are bounded throughout by a constant times $|\Delta A|+|\Delta B|+|\Delta C|$, and the mixed entries vanish by symmetry. Trace reversal back to $S$ costs another bounded factor. The subtraction terms are unchanged. In particular a new order-$`k`$ adjustment of §10 costs $O(L^{-k})$ in the uniform norm of $S$ on this collar. Retuning finitely many older parameters by amounts tending to zero also costs arbitrarily little there.

**Two operations per stage.** Start with the regular solution through order one in §10 and let $t_0=T$. At stage $j\ge1$ suppose the equation is matched through order $j$, with an invertible derivative for the finite constraints as there.

1. Use fresh high frequencies and the order-$`(j+1)`$ adjustment to keep all constraints through $j$ and impose the temporary spatial target
$$
 \partial_t^{j+1} E_{ab}(0)=(-1)^j n_a n_b,\qquad n=(1,1,0).
$$
   The argument in §10 permits any finite spatial target in this extra row block. It only changes the finite value of $H(v_0)$ there. The original residual $S_{12}$ has the same derivative of order $j+1$ because $`S=E-\tfrac12g\mathrm{tr}_g E`$, $h_{12}(0)=0$ and all lower derivatives of $E$ vanish. Taylor's formula therefore gives a time $`0<t_j<t_{j-1}/2`$ with the desired sign. Record its strictly positive magnitude $b_j=|S_{12}(t_j)|$ at this stage.
2. Freeze the new parameters. The old square derivative for the orders through $j$ is still invertible. Indeed the retunings can be arbitrarily small and different pairs contribute additively to the constraints. Use a second set of fresh frequencies at order $j+1$ to set the entire spatial derivative of this order to zero while keeping the lower constraints and initial normal budgets fixed. The enlarged square derivative from this second operation is invertible through $j+1$, as required for the next stage. Conservation supplies the remaining normal derivatives. The frequencies in this operation can be chosen **after** $t_j,b_j$ have been fixed.

In each operation of stage $j$, demand a change below $2^{-j-1}$ in the $C^j$ norm of the Cauchy kernels. This is possible by the estimates for order $j+1$ in §10. Also, for every already recorded $t_i,b_i$, demand a uniform change in $S_{12}$ below $2^{-(j-i+3)} b_i$. There are only finitely many demands when a frequency is selected, and the uniform estimate above permits all of them. The first operation of stage $i$ precedes recording $b_i$. Even counting two later operations per stage from $i$ onward bounds the total subsequent change at $t_i$ by $b_i/2$.

**Limit.** The same smooth convergence, purity and continuity arguments as in §10 apply. Each fixed derivative vanishes at every sufficiently late stage. The limiting state retains at least half of every recorded signed magnitude, so the displayed alternating inequalities hold. Continuity gives a zero of $S_{12}$ between every consecutive pair of recorded times. There is no open forward time interval starting at the initial slice on which the equation holds for this state.

This is a restriction on a method of inference. It does not exclude a different state or a different metric satisfying the coupled equation on a time interval. The construction deliberately uses unbounded frequencies and allows the preserved magnitudes to be arbitrarily small. It supplies no positive lower bound on a signal observable at finite resolution.
