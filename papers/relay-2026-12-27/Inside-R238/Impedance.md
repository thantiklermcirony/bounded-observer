# Can the clock change a wave speed and keep the same vacuum?

**Daniel John Murray · The Bounded Observer · R238 · Analytical draft for independent review**

[Guide](README.md) · [Calculation](impedance.py) · [Numerical checks](impedance.txt)

When a detector hand changes the propagation speed of a field, does the observer also have to prepare a different quantum state of the empty apparatus? In a homogeneous quadratic model the answer depends on impedance. In three spatial dimensions there is a second obstruction even with matched impedance. Its leading cost measures a difference of curvatures.

## 1 · Main result

Use one massless scalar on a flat spatial torus of side $2\pi$ with a common canonical coordinate and momentum. Remove the zero mode and cut off wave numbers above $\Lambda$. A matched instrument setting $v(x)>0$ has Hamiltonian

```math
 H_v=\frac12\int v(x)\big(\pi^2+|\nabla\phi|^2\big)\,d^3x .
```

The field normalization uses orthonormal modes for the ordinary coordinate volume. The scalar action before cutting off has effective interval $v(x)^2dt^2-dx^2$. Thus $v$ is the local propagation speed in this chart. Assume smooth positive profiles fixed as the cutoff grows. The bare time and the spatial geometry are supplied. These are models of the field seen by two static settings of an instrument. The effective intervals need not be solutions of any gravitational field equation.

Let $E_v$ be the ground energy of $H_v$. Allow the observer to prepare **any one common state** $\rho$ of the field, even a mixed state depending on the cutoff. Define

```math
 M(v,w)=\min_\rho\mathrm{Tr}\,\rho\big(H_v-E_v+H_w-E_w\big).
```

Half this quantity is the best mean excess energy for equally likely settings when the state must be the same at both. Let $`Q(U)=3(\mathrm{tr}\,U)^2+\mathrm{tr}(U^2)`$ on real symmetric matrices and $K_v=\nabla^2 v/v$ with the Hessian in the supplied spatial metric. Then

```math
 \boxed{\displaystyle
 \lim_{\Lambda\to\infty}\frac{M(v,w)}{\hbar\log\Lambda}
 =\frac1{960\pi^2}\int\frac{vw}{v+w}\,Q(K_v-K_w)\,d^3x .}
```

**A common state with bounded excess energy in both settings exists at arbitrarily high cutoff exactly when the two speed profiles are proportional.** Indeed a zero coefficient implies $\Delta v/v=\Delta w/w$, so $\mathrm{div}(w^2\nabla(v/w))=0$. Multiply by $v/w$ and integrate on the torus. The ratio is constant. Conversely $H_v=cH_w$ for a constant ratio $c$ and the two ground states agree exactly. If the settings agree outside a detector and differ somewhere inside it, the constant-ratio escape is gone.

The obstruction can coexist with vacuum overlaps bounded away from zero. It concerns energy in rare high-frequency excitations. It survives any additive energy subtraction performed consistently in each branch. It leaves open branch-conditioned preparation, sufficiently gentle switching and material dispersion.

## 2 · What matching means

In a frozen frame write the kinetic and spatial Lagrangian coefficients as $C,D>0$. The linearized field speed is $v=\sqrt{D/C}$ and the oscillator impedance here is $Z=\sqrt{CD}$. With a fixed reference impedance $Z_0$, absorb $Z_0$ into the canonical fields. The two coefficients of the Hamiltonian then read $a=Z_0/C$ and $b=D/Z_0$. They agree precisely at $Z=Z_0$. The classical R237 hand responds at leading order to the derivative of the log speed. That derivative can be nonzero even at constant $Z$.

