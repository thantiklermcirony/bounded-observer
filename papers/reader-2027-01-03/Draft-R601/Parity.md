# Which harmonics can a transverse wave write?

**R601 · Power selection, radius of convergence and an independent endpoint calculation**

[Launch and background](../Draft-R600/Transverse.md) · [Rational checks](parity.py) · [Transcript](parity.txt) · [Variational calculation](jets.py) · [Numerical results](jets.txt) · [Lean support](Parity.lean)

In the six R600 backgrounds a very long horizontal wave writes at its own frequency and at two displaced frequencies. What changes as the wavelength shortens? In the normalized longitudinal experiment the **next correction is quadratic**. At that order only the original three lines and the two at axial displacements $\pm8$ can respond. Every further pair costs at least two further powers. This is a selection rule for the equations. An independent numerical calculation finds all five allowed quadratic coefficients nonzero, including a large correction on the principal line.

There is also a limitation on a naive expansion. The launch Taylor series encounters an imaginary wave number of modulus between $4.09462032728044$ and $4.09462032728045$. This is below $\pi\sqrt2$. A change of variable gives a convergent scalar response expansion at every finite real horizontal wave number. The nearest launch pole need not survive the final scalar projection.

## 1. Exact launch solve

Use the same TT launch section, synchronous evolution and cutoff action as [R600](../Draft-R600/Transverse.md). Give the reader momentum $ir e_x e^{irx}/\kappa$, with $\kappa=1/3$, and put all other freely specified perturbations to zero. Remove the plane factor. Continue from $r\ne0$ at fixed direction. This does not set the data in the exceptional homogeneous sector. On a fixed torus only lattice values are sampled. The envelope equations also define a continuous parameter family.

Put $\nu=r^2$. At launch the metric perturbation is zero and the expansion perturbation is

```math
 T=\mathrm{diag}(-1,1/2,1/2)+\mathcal L\Theta,\qquad
 \Theta=\mathrm{tr}\,T=\tfrac13 Q:T .
```

Here $\mathcal L$ multiplies mode $e^{4ijz}$ by $kk^T/(k\cdot k)$ for $k=(r,0,4j)$. The transverse part of $Q$ has diagonal entries $\pm\cos 4z$ and off-diagonal entries $\sin4z$. With $\theta_j$ the coefficient of $\Theta$, set $w_j=c_j\theta_j$ where $c_j=\nu/(\nu+16j^2)$ for $j\ne0$ and $c_0=1$. Thus
$$
 \theta_j=-\tfrac14\mathbf1_{|j|=1}+(w_{j-1}+w_{j+1})/6,\qquad
 w_{-j}=w_j,\qquad w_0=w_1/3.
$$
Reflection follows by uniqueness of the contraction for real $r$. On sites $j\ge1$ write $N_{jj}=j$. Eliminating site zero gives
$$
 (16 N^2+\nu B)w=-\nu e_1/4,\quad
 B_{11}=17/18,\quad B_{jj}=1\ (j>1),\quad B_{j,j+1}=B_{j+1,j}=-1/6,
$$
with other entries zero. The first diagonal accounts for feedback through the original frequency.

For $j\ne0$ the $xx,xz,zz$ entries of $\mathcal L\Theta$ are respectively $w_j,4j w_j/r,16j^2 w_j/\nu$. At zero only $xx=w_0$ occurs. Expand $w=\sum_{p\ge1}v_p\nu^p$. The recurrence is
$$
 v_0=0,\qquad v_p=-\tfrac1{16}N^{-2}(Bv_{p-1}+\mathbf1_{p=1} e_1/4).
$$
By induction $v_p$ vanishes above $p$, and

```math
 (v_j)_j=-\frac1{64\,96^{j-1}(j!)^2}.
```

The divisions in the reconstructed tensor are removable at zero. For example
$\theta_0=-\nu/192+O(\nu^2)$, $\theta_1=-1/4-\nu/1152+O(\nu^2)$ and $\theta_2=-\nu/384+O(\nu^2)$.

