# A reversible converter between two speeds of one field

**R169 · Coherent transport in three spatial dimensions**

[Overview](README.md) · [Checks](Checks.md) · [Numerical replay](hybrid.py) · [Results](hybrid.txt)

Suppose two pulses pass through the same piece of hardware. Each converts into the other with arbitrarily little loss. They can even interfere at a single detector. Must their speeds become equal at long wavelength?

**No.** In the model below the ratio of the two speeds tends to **three** as frequency goes to zero. The bulk field has four components. No fixed change of internal basis splits it into independent fast and slow fields. A stationary converter works in both directions, preserves time reversal and needs no arrival trigger. A receiver can read the pulse against a uniformly filled random background.

Both pulse types can use the fast route. The two free propagation speeds still differ even if conversion is almost perfect.

## 1. The motion

Start with a cubic lattice, a shared tick, and the irreducible spin-$`3/2`$ matrices $J_a$ with $[J_a,J_b]=i\epsilon_{abc}J_c$. Write $L_a=2J_a$. Each $L_a$ has eigenvalues $3,1,-1,-3$. On the one-particle space use the Fourier convention $\widehat f(k)=\sum_x e^{-ik\cdot x}f(x)$. Define

$$
D_a(k)=\exp(-ik_a L_a),\qquad U(k)=D_xD_yD_zD_zD_yD_x .
$$

Each factor shifts the eigencomponents along its axis by the indicated integer distances. The shifts involve finite range and local changes of basis. The order is the palindrome in the earlier R168 wave comparison. Its representation here is different.

Let $\Theta$ be the usual antiunitary spin reversal, acting at each site, with $\Theta J_a\Theta^{-1}=-J_a$ and $\Theta^2=-I$. In momentum space its complex conjugation also reverses momentum. Each shift is sent to its inverse. Because the order is palindromic, $\Theta U\Theta^{-1}=U^{-1}$.

Near zero momentum,

$$
U(k)=I-iH(k)+O(|k|^2),\qquad H(k)=4k\cdot J .
$$

Here frequency means the eigenphase per tick chosen continuously near zero. With $n=k/|k|$, diagonalizing $n\cdot J$ gives

$$
\det(\tau I-H(k))=(\tau^2-4|k|^2)(\tau^2-36|k|^2).
$$

There are two isotropic characteristic cones. Their sections have radii 2 and 6 in these coordinates. Any invertible common change of coordinates still gives two distinct cones.

For the exact dispersion, the spin-$`1/2`$ version of the product has determinant one and half-trace $\prod_a \cos(2k_a)$ by multiplication of Pauli matrices. Write $\cos\omega=\prod_a\cos(2k_a)$ with $0\le\omega\le\pi$. Its eigenvalues are $e^{\pm i\omega}$. The spin-$`3/2`$ representation is the symmetric cube, so the four eigenvalues of $U$ are $e^{\pm i\omega}$ and $e^{\pm 3i\omega}$. On the positive $x$ axis the real-space motion is especially simple. For $k_y=k_z=0$ the four components in the $J_x$ basis translate by $6,2,-2,-6$ sites per tick, exactly.