For homogeneous coefficients, a mode of wave number $r$ has frequency $vr$ and ground wavefunction proportional to $\exp[-(Z/Z_0)r q^2/(2\hbar)]$. Put $s=\tfrac12\log(Z/Z_0)$. The overlap of the new and old vacua is $(\cosh s)^{-1/2}$ per real oscillator. The old vacuum has excess energy $\hbar v r\sinh^2s$ in the new setting. Both follow by Gaussian integration. Matching exactly preserves the vacuum at any positive speed. For a dispersive diagonal family the product overlap stays positive precisely when $\sum_j s_j^2<\infty$, since $\log\cosh s\sim s^2/2$ at zero. A uniform energy bound is precisely $\sum_j v_jr_j\sinh^2 s_j<\infty$ at fixed $\hbar$. A fixed mismatch repeated at every frequency fails both tests.

In the matched case $C=Z_0/v,\ D=Z_0v$ the homogeneous Hamiltonian is just $vH_1$. Even time-dependent homogeneous $v(t)$ only changes the accumulated evolution parameter. The zero-point energy scales too. If the setting is coherent, a relative phase from that term is physical unless there is a specified compensation or a comparison in which it cancels. Subtracting a branch-dependent number without modelling the corresponding change in the clock Hamiltonian could supply a reference by hand. The excess-energy bounds below are invariant under such shifts.

## 3 · Finite matrices and the cost of a mismatch

Here and below the cutoff restricts the displayed quadratic Hamiltonian to its retained coordinates. Matrix inversion before and after restriction need not agree. Work first in arbitrary spatial dimension $d$. Write

```math
 H=\tfrac12(p^T A p+q^T B q),\quad
 \Omega_{kk}=|k|,\quad
 A_{kl}=\widehat a(k-l),\quad B_{kl}=k\cdot l\,\widehat b(k-l)
```

for $0<|k|,|l|\le\Lambda$. Hats use the normalized spatial average. The real sine and cosine basis has been complexified unitarily to display the matrices. A trace counts one real degree of freedom for each listed integer momentum. All coefficients are smooth, bounded above and bounded strictly away from zero. Thus $A$ is comparable to identity and $B$ to $\Omega^2$ as forms, uniformly in the cutoff.

The positive width $P$ satisfies $PAP=B$, equivalently

$$
 P=A^{-1/2}(A^{1/2}BA^{1/2})^{1/2}A^{-1/2}.
$$

Completing the Hamiltonian as a positive square in $p-iPq$ gives the ground energy $`\hbar\,\mathrm{Tr}(AP)/2`$ and a Gaussian with width $P$. A real Gaussian of width $X$ costs excess energy

```math
 \frac{\hbar}{4}\mathrm{Tr}\, A(P-X) X^{-1}(P-X).
```

This follows from its covariances $\hbar X^{-1}/2,\hbar X/2$. In particular write $\mathcal D(H)$ for the excess at $X=\Omega$, the bare vacuum. Define $U=P-\Omega$ and $L=B-\Omega A\Omega$. Since $P^2$ is comparable to $\Omega^2$, $P$ is comparable to $\Omega$ by square-root monotonicity. The minimum total excess for $H_1$ and $H$ is attained at the ground state of their sum. Its width is again comparable to $\Omega$. Applying the excess formula to each term and using the squared triangle inequality gives

```math
 c\hbar\|U\Omega^{-1/2}\|_2^2
 \le \min_\rho\langle H_1-E_1+H-E\rangle_\rho
 \le\mathcal D(H)\le C_*\hbar\|U\Omega^{-1/2}\|_2^2
```

with cutoff-independent positive constants. Subscript 2 denotes Hilbert–Schmidt norm. The absolute overlap of the two vacua has negative logarithm comparable to $`\|\Omega^{-1/2}U\Omega^{-1/2}\|_2^2`$. To see this, whiten the bare Gaussian and diagonalize $\Omega^{-1/2}P\Omega^{-1/2}$. Each eigenvalue $\lambda$ contributes $\tfrac12\log\cosh(\tfrac12\log\lambda)$, comparable to $(\lambda-1)^2$ on the uniform compact positive spectral range.

If $a\ne b$, pick a Fourier component $h$ at which they differ. Along $k=l+h$ with both momenta of order $\Lambda$,

$$
 L_{kl}=|k||l|\left(\frac{k\cdot l}{|k||l|}\widehat b(h)-\widehat a(h)\right)