### A real-frequency bound for truncating the launch

Solve first with $\theta_{J+1}=0$ at positive sites, reflecting at the origin. For $r>0$ the ratios $R_j=\theta_{j+1}/\theta_j$ follow backwards from $R_J=0$ by
$$
 R_j=c_j/(6-c_{j+2}R_{j+1}),\qquad
 \theta_1=-1/[4(1-c_1/18-c_2 R_1/6)].
$$
Induction gives $c_j/6\le R_j\le c_j/5$ below the terminal site. In particular $|\theta_1|\le45/164$. These formulas construct the finite solution, including its sign. The compression of the shift operator has norm at most $1/3$, so the finite solutions converge to the infinite solution by the geometric series. Hence
$$
 |\theta_j|\le\frac{45}{164}\frac{(\nu/80)^{j-1}}{((j-1)!)^2}\qquad(j\ge1).
$$
The total $\ell^2$ error with the finite solution extended by zero is at most $3/2$ times the exact omitted tail norm. Subtract the two fixed-point equations, bound the omitted part by that tail and move the remaining contraction to the left. Reconstruction by $\mathcal L$ preserves the norm for real $r$. This bound is for the initial tensor. Later response also depends on evolution.

## 2. A tridiagonal spectral problem fixes the launch radius

Let $T_0=N^{-1}BN^{-1}$. This is compact, positive and self-adjoint on the positive sites. Indeed $(2/3)I\le B\le(4/3)I$ by the off-diagonal bound. The absolute row sums of $T_0$ weighted by $d_1=1$, $d_j=1/2$ for $j\ge2$, divided by $d_j$, are $71/72$ in row one, $4/9$ in row two and smaller thereafter. The symmetric Schur bound gives

```math
 17/18\le\|T_0\|\le71/72,\qquad
 w=-\tfrac{\nu}{64}N^{-1}(I+\nu T_0/16)^{-1}e_1 .
```

The lower bound uses the first basis vector. All possible poles lie at $\nu=-16/\lambda$ for positive eigenvalues $\lambda$ of $T_0$. The apparent singularity at $\nu=-16$ cancels. Every eigenvector has nonzero first component by the tridiagonal recurrence, so the largest eigenvalue gives a genuine simple pole of $w_1$ and of the launch trace at zero axial displacement.

The [exact calculation](parity.py) bounds this eigenvalue between $0.9543171013305439$ and $0.9543171013305440$. For the lower test, a nonpositive pivot in $xI-T_0$ restricted to the first ten sites excludes strict positivity. Extending a maximizing eigenvector by one site strictly raises the finite maximum since the last component cannot vanish. For the upper test, the tail after $n=10$ has norm at most $4/[3(n+1)^2]$. Its Schur correction to the last diagonal is bounded above by
$$
 [6n(n+1)]^{-2}/(x-4/[3(n+1)^2]).
$$
Strictly positive pivots after subtracting this bound certify the upper test. Rational square comparisons then give the stated launch radius $`4/\sqrt{\|T_0\|}`$.

Analytic dependence holds in every fixed exponentially weighted harmonic norm off these poles. To see this, first use the displayed compact resolvent formula for any finite set of entries. On a compact parameter set solve the remaining tail from the neighboring finite entry by the recurrence with $N^{-2}B$. In a norm weighted by $e^{\eta j}$ each shift costs at most $e^\eta$ and the tail inverse diagonal is bounded by $(n+1)^{-2}$. For $n$ large the tail series converges uniformly. Unweighted uniqueness identifies the solutions. A slightly larger exponential weight absorbs all fixed polynomial factors in reconstruction.

## 3. Which powers can reach each harmonic?