The spin-$`3/2`$ continuum spectrum has prior treatments, for example [Boettcher, equation (1) with the cubic coefficient zero](https://arxiv.org/pdf/1907.05354#page=1). Walks using general spin rotation matrices appear in [Miyazaki, Katori and Konno](https://arxiv.org/abs/quant-ph/0611022). The question pursued here is how much of that splitting survives an explicit test with a local converter and compact preparations. The model is a finite-range discrete-time wave evolution. It supplies no claim about fundamental spin-$`3/2`$ particles.

### A local tag cannot split the bulk

A translation-invariant orthogonal projector commuting with $U$ has a Fourier symbol $P(k)$. Suppose the symbol is continuous. In $[P(\rho n),U(\rho n)]=0$ subtract the identity from $U$, divide by $\rho$ and let $\rho$ tend to zero. Then $P(0)$ commutes with all the $J_a$. In a $J_z$ basis it is diagonal, and commuting with the raising operator forces all consecutive diagonal entries equal. Hence it is zero or the identity. A continuous projection has constant rank on the connected momentum torus, so this holds everywhere.

This excludes even a translation-invariant finite-range or absolutely summable projector labeling the two speeds. A direction-dependent spectral splitter singular at the origin is possible. A label attached to momentum in the homogeneous calculation does not imply a superselection rule for the apparatus.

For example, a maximal $J_z$ input decomposes in the $J_x$ basis with weights $(1,3,3,1)/8$. This follows by taking the symmetric cube of a spinor with equal weights. A collimated pulse can thus excite both speeds in both directions along the axis. Section 4 gives a compact packet argument.

### One outer ball can conceal both characteristic speeds

Here is the exact bulk region for a different question. Allow arbitrary spin preparations and all lattice momenta. Put a source and a detector in cubes of radius $W=o(t)$ with displacement $tv$ rounded to the nearest site. A one-mode transfer of probability tending to one is possible for some such $W$ exactly when $|v|\le6$. This assertion concerns the **homogeneous** $U$ with no slab. Our construction realizes the outer boundary and the slow sphere with momenta tending to zero. Interior preparations in general use fixed nonzero momenta.

For exclusion, let $S(k)$ be the spin-$`1/2`$ product. At real $k$ its phase obeys $|\nabla\omega|\le 2$ away from the degeneracies, since

$$
\frac{|\nabla\omega|^2}{4}
=\frac{\sum_a \sin^2(2k_a)\prod_{b\ne a}\cos^2(2k_b)}
 {1-\prod_a\cos^2(2k_a)}\le1 .
$$

The numerator is the probability of exactly one success for independent trials with probabilities $\sin^2(2k_a)$, the denominator that of at least one. For each unit vector $n$ this also gives

$$
\sup_k\log\rho(S(k+i\epsilon n))\le(2+o(1))\epsilon
\quad\text{as }\epsilon\downarrow0,
$$

where $\rho$ is spectral radius. To verify uniformity, take any convergent sequence of real base points. At a simple limiting spectrum use analytic perturbation of the two phases, which gives the claimed first derivatives. If $`S(k_*)=\pm I`$, all three real coordinates of $`k_*`$ are multiples of $\pi/2$. For either sign, the Hermitian directional generator $`i S(k_*)^\dagger\partial_n S(k_*)`$ has eigenvalues $\pm2$. Indeed its trace is zero by the determinant, and $`\mathrm{tr}\, S(k_*+s n)=\pm 2(1-2s^2+O(s^4))`$ gives the squared magnitude by unitarity. Near $`k_*`$ use the operator norm estimate from the Taylor expansion $S(k+i\epsilon n)=S(k)[I+i\epsilon S(k)^\dagger\partial_n S(k)+O(\epsilon^2)]$. Continuity gives the same upper coefficient 2.

The symmetric cube multiplies this exponent by three. For fixed small $\epsilon$, powers of the two-by-two $S$ cost at most a further factor $C_\epsilon(t+1)$ by upper triangularization, including repeated roots. Cubing and transforming back with the exponential weight $e^{\epsilon n\cdot x}$ bounds the transfer norm by

```math
C_\epsilon^3(t+1)^3\exp\!\big(\epsilon[(6+o_\epsilon(1)-n\cdot v)t+O(W+1)]\big).
```

If $|v|>6$ fix $n=v/|v|$ and then choose $\epsilon$ small enough for exponential decay. This applies to every single source mode and detector mode in the cubes.

For attainability choose the eigenbranch with phase $3\omega$. In any nonaxial unit direction $n$ take $\tan(2k_a)=s n_a$ with all cosines positive. Differentiation gives

```math
3\nabla\omega=\frac{6n}{\sqrt{1+s^2\sum_{a<b}n_a^2n_b^2+s^4\prod_a n_a^2}},
```

covering every positive speed below 6 as $s$ varies. Along $x$ take $2k_x=\pi/2$, $2k_y=\arccos(v_x/6)$, $k_z=0$, which also realizes zero. Permute for the other axes. The eigenvector is the symmetric cube of the simple spin-$`1/2`$ eigenvector, so it is smooth locally even if the cubed phase meets another band. With a smooth compact envelope of radius $W=\lceil t^{3/4}\rceil$ and that central spinor, the error in translation after adjusting a global phase is $O(W^{-1}+tW^{-2})$ by Taylor expansion. The first and second momentum moments in norm cost $O(W^{-1})$ and $O(W^{-2})$ by the finite-difference argument below.

Finally take $k=t^{-1/4}n$ for the boundary. On the ball of half this radius about the carrier, the phase Hessian and spin projection derivative are $O(t^{1/4})$ because the fundamental eigenvalue gap is of order $t^{-1/4}$ and $\omega(k)=2|k|+O(|k|^3)$ with smooth polar expansion. The velocity error is $O(t^{-1/2})$. The norm error is therefore $O(t^{1/4}/W+t^{5/4}/W^2+t^{1/2}/W)$, tending to zero. The tail outside that ball is included by the first moment bound. The same argument with the symmetrized product of two positive and one negative phase spinors gives the sphere of speed 2 at low momentum. An instrument reporting only the largest usable region would miss the difference.

## 2. What rotation symmetry can select

Consider a nonzero Hermitian linearized generator $H(k)=\sum_a k_a A_a$. Suppose its internal space is **one irreducible** spin-$`j`$ multiplet under continuous rotations, and its matrices transform as a vector, $[J_a,A_b]=i\epsilon_{abc}A_c$. Then $A_a=cJ_a$ with one real $c$.

Indeed $A_z$ commutes with $J_z$ and is diagonal with entries $b_m$. The vector identities imply $[J_+,[J_+,A_z]]=0$, where $J_+=J_x+iJ_y$. For every allowed pair of successive raises the nonzero ladder factors multiply $b_{m+2}-2b_{m+1}+b_m$. The entries therefore form an arithmetic progression, including the two-dimensional case. The trace vanishes since $iA_z=[J_x,A_y]$. Thus $b_m=cm$, and rotation gives the other components. A one-dimensional spin-zero space would force all $A_a=0$.

Under these assumptions, if **every mode** has the same nonzero absolute characteristic speed, then $j=1/2$. Integer spin would include a zero mode, and every larger half-integer has at least two nonzero absolute weights. Conversely spin $1/2$ works. This deduction requires all modes to count. Eliminating a longitudinal constraint or discarding a flat mode changes the question.

For several copies of spin $1/2$ on which rotations act identically, the same argument applied to each matrix block gives $A_a=\sigma_a\otimes B$ with $B$ Hermitian. Since $H(k)^2=|k|^2 I\otimes B^2$, one common speed $s>0$ requires and suffices that $B^2=s^2 I$. Rotation covariance alone leaves $B$ free. This argument **assumes** the rotational action on a calibrated momentum space. It cannot establish that physical space must have that symmetry.

## 3. A stationary converter

In the $J_x$ basis write $e_v$ for the normalized spin state with axial displacement $`v\in\{6,2,-2,-6\}`$. At each transverse position in the device, use only the six longitudinal sites $-6,\ldots,-1$. For positive $v$ put

$$
u_v=\frac1{\sqrt v}\sum_{\ell=-v}^{-1}|\ell\rangle e_v,\qquad
Q_+=|u_6\rangle\langle u_2|+|u_2\rangle\langle u_6|,\qquad
Q=Q_++\Theta Q_+\Theta^{-1}.
$$

The negative-velocity part acts on orthogonal modes. The whole $Q$ is invariant under $\Theta$. Define $G=\exp(-i\theta Q)$ at each transverse position, using the identity outside the device. Take the same physical tick at all times,

$$
F=G^{1/2}UG^{1/2},\qquad G^{1/2}=\exp(-i\theta Q/2).
$$

It satisfies $\Theta F\Theta^{-1}=F^{-1}$. Each mixing operation has bounded depth independent of the flight length because it acts on just six neighboring sites per transverse column. Different columns can act in parallel. For sources and targets outside that slab, $F^n=G^{1/2}(UG)^nG^{-1/2}$ gives exactly the amplitudes computed with $UG$.

In the strictly axial problem, before each free step the $v$ channels at the last $v$ sites of a positive lane are precisely those about to cross the plane. The converter mixes the normalized means, leaving all zero-sum differences alone. The means see

```math
S=\begin{pmatrix}\cos\theta&-i\sin\theta\\-i\sin\theta&\cos\theta\end{pmatrix}
```

in order $6,2$. They then leave the slab in the outgoing lanes. A nearly constant incident field over each group of sites is almost entirely in its mean. Grouping **flux** in this way is essential. A gate on just one of the six incident sites would miss most of the fast packet.

## 4. Compact conversion in three dimensions

A transversely uniform wave on an infinite plane requires infinite preparation. We show the conversion works on finite packets with all radii growing more slowly than the trip distance.

Let $T$ be a large integer and choose

$$
A=\lfloor T^{1/2}\rfloor,\qquad B=\lfloor T^{3/4}\rfloor,\qquad \mu=T^{-1/8}.
$$

Choose fixed nonzero smooth scalar envelopes $a,b$ supported in $[-1,1]$. Let $h_B(y,z)$ be the normalized product $b(y/B)b(z/B)$ on the transverse lattice. For $v=2,6$ let

$$
f_v(s)=N_v^{-1} a(s/(vA))e^{i\mu s/v},\qquad
N_v^2=\sum_{s\in\mathbb Z}|a(s/(vA))|^2 .
$$

The two carriers have the **same temporal frequency** $\mu$ and different longitudinal momenta $\kappa_v=\mu/v$. Write $\psi_v(r)$ for the normalized mode $f_v(x-vr) h_B(y,z)e_v$. Time zero in this notation is the instant the center crosses the slab. Cover $|y|,|z|\le B$ with converters and use no others.

**Claim.** With a fixed mixing angle and either input,

```math
\left\|F^{2T}\psi_v(-T)-\sum_{w\in\{6,2\}} S_{wv}\psi_w(T)\right\|=O(T^{-1/8}).
\tag{1}
```

In particular at $\theta=\pi/2$ the transfer probability into the desired other mode tends to one with error $O(T^{-1/4})$, by projecting the norm error orthogonally off that mode. No packet is selected by its arrival time during the flight.

### Long free legs

Here is a compact way to control the transverse spread without assuming exact axial momentum. Put $\lambda_v(s)=e^{-ivs}$ and $U_0(s)=U(s,0,0)$. For $\nu=y,z$ let $U_\nu(s)$ denote the corresponding transverse derivative of the full symbol at $(s,0,0)$. In the $J_x$ basis its diagonal is zero, since it is $-2iD_x L_\nu D_x$ and $L_\nu$ has zero diagonal in that basis. Solve

$$
\big(U_0(\kappa_v)-\lambda_v(\kappa_v)I\big)c_\nu
=-U_\nu(\kappa_v)e_v,\qquad c_\nu\perp e_v .
$$

The other three diagonal entries of the operator on the left have modulus at least a positive constant times $\mu$ for all sufficiently large $T$. Thus $`\|c_\nu\|=O(1/\mu)`$. Temporarily replace $e_v$ in the Fourier transform by

```math
d_v(k)=e_v+\sin k_y\,c_y+\sin k_z\,c_z .
```

In real space this adds only nearest transverse neighbors and leaves the longitudinal support unchanged. We use it as an auxiliary approximation. The actual input and output above are the uncorrected compact modes.

Let $\xi$ be the distance from $k_x$ to $\kappa_v$ on the momentum circle, and let $Y=|k_y|+|k_z|$ in the standard interval $[-\pi,\pi]$. Taylor expansion in the transverse components gives

```math
\|(U(k)-\lambda_v(k_x) I)d_v(k)\|
\le C\mu^{-1}(Y\xi+Y^2).
```

Indeed the zeroth-order term vanishes for every $k_x$. The linear coefficients vanish at $\kappa_v$ by construction and have derivatives bounded by $C/\mu$. Bounded second derivatives of the symbol, the $c_\nu$ bound and $|\sin u-u|\le C|u|^2$ on the interval control the remainder.

For the product envelope the root mean square of $\xi$ is $O(A^{-1})$, that of $Y$ is $O(B^{-1})$, and that of $Y^2$ is $O(B^{-2})$. By Parseval, multiplying by $1-e^{ik}$ takes a first spatial difference and squaring that multiplier takes a second difference. The smooth envelopes have corresponding norm bounds by the mean value theorem and normalization, after removing the carrier modulation. The inequality $|k|\le(\pi/2)|1-e^{ik}|$ on the interval proves the stated moment bounds. Longitudinal and transverse momentum weights factor.

The auxiliary mode differs from the actual one by $O(1/(\mu B))$. A single step differs from translating the auxiliary mode by $v$ by at most $C\mu^{-1}(1/(AB)+1/B^2)$. Over any leg of length at most $T$ whose translated supports avoid the slab at gate applications, unitarity and telescoping give total error

$$
O\left(\frac1{\mu B}+\frac{T}{\mu AB}+\frac{T}{\mu B^2}\right)=O(T^{-1/8}).
$$

This estimate also bounds any earlier leakage which the real gate might have intercepted. It uses the compact support of the comparison sequence, with the true unitary acting on the accumulated error. The same argument applies in the absence of the slab and to negative velocities by using their signed $v$ in the translation and their actual carrier momentum. Thus the four components of a single fixed input spin with a common small positive axial momentum can be resolved at four distant sites.

### Crossing window

Set $C_0=2A+10$. From $-T$ to $-C_0$ and from $C_0$ to $T$ the ideal supports are outside the slab. During the intermediate $2C_0$ ticks compare $UG$ with $U_0 G$ where $U_0$ acts only longitudinally. Along the comparison evolution every amplitude still has transverse profile $h_B$. All its columns within the support are treated identically. Since $`\|U(k)-U_0(k_x)\|\le C Y`$, the difference over the entire crossing is $O(A/B)$ by telescoping. The gate can be absent outside the finite square.

It remains to calculate the axial crossing. For the step at integer $r$, $`-C_0\le r<C_0`$, the arriving values in lane $v$ are $f_v(\ell-vr)$ at $-v\le\ell<0$. They are undisturbed on entering this last group, since each site belonged to the preceding, disjoint group one step earlier and only right-moving lanes are populated. Each emerging group immediately shifts to nonnegative positions and never returns. Compare that incident vector with the constant vector of values

```math
v^{-1/2}b_r,\qquad b_r=\frac{a(-r/A)e^{-i\mu r}}{\sqrt A\,\|a\|_{L^2}} .
```

A Riemann sum gives $`N_v=\sqrt{vA}\|a\|_{L^2}(1+O(A^{-1}))`$. The argument shifts by at most $1/A$ inside the envelope and the phase by at most $\mu$. Hence the group norm error is $O(A^{-1/2}(\mu+A^{-1}))$. The same bound describes the ideal outgoing group in lane $w$ using $w^{-1/2} b_r$ before its shift. The gate maps the constant incident group to the indicated combination of constant outgoing groups. Different crossing times occupy disjoint final spatial groups in each lane. Summing squared errors over $O(A)$ groups gives norm error $O(\mu+A^{-1})$. At $\pm C_0$ all relevant groups are included.

Combining the two legs and the crossing proves (1). The argument also proves the coherent superposition statement by linearity. For $\theta=\pi/4$, the inputs $(\psi_6(-T)\pm i\psi_2(-T))/\sqrt 2$ give limiting probabilities one and zero, respectively, at the **same fast output**. Preparing these two-arm inputs requires relative phase control across two separated source regions. The one-arm conversion claim needs no such preparation.

## 5. What a finite reader can check

Lift the walk to the number-conserving fermion evolution on a finite box large enough to avoid returns around the boundary. Filling all modes independently with probability $p$ gives a state invariant under any single-particle unitary, since its density matrix depends only on total number. Overwrite one normalized mode with the input bit $b=0,1$. For a readout mode with squared transfer amplitude $q$, its final occupation probability is $p+(b-p)q$ by resolving the readout along the evolved input mode and its orthogonal complement. Guessing the bit from that occupation succeeds with probability $(1+q)/2$ for equal priors. Only one bit is written and one mode read. At fixed $`0<p<1`$ the cost in relative entropy of overwriting that mode is $-\log p$ for input one and $-\log(1-p)$ for zero, independent of the trip length.

The device costs still matter. The packet occupies $O(AB^2)$ lattice cells and the slab contains $O(B^2)$ fixed local mixers. A programmed mode sorter on a bounded-degree spanning tree can eliminate amplitudes from leaves toward a root in depth $O(A+B)$ by parallel two-mode rotations, ordering the bounded number of children sequentially at each node. This assumes access to staging or storage during preparation and collection. The test uses a shared duration, grows the equipment with the trip, and makes no assertion of bounded total hardware or work. A finite periodic implementation can take the side lengths much larger than the total maximum travel.

### Numerical comparison

The [replay](hybrid.py) uses $T=24$, longitudinal radii $12v$, transverse radius 500 and $\mu=0.4$. The scalar envelopes are $\cos^2(\pi s/2)$ on $|s|\le1$, zero outside. This finite illustration uses a much broader transverse apparatus than its trip length. It checks the stationary gate and interference at accessible matrix sizes. The shrinking ratios of aperture to distance in Section 4 follow from the estimates with the stated smooth envelopes.

| Input and detector | Angle | Squared transfer amplitude |
| --- | ---: | ---: |
| Fast to slow | 0 | below 0.000000002 |
| Fast to slow | $\pi/2$ | above 0.948 |
| Slow to fast | $\pi/2$ | above 0.949 |
| Two arms, bright phase, fast detector | $\pi/4$ | above 0.966 |
| Two arms, dark phase, same detector | $\pi/4$ | below 0.00045 |

In the finite test the gate is repeated across an entire transverse torus. The calculation uses 81 transverse Fourier pairs and evolves every longitudinal site and all four spin components in each retained pair. Each matrix element is weighted by the input transverse spectral mass at that pair because input and target share their transverse profile. By unitarity the complex amplitude of all omitted pairs combined has modulus at most their total mass, about $0.0000387$. The [reported ranges](hybrid.txt) include that allowance. They are numerical checks without rigorous interval control of floating-point arithmetic. The replay also checks reversal of the full tick on a smaller torus, the matrix dispersion, the linearization and the rank of the simultaneous commutator map.

## 6. What survives the counterexample

The same clock can compare two passage times over the same number of sites. After conversion the outgoing momentum changes so that the central temporal frequency is maintained. Sending at a lower frequency does not merge the speeds. The branches belong to one rotational multiplet, participate in one static unitary law and can add or cancel in a detector. A common clock rescaling would change both speeds together.

The assumptions include a time step, a cubic array of contacts, controllable internal modes and free linear motion outside a local device. The example does not treat generic many-body interactions, derive the preparation rules or exhibit microscopic Lorentz invariance. The speed ratio is a prediction for this model. For the broader programme the obstruction is that even high-fidelity conversion and rotational covariance of a single long-wavelength multiplet leave more than one characteristic surface available. A principle selecting one physical cone must add a restriction that the present field fails.