$$

has magnitude bounded below by a positive multiple of $\Lambda^2$ for all sufficiently large cutoffs. There are order $\Lambda^d$ such entries. But $L=P A U+ U A\Omega$, so $`\|L\|_2\le C_*\Lambda\|U\|_2`$. Hence $`\|U\|_2^2`$ has order $\Lambda^{d+2}$, with the upper bound immediate from $`\|U\|=O(\Lambda)`$ and the mode count. The two energy costs above have order $\hbar\Lambda^{d+1}$ and the negative log overlap has order $\Lambda^d$. For the upper energy bound use $U\Omega^{-1}=(P\Omega^{-1}-1)$ uniformly bounded, from $P^2\lesssim\Omega^2$. These statements compare a specified setting with the homogeneous bare reference.

Exact vacuum equality for all sufficiently large cutoffs requires $L=0$. For $a=b=v$ in $d\ge2$, any nonzero harmonic $h$ admits nonparallel $k,l$ with $k-l=h$. Only a constant $v$ works. On the circle the harmonics $h=\pm1$ cannot connect nonzero momenta of opposite signs. All profiles supported on $0,\pm1$ work there, and every higher harmonic fails. Thus even the exact criterion remembers how many spatial directions are available.

## 4 · Matching removes the power divergence

Let $a=b=v$. For $h=k-l$ one has

$$
 L_{kl}=\tfrac12\big((|k|-|l|)^2-|h|^2\big)\widehat v(h).
$$

Consequently $|L_{kl}|\le |h|^2|\widehat v(h)|/2$. Smoothness gives rapid decay in $k-l$ and a uniform operator norm. Put

$$
 S=A^{1/2} P A^{1/2},\qquad T=A^{1/2}\Omega A^{1/2}.
$$

For any matrix $X$ solving $P A X+X A\Omega=F$, put $Y=A^{1/2}XA^{1/2}$ and $G=A^{1/2}FA^{1/2}$. The equation becomes $SY+YT=G$. In eigenbases on the two sides the solution divides each entry by $s_i+t_j$. Both spectra have positive uniform lower bounds. The integral $`Y=\int_0^\infty e^{-uS}G e^{-uT}\,du`$ gives $`\|X\|\le C_*\|F\|`$ in operator norm. In particular $U$ is uniformly bounded by taking $F=L$.

Two further estimates will control the error.

```math
 \begin{aligned}
 \|X\Omega^{-1/2}\|_2
 &\le C_*\|\Omega^{-1/2}F\Omega^{-1}\|_2,\\
 \|\Omega^{-1/2}X\Omega^{-1/2}\|_2
 &\le C_*\|\Omega^{-1} F\Omega^{-1}\|_2 .
 \end{aligned}
```

Indeed use $s_i+t_j\ge2\sqrt{s_it_j}$ to bound $`\|YT^{-1/2}\|_2`$ by $`\tfrac12\|S^{-1/2}GT^{-1}\|_2`$, and $`\|S^{-1/2}YT^{-1/2}\|_2`$ by $`\tfrac12\|S^{-1}GT^{-1}\|_2`$. Conversion back to the displayed norms uses $S,T$ comparable to $A^{1/2}\Omega A^{1/2}$ and their squares comparable to $A^{1/2}\Omega^2 A^{1/2}$. For example $A^{1/2}S^{-2}A^{1/2}=B^{-1}$, comparable to $\Omega^{-2}$. Trace with the remaining positive form preserves each comparison.

With $F=L$, rapid decay across diagonals bounds the squared right sides by constants times $\sum_{0<|l|\le\Lambda}|l|^{-3}$ and $\sum_{0<|l|\le\Lambda}|l|^{-4}$ respectively. Indeed ratios of the two frequencies are at most $1+|k-l|$ in either direction. In three dimensions the vacuum overlap therefore stays bounded away from zero while the energy bound grows at most logarithmically. In one and two dimensions both bounds are uniform.

## 5 · The coefficient in three dimensions

We now compute the logarithmic coefficient without assuming weak contrast. Let $r=|l|$, $u=l/r$ and define a matrix $J$ by

