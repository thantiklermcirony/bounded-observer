[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From one or two ticks to a curved Dirac equation

**Bounded Observer · A bounded-range construction with a spectral check · 20 December 2026**

Give each site one extra waiting slot. A stored bit says whether to use it. That bit can also change the mass rotation applied to a departing wave. A sufficiently fine mixture of the two types can act on long waves as a smooth metric. One can even permute the bits extensively within small regions. The limit depends on their local proportions.

The important restriction runs the other way. With just two types and a common spatial gate, the clock rate and the spatial scale must lie on a specific curve. They cannot be chosen independently. The solar tests in [Rays](Rays.md) and [Stretch](Stretch.md) challenge this constraint.

[Wave](Wave.md) · [Modified spatial step](Repair.md) · [Two-state calculation](../../collection/The-Ninth-Tick/binaryclock.py) · [Results](../../collection/The-Ninth-Tick/binaryclock.json) · [Long clocks as a control](../../collection/The-Ninth-Tick/clockwalk.py)

## 1. Assumptions and exact rule

Take a periodic cubic grid with spacing $h=2\pi/J$ on a three-torus of side $2\pi$. This is a choice of additive coordinates. Fix four-component spinors, the anticommuting matrices of [Wave §1](Wave.md), and the translation-invariant spatial step $W_h$ in [Repair §1](Repair.md) with its mass parameter zero. Write $v=\sin\phi$ with $0<\phi<\pi/6$ and choose the time tick $\delta=vh$ so the central massless speed is one before adding waits. Spatial links span at most one site per axis per completed step. The three directions, equal velocity calibration, Clifford algebra and tick order are inputs. In particular the common quadratic form at leading order is built into those anticommutators. We are testing the effective propagation law of this choice.

At site $x$ give the walker $N_h(x)$ slots numbered $1,\dots,N_h(x)$ and a mass multiplier $B_h(x)$. Assume $`1\le N_h\le N_*`$ integer and $`0<b_*\le B_h\le b^*`$ with all bounds independent of $h$. These registers are fixed for the duration of propagation. The release field $f(x)$ is the last slot. In one tick move each earlier slot to the next and fill the first slots with

$$
U_h f=W_h\exp(-i\delta m\beta B_h)f .
$$

The total update $V_h$ is unitary in the slot norm squared $h^3\sum_{x,j}|q_{x,j}|^2$. A permutation and a unitary on the release channels suffice. An implementation can use $`N_*`$ slots everywhere and restrict to the active sector. Decoupled parked slots must be excluded from the physical Hilbert space of this theorem or given a fixed nonzero phase away from 1. Leaving additional stationary, accessible slots would introduce spurious zero modes. The two-slot version can use exactly the spare-slot bypass from [Carrier](Carrier.md), with a minus sign on an unused slot.

For the release field the exact delayed relation is
$`f_x(t+N_h(x)\delta)=(U_h f(t))_x`$.
A mode of frequency $E$ therefore satisfies $U_h f=e^{-iE\delta N_h}f$. At constant $N$, $V_h^N$ acts as $U_h$ on each slot. Temporal copies at other phases must be counted when discussing frequencies of order $1/\delta$.

## 2. Limit and meaning of the two material parameters

View the static fields as piecewise constant on grid cells. Suppose $N_h$ and $B_h$ converge weakly against integrable test functions to smooth positive $T$ and $B$, respectively. They need not approach them at individual sites. Define

$$
H=-i\sum_j\alpha_j\partial_j+m\beta B,\qquad
\mathcal A=T^{-1}H,\qquad
\boxed{iT\partial_t F=H F.}
\tag{1}
$$

The Hilbert space is $`L^2(T\,dx)`$. The operator $\mathcal A$ is self-adjoint on periodic $H^1$. The constant-coefficient derivative is self-adjoint there by Fourier expansion and the Clifford identity. A bounded Hermitian potential preserves this domain. Testing the weighted adjoint reduces to the adjoint of $H$ in ordinary $L^2$. The graph norm controls $H^1$ by the same identity. Fourier truncation therefore gives compact resolvent. Smooth initial data stay smooth on fixed time intervals, by applying powers of $\mathcal A$ and using the derivative estimate successively with smooth coefficients.

**Conclusions.**

1. Duplicate smooth initial data into each active slot, or start with a state close to this one in the full slot norm. Over a fixed time interval the evolved state approaches the duplicated solution of (1), uniformly at grid times. Initial superpositions oscillating rapidly between slots need not have such a time limit.
2. In each bounded physical frequency interval with endpoints outside the spectrum of $\mathcal A$, the multiplicities agree for sufficiently small $h$, and all frequencies converge in the sense of isolated clusters. The frequencies are defined by eigenvalues $e^{-i\delta E}$ on the branch near 1. There is also an operator-norm statement for forced response in §5.
3. A deterministic spatial mixture of two types can give error $O(h)$ on fixed times for smooth data, using only one or two ticks. No growth of the number of slots is needed.

For ordinary $L^2$ amplitudes $\psi=T^{1/2}F$, the Hamiltonian becomes

```math
T^{-1/2} H T^{-1/2}=
\tfrac12\{T^{-1},-i\alpha\cdot\nabla\}+m\beta\,B/T.
```

This is the static isotropic Dirac Hamiltonian for

$$
ds^2=-(B/T)^2dt^2+B^2 d\mathbf x^2 .
\tag{2}
$$

Compare [Silenko and Teryaev, Eq. 6](https://arxiv.org/pdf/gr-qc/0407015#page=2), with the opposite overall metric sign convention. The anticommutator, including its derivative of the coefficient, follows directly by the product rule. The local positive dispersion is $TE=\sqrt{|\mathbf p|^2+m^2B^2}$. The massless cone measures $T$. Comparing the gap of a slow massive clock to its reference measures $B/T$. A common geometry requires these same factors across all participating species. This construction concerns a static external field. It supplies no Maxwell field, interacting matter or field equation for the registers.

## 3. Why rough bits are allowed

Use grid Fourier indices $\ell$ in a centered zone with $k=h\ell$. Write $`\|\,\|_h`$ for $L^2$ with cell weights $h^3$, using the corresponding Parseval normalization. From [Repair §§2–3](Repair.md), for some $c(v)>0$,

$$
\sigma_{\min}(W(k)-I)\ge c(v)|k|.
\tag{3}
$$

Near zero this follows from the linear term with quadratic remainder. Away from zero it follows by compactness and the exclusion of all other zeros. The original walk fails this step. At fixed smooth $F$, with $D=-i\alpha\cdot\nabla$, the Taylor expansion over a fixed stencil gives $W_h F=F-i\delta D F+O(h^2)$. We use the same notation for smooth functions and their point samples when no confusion results.

The uncorrected delayed equation has residual

$$
F(t+\delta N_h)-U_hF(t)=
\delta Q_h(t)+O(h^2),\qquad
Q_h=(N_h-T)F_t+i m W_h\big[\beta(B_h-B)F\big].
\tag{4}
$$

Time offsets on the left are site dependent. Crucially **$W_h$ remains on the rough part of the mass term**. The smooth part of order $\delta$ cancels by (1). Only boundedness of $B_h$ is needed for the mass exponential remainder.

For a field $q$ define
$`\|q\|_{-1,h}^2=\sum_\ell |\widehat q_\ell|^2/(1+|\ell|^2)`$.
For $Q_h$ and its time derivative this norm goes to zero uniformly on compact time intervals. Indeed each fixed Fourier coefficient tends to zero by weak convergence and the smooth factors. The matrix $W(k)$ preserves the norm at each frequency. The high-frequency tail above $K$ is bounded in norm by the uniform $L^2$ bound divided by $K$. Uniformity follows from smooth time dependence and a finite time net.

Let $\Pi$ retain the constant mode. Solve the zero-mean problem

$$
(W_h-I)\chi_h=\delta(I-\Pi)Q_h .
$$

By (3), $`\|\chi_h\|_h\le C\|Q_h\|_{-1,h}`$ and the analogous bound holds for time derivatives. Thus the correction goes to zero. It is an auxiliary field for the proof. The walker never has to compute a spatial inverse.

Put $f=F+\chi_h$. In its delayed equation the leading oscillation in (4) cancels. The remaining terms have norm at most
$`C[h^2+\delta(|\widehat Q_0|+\|\chi_h\|_h+\sup_s\|\partial_s\chi_h\|_h)]`$
with the time supremum over the next $`N_*\delta`$. For the varying delays use the integral of the derivative times the diagonal indicator of sites still waiting, which has norm at most one. The residual is $o(\delta)$.

Lift $f$ to the full slots by putting $f_x(t+(N_h(x)-j)\delta)$ in slot $j$. All internal shifts are now exact and the first-slot error is exactly the delayed residual. The lift is close to the simple duplication of $F(t)$ by the same derivative bound and the bounded slot count. Unitarity implies that at most a fixed time divided by $\delta$ such errors add in norm. Thus the total error tends to zero. More precisely, allowing the initial error separately, the bound is

```math
O_{\rm time}\!\left(h+\sup_s(\|Q_h(s)\|_{-1,h}+\|\dot Q_h(s)\|_{-1,h})\right).
```

**Failure preserved.** Dropping $W_h$ in (4) led to an incorrect trial estimate. Use constant waiting, $B_h=1+b(-1)^{x_1/h}$ on an even grid, and spatially constant data of positive $\beta$. The alternating component sees $e^{-2i\phi\beta}$, so the old residual divided by $\delta$ tends to $2|mb|\sin\phi$ for unit input. With $b=1/4,m=1.1,v=1/3$ the measured ratio at 2,048 points is 0.18333336 for the old correction and 0.00010937 for the corrected one. The calculation uses the exact two Fourier components.

## 4. Two site types and a fixed range

For any smooth fraction $p(x)\in[0,1]$ use types $(1,B_0)$ and $(2,B_1)$. In each row along the first axis let $`P_k=\sum_{j<k}p(x_j)`$. Choose an offset $r\in[0,1)$ and write

$$
b_j=\lfloor P_{j+1}+r\rfloor-\lfloor P_j+r\rfloor .
$$

Each is zero or one. The partial sums of $b_j-p(x_j)$ have magnitude at most one. The row average error is $O(h)$. Subtract it to obtain a periodic discrete difference of a bounded sequence, since even the adjusted partial sums have magnitude at most two. Multiplication by any smooth factor preserves this form up to $O(h)$ by the finite difference product rule. The multiplier $1-e^{-ih\ell_1}$ has magnitude at most $h|\ell_1|$. This proves the negative norm bound $O(h)$ in §3. The same holds with smooth time derivatives. In three dimensions the estimate follows by the uniform row bound and Parseval, without controlling transverse differences of the offsets.

More generally *any* weak limit of these two types satisfies

$$
T=1+p,\qquad B=B_0+(B_1-B_0)(T-1).
$$

This equation follows site by site before passage to a limit. For a reference at $T=B=1$, and a weak inverse-distance field with the measured first-order spatial response of Einstein gravity, the linear slope has to be $1/2$. Thus this binary version forces $B_1=3/2$ and **$B=(1+T)/2$**. [Stretch](Stretch.md) shows how to test the second-order price of that identification. It applies to a common fixed spatial gate and the two specified material types. It cannot be imposed on a design where other gates change with the bit.

A third, noncollinear type allows a patch of values inside the triangle spanned by the three pairs $(N,B)$. Necessity follows by averaging. Sufficiency follows by approximating the desired local fractions on shrinking cubes containing increasing numbers of sites, rounding the counts and using uniform continuity of test functions. The existence of such preparations does not choose the fractions or determine which matter produces them.

## 5. Spectral completeness in a bounded frequency window

A normalized eigenstate with bounded $E_h$ and release field $f_h$ has slots $e^{-iE_h\delta(N_h-j)} f_h$. The eigenvalue relation and (3) imply

```math
\|\nabla I_h f_h\|_2\le \frac{v}{c(v)}
 (|E_h|N_*+|m|b^*)\|f_h\|_h ,
```

where $I_h$ is centered Fourier interpolation. This follows by subtracting identity in the release equation and using $|e^{ia}-1|\le |a|$. Fourier truncation gives strong compactness. The piecewise constant representative differs from the interpolation in $L^2$ by at most $`\sqrt3h\|\nabla I_h f_h\|_2`$, by applying grid Parseval to a shift within a cell and integrating that shift.

Along a convergent subsequence test $i(U_h-I)f_h/\delta$ against smooth spinors. Move $W_h-I$ to the smooth test, using the adjoint Taylor expansion. The mass term converges by strong convergence of $f_h$ and weak convergence of $B_h$. The right side converges to $ETf$. Thus $Hf=ETf$. Slot inner products of bounded-frequency eigenvectors differ from $`\langle f_h,N_h f'_h\rangle_h`$ by $O(\delta)$. Their limits are the weighted inner products. Orthonormality survives, ruling out extra multiplicities or spectral pollution.

Conversely each limiting eigenfunction is smooth by the elliptic estimate. Its trial in §3 has the same exponential time dependence. Its residual is $o(\delta)$, and finitely many orthonormal eigenfunctions give trials with Gram matrix approaching identity. On the complement of a fixed isolating frequency window about $E$, the spectral distance of the unitary from $e^{-i\delta E}$ is bounded below by a positive constant times $\delta$. The spectral theorem thus puts all but $o(1)$ of each trial in the window. This gives at least the required dimension. Combining the bounds proves the multiplicity claim. It does not constrain high-frequency phase differences in a populated many-body state.

**A stronger forced-response check.** Let $J_h$ duplicate continuum cell averages onto active slots. Its adjoint sends a slot field $g$ to $T^{-1}\sum_j g_{xj}$ within each cell. For fixed nonreal $z$, $\lambda=e^{-i\delta z}$ and $D_h=i(V_h-\lambda I)/\delta$, one has

```math
\|D_h^{-1}-J_h(\mathcal A-z)^{-1}J_h^*\|_{\rm op}\longrightarrow0 .
```

Indeed $`\|D_h^{-1}\|\le\delta/||\lambda|-1|`$ is bounded. For any unit sources $g_h$, let $q=D_h^{-1}g_h$. Iterating the slot equations from $f=q_{N_h}$ gives slots equal to $f$ up to $O(\delta)$ in total norm and

$$
 i(U_h-\lambda^{N_h})f/\delta=\sum_{j=1}^{N_h}\lambda^{j-1}g_{h,j}.
$$

The right side is bounded by the finite slot count. The preceding derivative estimate with an added bounded source yields a strongly convergent subsequence of release fields. Take a further subsequence with $`J_h^*g_h`$ weakly converging to $g$. Testing as before gives $(H-zT)f=Tg$. Compactness of the continuum resolvent now gives strong convergence of $`(\mathcal A-z)^{-1}J_h^*g_h`$ to the same $f$. Duplication of cell averages is uniformly bounded and approximates $f$ in the indicated slot norm. The difference therefore vanishes on a subsequence of every sequence of unit sources, proving the operator-norm claim by contradiction.

The usual self-adjoint version follows too. Define $A_h$ by assigning eigenvalue $\omega$ to a mode of $V_h$ of phase $e^{-i\delta\omega}$ with $\delta\omega\in(-\pi,\pi]$. Then $`\|D_h^{-1}-(A_h-z)^{-1}\|=O_z(\delta)`$. Indeed $[i(e^{-i\xi}-1)]^{-1}-1/\xi$ has a removable singularity at zero and is uniformly bounded for $\xi=\delta(\omega-z)$ in this strip for small $\delta$. The other difference term $(e^{i\delta z}-1)/(\omega-z)$ is uniformly $O_z(\delta)$. This spectral logarithm is used to compare operators and is not a step that the finite device performs.

[Clock.lean](../../collection/The-Ninth-Tick/Clock.lean) proves the isometric accumulation bound, slot recurrence elimination and an inverse estimate summed over frequencies under its scalar hypotheses. Compactness, Taylor expansion, continuum limits and material assumptions are written arguments.

## 6. Numerical tests and limits

[binaryclock.py](../../collection/The-Ninth-Tick/binaryclock.py) takes $v=1/3$, $m=1.1$, transverse momenta $0.75,0.5$ and $p(x)=0.5+0.35\cos x$. Transverse translation invariance allows continuous Bloch sectors, or compatible larger transverse periods. The longitudinal direction has period $2\pi$. The test evolves nonconstant four-component data to time $\pi$. The comparison independently diagonalizes the symmetrized continuum operator using Fourier differentiation. Its 128- and 256-point results agree within $10^{-10}$ for the chosen smooth data. The two offsets are 0.1 and 0.6. The last column compares the eight frequencies nearest zero for offset 0.1 by independently constructing the whole finite slot unitary.

| Samples | Relative state error, first | Second | Largest frequency error |
|---:|---:|---:|---:|
| 16 | 0.83644 | 0.79168 | 0.10770 |
| 32 | 0.43986 | 0.46938 | 0.07485 |
| 64 | 0.25153 | 0.25133 | 0.04412 |
| 128 | 0.13294 | 0.13125 | 0.02315 |
| 256 | 0.06811 | 0.06761 | Not computed |

The [saved results](../../collection/The-Ninth-Tick/binaryclock.json) include the failed trial. [clockwalk.py](../../collection/The-Ninth-Tick/clockwalk.py) separately checks the earlier unrepaired walk with an increasing number of slots, a time tick $h/K$, rounded $N_h\approx K T$ and smooth $B$. Its [finite results](../../collection/The-Ninth-Tick/clockwalk.json) illustrate a prepared wave only. Neither the no-extra-mode result nor the bounded-slot theorem applies to that control.

Curved quantum walks are established constructions. See [Arrighi and Facchini](https://arxiv.org/abs/1609.00305) and [Arrighi, Di Molfetta and Facchini on discrete choices](https://arxiv.org/abs/1711.04662). The results here concern this waiting rule, the specific coercive spatial step and the stated topology of convergence. The target is one-particle propagation with prescribed stationary registers. The proof does not generate them dynamically from stress or solve gravity.