In the frame rotating with the background, use modes $e^{2imz}$. All background tensors, populations and momenta have time-only entries. A derivative in $z$ contributes the mode factor and a constant rotation on each tensor slot. A derivative in the transverse plane contributes $ir$ times $\cos2z$ or $-\sin2z$. Thus each transverse derivative costs one power of $r$ and shifts the coframe harmonic by $\pm1$. The synchronous first variations have at most two such derivatives.

To justify Taylor expansion of the infinite evolution, first use the characteristic wave formulation in [R600, sections 4.2–4.3](../Draft-R600/Transverse.md). In the continued family $q_z=0$. All terms outside the real axial diagonal transport have polynomial dependence on $r$ and bounded harmonic range. A complex value of $r$ on a compact set changes only the constant in the iterated transport estimate
$$
 \frac{(C t)^k}{k!}(1+|l|+bk)^{k/2}
$$
from initial site $l$ at step $k$, with $b$ the finite step range. The same holds with an exponential weight in displacement after increasing $C$. This uses the stream density weight $(1+|m|)^{-1/2}$, retaining its derivative in the continuity equation. The series is locally uniformly convergent after summing against the analytic launch with exponential margin. Indeed its sum grows at most as a constant times $\exp(C'\sqrt{1+|l|})$ by splitting the last power into two terms. Fixed spatial derivatives are harmless with that margin. The propagated data therefore depend analytically on $r$ away from the launch poles. Returning to synchronous coordinates from the fixed initial slice uses time integration of the lapse variation, then the shift variation and a spatial gradient of the time change. Stream displacements can likewise be recovered by linear transport with time-only axial speeds and bounded transverse multipliers. This preserves analyticity. At the active endpoint the cutoff term vanishes since the background writing rate is zero.

Let $U_{a,m}$ denote the coefficient of $r^a e^{2imz}$ in these synchronous coframe variables. At launch
$$
 |m|\le a+2,\qquad m\equiv a\pmod2.
$$
Indeed the order-$`2p`$ term in $w_j$ has $|j|\le p$. The $xx$ piece has up to two shifts on rotation, the $xz$ piece has one and costs one fewer power, and the $zz$ piece has no shift and costs two fewer powers. The fixed tensor starts at $0,\pm2$, and the momentum starts at $\pm1$ at degree one. Evolution obeys a triangular hierarchy
$$
 \dot U_{a,m}=A_m U_{a,m}
 +\sum_{s=\pm1}B_{m,s}U_{a-1,m+s}
 +\sum_{s=0,\pm2}C_{m,s}U_{a-2,m+s},
$$
with time-dependent matrices and absent terms set to zero. Each step preserves both rules. This gives a finite exact coefficient system at any chosen degree, with no dependence on a closure condition for unresolved harmonics.

**Scalar projection.** A half-turn about $z$ sends $r$ to $-r$, respecting the normalized launch including its vector sign. The background and the stream weights are invariant. Thus scalar action is even in $r$ and all odd $m$ vanish. A half-turn about $x$ sends $z$ to $-z$ while preserving the drive. It flips both signs in the product specifying the background gas weights, so it also preserves each preparation. Together with complex conjugation the coefficients at $m$ and $-m$ are equal and real for real $r$. Rotating the wave to azimuth $\phi$ and translating $z$ by $\phi/2$ gives the factor $e^{-2ij\phi}$ at $m=2j$. This rotates the equation for a plane envelope and can be used at any allowed lattice wave vector. It requires no continuous rotation symmetry of the torus lattice.

Writing $S_j$ for the coefficient of the cutoff action at **axial displacement $4j$**, we obtain for the wave along $x$
$$
 S_{-j}=S_j,\qquad
 S_j(r)=\sum_{p\ge\max(0,|j|-1)}s_{p,j}\nu^p,\qquad
 \left(\sum_{|j|>J}|S_j|^2\right)^{1/2}=O(r^{2J})\quad(J\ge1).
$$
The norm estimate follows from analyticity in weighted space and the vanished coefficients. These orders concern the normalized drive. For unit reader momentum amplitudes multiply response magnitudes by $\kappa/|r|$.

**How much can truncation alter?** Retain coframe modes $|m|\le K$ with the exact projected launch and no aliasing. Any missing path must visit $|l|\ge K+1$ at a cost of at least $|l|-2$ powers and must then spend at least $|l-m|$ to return to target $m$. Hence the truncated dynamics preserve coefficients of degree **strictly below $2K-|m|$**. For example $K=6$ suffices through degree six at $m=0,\pm2,\pm4$. This argument controls Taylor coefficients. Approximate initial solves or aliasing may introduce other errors. It supplies no uniform finite-frequency stability estimate for a particular synchronous discretization.

## 4. A convergent series along the entire real transverse line

Map the plane slit along $\nu\le-16$ to the unit disk by
$$
 \zeta=\frac{\sqrt{1+\nu/16}-1}{\sqrt{1+\nu/16}+1},\qquad
 \nu=\frac{64\zeta}{(1-\zeta)^2}.
$$
Evenness in $r$ and the analytic continuation above give a single-valued analytic scalar response throughout this disk. For $p\ge1$ its $\zeta^p$ coefficient at $j$ is

```math
 \sum_{a=1}^p 64^a {p+a-1\choose p-a}\,s_{a,j}.
```

The constant term is unchanged. Every real $r$ has $0\le\zeta<1$. In particular $|r|\le\pi\sqrt2$ gives $\zeta<1/5$. For that interval the action tail after degree $P$ in $\zeta$ is at most $M_{1/2}(2/5)^{P+1}/(1-2/5)$ by Cauchy's estimate, where $M_{1/2}$ is the maximum action norm on $|\zeta|=1/2$. This constant has not been evaluated here.

For the launch there is an explicit constant. Put $A=I-2T_0$, a self-adjoint contraction. The transformed solve is
$$
 Nw=-\zeta (I-2\zeta A+\zeta^2 I)^{-1}e_1
    =-\sum_{p\ge1}\zeta^p U_{p-1}(A)e_1,
$$
where $U_k$ are Chebyshev polynomials of the second kind. For $t=\cos x$ the quotient $\sin(px)/\sin x$ is a sum of $p$ unit phases, extended by continuity at the endpoints. Thus $`\|U_{p-1}(A)\|\le p`$. At $x=|\zeta|<1$ the error bound on the positive sites is

```math
 \|N(w-w_{\le P})\|\le\sum_{p>P}p x^p
 =\frac{x^{P+1}((P+1)-Px)}{(1-x)^2}.
```

For $x\le1/5$ it is at most $37/6250000$ after eight terms and $53/3906250000$ after twelve. The [rational replay](parity.txt) independently compares the two coefficient recurrences through order 25.

## 5. Independent endpoint calculation

[The numerical script](jets.py) evolves the hierarchy directly using covariant metric rates and particle displacements. It shares the six R597 background integrations. No finite-$`r`$ solution or finite difference enters its Taylor coefficients.

The metric variables are $h=\delta g$ and $M=\delta(gK)$, so $\dot h=2M$ and $\delta K=g^{-1}(M-hK)$. Vary

```math
 \partial_t(gK)=2gK^2-\theta gK-\mathrm{Ric}
 +\kappa[\mathsf P+g(\rho-\mathrm{tr}_g\mathsf P)/2]
```

with $\mathsf P$ the covariant spatial stress. Compute the Ricci variation by differentiating the Cartesian connection formula in the rotating basis. On each tensor slot the Cartesian $z$ derivative in this basis contributes $-J$ in addition to the ordinary derivative, with $J_{12}=2$, $J_{21}=-2$ and other entries zero.

For each particle population use its label displacement $\xi$ and its Cartesian momentum difference $m_s$ along labels, pulled back to the undisturbed location. Keep the two transverse opposites explicitly with half weights. The Eulerian perturbation of the covariant momentum is $\delta p=m_s+\xi^z Jp$ since the background Cartesian derivative of $p$ along $z$ is $-Jp$ in the coframe. The fractional variation of number per proper volume is $-\mathrm{div}\xi-\tfrac12\mathrm{tr}(g^{-1}h)$. Write $V=g^{-1}p$, $E=\sqrt{m_{\rm rest}^2+p^TV}$, $v=V/E$, $F_i=V^T(\partial_i g)V/(2E)$. With Cartesian differentiation, the equations are
$$
 (\partial_t+v\cdot\partial)\xi=\delta v-\xi^z Jv,\qquad
 (\partial_t+v\cdot\partial)m_s=\delta F.
$$
Here $\delta$ on the right is Eulerian. The force background has only a spatially constant axial component, so displacing its argument contributes zero. For the reader with displacement $R$ and momentum $P_r$,
$$
 \dot R=g^{-1}P_r/\mu,\quad
 \dot P_r=-\partial(\delta p_r)/D,\quad
 \delta D=D[-\mathrm{div}R-\mathrm{tr}(g^{-1}h)/2],\quad
 \dot{\delta S}=2(D-3/8)\delta D .
$$
Use R595 enthalpy $\mu$ and the active pressure law through the unperturbed endpoint.

With the coefficients at a single positive harmonic reported separately from its negative partner, the numerical result for $\beta=0$ starts as follows.

| Axial displacement | Constant | Coefficient of $r^2$ | Coefficient of $r^4$ |
|---|---:|---:|---:|
| 0 | $`9.477815\,10^{-6}`$ | $0.0335032391$ | $`-2.287520\,10^{-5}`$ |
| $\pm4$ | $0.00215821211$ | $-0.00149030759$ | $`1.759202\,10^{-6}`$ |
| $\pm8$ | 0 | $`2.185035\,10^{-5}`$ | $`-1.347465\,10^{-6}`$ |
| $\pm12$ | 0 | 0 | $`5.462903\,10^{-8}`$ |

The [full transcript](jets.txt) gives the six histories. The estimated zero of the $\pm4$ pair moves monotonically across **these six samples**, from $r\simeq1.20764402$ at $\beta=-1$ to $r\simeq1.20126403$ at $\beta=1$. For $\beta=0$ the estimated zero is $1.20444650$. At that location the principal coefficient is about $0.048565$ and the $\pm8$ pair each carry about $0.00002908$. Thus the numerical cancellation is selective. The pressure reader continues to respond.

The calculation rescales $r$ by 4 for internal conditioning and evolves through degree 16 for all six cases, through degree 30 for $\beta=0$. It computes the roots from the resulting $\zeta$ polynomials. Repeating with only the first six nonconstant powers changes the root estimates by less than $10^{-9}$. This is a numerical convergence check. It does not enclose the error in the roots. As a test beyond the ordinary launch radius, at $r=\pi\sqrt2$ and $\beta=0$ the degree 15 conformal sum estimates $(S_0,S_1,S_2)\simeq(0.65303730,-0.02649873,0.000179626)$ for the wave along $x$. Rotate the phases for a diagonal input.

The constant terms reproduce both R600 interval results per history after conversion by $A_\beta=-2S_0(0)$ and $B_\beta=2S_1(0)$. A second integration of degrees zero to two with a smaller step cap agrees within $10^{-11}$. The code evaluates the linearized Hamiltonian and momentum constraints and tensor symmetry at 13 time samples per run with residuals below $10^{-9}$. These are floating-point checks on first variations of the specified model. The selection rule alone does not force a zero at any particular radius.

Run **python -B parity.py** with the standard library, and **python -B jets.py** with NumPy, SciPy and sibling folders R595, R597 and R600. The numerical replay uses at most three worker processes. [Seven Lean statements](Parity.lean) verify harmonic path induction, lower bounds on powers for a scalar or an excised path, and elementary launch and series identities. See the [axiom trace](Parity-log.txt). The analytic propagation, spectral argument and the reduction to this path structure are proofs on paper.