$$
 f(x,u)=\frac{\Delta v(x)-u^T(\nabla^2v(x))u}{v(x)},\qquad
 J_{kl}=\frac{\widehat f(k-l,u)}{4r}.
$$

The matrix is just an approximation used in a norm estimate. No positivity or symmetry of $J$ is required. We show

```math
 \|(U-J)\Omega^{-1/2}\|_2=O(1).
```

The residual in the first estimate of section 4 is $F=L-\Omega A J-J A\Omega-U A J$. The last term has bounded weighted norm because $U,A$ have bounded operator norms, $`\|\Omega^{-1/2}\|\le1`$ and $`\|J\Omega^{-1}\|_2^2\le C_*\sum_l|l|^{-4}<\infty`$.

For clarity, put $h=k-l$. For every positive integer $s$, the first three terms together are bounded entrywise by

```math
 C_s(1+|h|)^{-s}
 \begin{cases}
 r^{-1},&r\le\Lambda/2,\\
 1,&r>\Lambda/2 .
 \end{cases}
```

Here is a direct Fourier check.

1. For $|h|\le r/2$ expand $|l+h|-r=u\cdot h+O(|h|^2/r)$. The leading coefficient of $L$ is $\tfrac12((u\cdot h)^2-|h|^2)\widehat v(h)=\tfrac12\widehat{vf}(h,u)$. The error is bounded by $C|h|^3|\widehat v(h)|/r$. For larger $h$, rapid Fourier decay supplies the same estimate with an arbitrarily decaying weight.
2. In $\Omega A J$, replacing $|k|/r$ by one costs at most $|h|/r$ times a rapidly decaying convolution. The full convolution then gives $\widehat{vf}(h,u)/4$. In $J A\Omega$ let the intermediate index be $l+j$. For $|j|\le r/2$, replacing $r/|l+j|$ by one and the direction of $l+j$ by $u$ costs at most $C_s |j|(1+|h-j|)^{-s}|\widehat v(j)|/r$. Smoothness in the direction gives the bound. For $|j|>r/2$, the ratio at a retained index is at most $r$, absorbed by rapid decay. This gives the other quarter.
3. If $r\le\Lambda/2$, every omitted intermediate index in the full convolutions requires $|j|\ge r$, including the zero mode. Arbitrarily high powers of decay in the convolution tails absorb the factor $r^{-1}$ and any desired power of $1+|h|$, using $1+|h|\le(1+|j|)(1+|h-j|)$. In the outer shell use the unexpanded uniform rapid bounds only.

The squared weighted norm is thus bounded by a constant times $\sum_l |l|^{-5}$ plus $\sum_{\Lambda/2<|l|\le\Lambda}|l|^{-3}$, both bounded. This proves the approximation claim.

Replace $U$ by $J$ in $`\mathcal D(H_v)=\hbar\|A^{1/2}U\Omega^{-1/2}\|_2^2/4`$. By Cauchy–Schwarz the error is $O(\hbar\sqrt{1+\log\Lambda})$. In each column $l$, the untruncated multiplication by $f(x,u)$ gives the spatial average of $v f^2$ after taking the squared norm with weight $A$. Dropping the missing Fourier terms changes the weighted sum by $O(1)$ before multiplication by $\hbar$. This uses rapid tails in the inner region and the same outer-shell bound. Writing $\langle\cdot\rangle_x$ for normalized spatial average gives

$$
 \mathcal D(H_v)=\frac{\hbar}{64}\sum_{0<|l|\le\Lambda}
 \frac{\langle v f(x,l/|l|)^2\rangle_x}{|l|^3}
 +o(\hbar\log\Lambda).
$$

Integrating over unit lattice cubes replaces this sum by the corresponding radial integral with bounded error. Away from the origin the derivative of the summand is $O(|l|^{-4})$, and the boundary layer has order $\Lambda^2$ cubes of weight $O(\Lambda^{-3})$. The radial factor is $\log\Lambda$. For symmetric $H$, the spherical average of $`(\mathrm{tr}\,H-u^THu)^2`$ is $2Q(H)/15$ by the second and fourth moments of a uniform unit vector. Multiplication by the sphere area $4\pi$ and division by the torus volume $(2\pi)^3$ gives

```math
 \lim_{\Lambda\to\infty}\frac{\mathcal D(H_v)}{\hbar\log\Lambda}
 =\frac1{960\pi^2}\int v Q(K_v)\,d^3x .
```

Finally $M(v,w)=E_{v+w}-E_v-E_w=\mathcal D(H_v)+\mathcal D(H_w)-\mathcal D(H_{v+w})$ by linearity of the Hamiltonians. Since $(v+w)K_{v+w}=vK_v+wK_w$, completing the quadratic form proves section 1. This also supplies an explicit optimizer at every finite cutoff, the ground state for the summed speed profile.

## 6 · What the curvature test measures

For the static effective metric $g_v=v^2dt^2-dx^2$ a comoving orthonormal observer measures the time-space curvature block $\pm K_v$ depending on curvature convention. This follows directly from $\Gamma^0_{0i}=\partial_i\log v$ and $\Gamma^i_{00}=v\partial_i v$. Thus the comparison in section 1 is between two tidal matrices, in common spatial axes, for the two effective propagation laws. A constant change of time unit leaves these matrices alone. The derivation assumes the common spatial metric and identifies the canonical fields across settings. Allowing a different identification is a different physical operation.

There is an independent check on the coefficient. Use the positive static metric $v^2dt^2+dx^2$ with Euclidean time periodically identified for one unit. For this metric

```math
 R^2=4(\mathrm{tr}\, K_v)^2,\qquad
 |\mathrm{Ric}|^2=(\mathrm{tr}\, K_v)^2+\mathrm{tr}\,K_v^2,\qquad
 |\mathrm{Riem}|^2=4\mathrm{tr}\,K_v^2 .
```

The integrated scalar Laplacian heat coefficient $a_4$ in [Vassilevich, equation 4.28](https://arxiv.org/pdf/hep-th/0306138#page=40) uses $(5R^2-2|\mathrm{Ric}|^2+2|\mathrm{Riem}|^2)/(360(4\pi)^2)$, with the total derivative integrating to zero. This gives exactly the single-profile coefficient in section 5. Here the positive metric is a computational check. The cutoff argument above used the actual coupled oscillator ground energies. This agreement does not identify the effective metric with the metric of gravity.

For $v=1+c\cos x_1$, $|c|<1$, the single-profile coefficient is

$$
 \alpha(c)=\frac{\pi}{30}\left(\frac1{\sqrt{1-c^2}}-1\right).
$$

Use the elementary average of $(1+c\cos x_1)^{-1}$ and $Q(H)=4H_{11}^2$ for the rank-one Hessian. For $w=1$ the common-state coefficient is $\alpha(c)-2\alpha(c/2)$. For $c=0.75$ these give $0.0536016$ and $0.0371146$ respectively. Diagonalizing the actual quadratic forms between cutoffs 32 and 64 gives slopes $0.0539222$ and $0.0373613$. The [script](impedance.py) includes opposite profiles, a common scaling, exact oscillator controls, angular quadrature and a mismatched example. Slopes are finite checks. If both velocities must be below light speed, uniformly scale both by any sufficiently small constant. This scales the costs by the same factor, preserving the obstruction.

### When the action spacing shrinks with wave number

The fixed-profile conclusion needs a correction in a quantum clock with adjacent action settings. Take $w=1,\ v=1+\delta f$ for a fixed smooth nonconstant $f$, with $|\delta|\le\delta_0$ small enough for positivity uniformly. The proof gives the following estimate **uniformly even as $\delta\to0$**.

```math
 M(1+\delta f,1)=
 \frac{\hbar\delta^2\log\Lambda}{960\pi^2}
 \int\frac{Q(\nabla^2 f)}{(1+\delta f)(2+\delta f)}\,d^3x
 +O\!\left(\hbar\delta^2\sqrt{1+\log\Lambda}\right).
```

Indeed $L$ and $U$ in section 4 now have operator norm $O(|\delta|)$. The symbol defining $J$ and every fixed derivative in space and direction are $O(|\delta|)$. Every residual estimate in section 5 therefore gains at least one factor $|\delta|$ in norm. The cross term in the energy estimate is bounded by $`C_*\hbar\delta^2\sqrt{1+\log\Lambda}`$. The same estimates apply to $2+\delta f$, giving the stated result by subtraction. The negative log overlap is $O(\delta^2)$ by section 4.

For comparison let $a=1+\delta f,\ b=1+\delta g$, with smooth $f\ne g$. The bare and optimized excess costs have order $\hbar\delta^2\Lambda^4$ and the negative log overlap has order $\delta^2\Lambda^3$ in three dimensions. The fixed-harmonic lower bound in section 3 gains $|\delta|$ in $L$, since the identity parts cancel exactly. For the matching upper bounds, $`|L_{kl}|\le C_s|\delta|\,|k||l|(1+|k-l|)^{-s}`$. Apply both weighted inequalities of section 4 to $F=L$. Their proof uses only uniform positivity and boundedness of the coefficients. The resulting squared sums cost at most constants times $\delta^2\sum_l |l|$ and $\delta^2\sum_l1$, respectively.

Thus for $\delta=1/N$ and a three-dimensional cutoff proportional to $N$ on this **fixed** torus, the common excess vanishes for matched changes and grows quadratically for mismatched changes, at fixed $\hbar$. In the latter case even the overlap decays exponentially in $N$. A growing physical volume, changing microscopic cutoff or signal separately resolving different action spacings needs its own count of modes. These estimates price a preparation. They do not establish that a shrinking change can still write a bit.

**An offset control.** Take $v_\pm=1\pm\delta\cos x_1$. The two Hamiltonians are unitarily related by translation by $\pi$ in the first direction at every cutoff. The spectra and all ground offsets agree. The optimizer is the bare vacuum since $v_++v_-=2$. At fixed contrast the common cost still diverges. With shrinking contrast it scales as $\hbar\delta^2\log\Lambda$. For a uniform incident state invariant under that translation, measuring only separate branch energies cannot tell the two apart. Reading the spatial sign of the profile with an asymmetric probe would require a spatial reference.

## 7 · Preparing and reading the hand

The following distinctions matter for a clock in a coherent superposition of settings.

* **Common field.** A hand uncorrelated with its field and giving equal probability to each setting pays at least $M/2$ of excess energy. Choosing a different common squeezed state or imposing a scalar energy subtraction in each sector cannot improve that lower bound.
* **Dressed hand.** A superposition of two branch ground states attached to their respective hand states costs zero excess by definition. Its bare interference contrast is their vacuum overlap. For two smooth matched profiles in three dimensions this overlap stays bounded below. Indeed both relative widths in section 3 differ from identity by uniformly Hilbert–Schmidt matrices by section 4. Congruence with $P_w^{-1/2}\Omega^{1/2}$ is uniformly bounded, so the same is true of $P_w^{-1/2}P_vP_w^{-1/2}-1$. The overlap formula applies. Preparing such a correlation is an additional operation.
* **An abrupt bare reading.** Consider the Hamiltonian diagonal in two hand states, with field blocks $H_v-E_v$ and $H_w-E_w$. A projective measurement in the equal-superposition basis acting only on the hand, with its result forgotten, leaves each diagonal field block equal to half the original reduced field state. This follows by averaging the identity and conjugation by the hand swap. The final mean excitation is at least $M/2$, even for a dressed initial hand. The same is true after a bare Hadamard on a dressed input whose interference terms are then averaged over opposite pulse phases. The statement concerns this field excess. Apparatus energy, controller work and ground offsets require separate accounting.

Thus a local change of a matched speed can preserve substantial vacuum contrast and still preclude this particular finite-energy readout as the bandwidth grows. It does not preclude a joint readout or a physical instrument with a finite microscopic cutoff. A profile equal to the bare speed outside a small region cannot acquire the homogeneous cancellation by simply making its spatial boundary smoother.

## 8 · Time matters

The common-state obstruction concerns simultaneous access to two Hamiltonians. It gives no bound of the same kind on a completed smooth cycle. Two controls illustrate the scope.

**Homogeneous changes of impedance.** Let $C(t),D(t)$ be smooth positive constants in space, stationary before and after a finite time interval. Use optical time $`\tau=\int v(t)\,dt`$ and $g=\tfrac12\partial_\tau\log Z$. For one real mode put $`z=(\sqrt{Zr}\,q+i p/\sqrt{Zr})/\sqrt{2\hbar}`$ in the original field units. Hamilton's equations give $z'=-ir z+g z^\dagger$. Rotating away the free phase, let $A,B$ be the complex conjugates of the coefficients of the initial annihilator in the rotating annihilator and creator respectively. They satisfy

```math
 A'=g e^{-2ir\tau}B,\qquad B'=g e^{2ir\tau}A,\qquad (A,B)_{\rm in}=(1,0).
```

Uniform bounds follow from $\exp\int |g|$. Set $\lambda=2ir,\ h=gA$. Integrate $B'=e^{\lambda\tau}h$ by parts once to get $B=O(1/r)$ uniformly, since $A'$ is bounded. Then $A''$ is bounded from the first equation. Integrate by parts again, using bounded $h''$, to obtain $B=e^{\lambda\tau}h/\lambda+O(1/r^2)$ throughout the ramp. Thus $B'-\lambda B=O(1/r)$ and $B''-\lambda B'=e^{\lambda\tau}h'=O(1)$. Differentiating the first equation twice now gives bounded $A'''$. A third integration by parts over the entire interval has zero boundary terms and yields $B_{\rm out}=O(r^{-3})$. Hence the final excess $\sum\hbar v_{\rm out} r |B_{\rm out}|^2$ is finite in three dimensions. This concerns energy above the *final* ground state. The proof does not bound the work or impose a common state during the ramp.

**Local pulse, first order only.** Perturb the bare coefficients by $\epsilon h(t)(a_1(x),b_1(x))$, with a smooth compactly supported time envelope and smooth spatial profiles. The first derivative at zero coupling of the vacuum to two-particle amplitude at $k,l$ is proportional to

```math
 \sqrt{|k||l|}\big(\widehat a_1(k+l)+\widehat b_1(k+l)\,\widehat k\cdot\widehat l\big)
 \int h(t)e^{i(|k|+|l|)t}\,dt ,
```

where hats on the momentum vectors denote unit directions. Insert the free mode expansions in the interaction Hamiltonian. The two creation terms in the momentum and gradient squares give the indicated sum, up to a common phase and a bounded normalization factor for coincident momenta. Repeated integration by parts then makes the order-$`\epsilon^2`$ final excitation-energy coefficient summable in every fixed spatial dimension. This argument takes the perturbative coefficient at each finite cutoff first. Uniform control of the full finite-amplitude local evolution is open here.

## 9 · Scope and prior work

Ground-state squeezing and diagonalization belong to established theory. See [Nam, Napiórkowski and Solovej](https://arxiv.org/abs/1508.07321). The absence of a general lower bound for purely spatial averages of normal-ordered energy in four spacetime dimensions has close precedent in [Ford, Helfer and Roman](https://arxiv.org/abs/gr-qc/0208045). The single-profile energy deficit above is exactly the negative of the minimum bare-vacuum-normal-ordered weighted Hamiltonian in the cutoff model. The additional question here is how much two settings must pay **even after optimizing their common preparation**, and which effective geometries avoid that cost. No priority claim is made.

The argument treats smooth spatial speed profiles with the specified cutoff behaviour, a free minimally coupled scalar, a common canonical field and a particular spectral cutoff. General dispersive materials, spatial stresses of the actual R237 clock, its full nonlinear fluctuations and the gravity of the vacuum are outside this proof. The coefficient cannot be assigned to a specific detector without establishing those hypotheses. These analytical derivations have numerical checks and no Lean certification here.
