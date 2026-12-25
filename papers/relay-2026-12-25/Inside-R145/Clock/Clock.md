# An internal pointer that writes while the signal keeps moving

**Written derivation [D] · Units with $\hbar=J=1$.**

A single clock hop can perform a measurement coherently. A complication is that the measured quantity continues to evolve during the passage of the clock. We bound that error, including the effect of the pointer on the signal. We also show how to realize the [R144 spin echo](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R144/Echo/README.md) with a bounded number of spins per preparation and readout term.

## 1. What the clock must accomplish

Let $H_s$ be either setting of a time-independent signal Hamiltonian. At the planned time $T$ a binary observable $B=B^\dagger$, $B^2=I$, has error probability $e_s$ on the freely evolved signal in setting $s=\pm1$. Error means reading $-s$ when $s$ was correct. The signal initially has the same state $\rho$ in both settings. Its initial state, phase convention, and the timing calibration are supplied. Suppose $B$ is supported in the laboratory.

Attach a three-state pointer with positions blank, plus and minus. Let $F_\pm$ swap blank with the indicated sign and fix the third position. The unitary

$$
P_\pm=(I\pm B)/2,\qquad U=P_+\otimes F_+ +P_-\otimes F_-
$$

writes the observable into a blank pointer. With $H=H_s\otimes I$ on signal and pointer, define

```math
\Delta=U^\dagger H U-H,\qquad
\|\Delta\|=\|[H,U]\|\le\|[H_s,B]\|=:\lambda_s.
```

Indeed $[H,U]=[H_s,B]\otimes(F_+-F_-)/2$. Any finite pointer unitaries sending the blank to two orthogonal nonblank outcomes obey the same bound.

Use a finite clock with Hamiltonian $K$ and a projection $Q$ labelling the written side. Write $\chi(t)=e^{-itK}\chi_0$ for its **free** motion, with $`\|\chi_0\|=1`$ and $Q\chi_0=0$. On clock, signal and pointer define

$$
W=(I-Q)\otimes I+Q\otimes U,\qquad
H_{\rm all}= I\otimes H+ W(K\otimes I)W^\dagger.
$$

On a path cut at a single edge, this replaces only the forward hop across that edge by the hop times $U$ and the backward hop by its adjoint. The hop's norm is unchanged. The projection on the entire written side appears in the analysis. No detector spanning all those clock sites is required. A spin exchange clock with one excitation implements the controlled hop by dressing the exchange on that bond. The Hamiltonian preserves this sector. Applying gates by a moving clock has a long history in [Hamiltonian computation](https://arxiv.org/abs/1712.07395).

Define the wrong-side probability $q(t)$ for the free clock as $`\|Q\chi(t)\|^2`$ before $T$ and $`\|(I-Q)\chi(t)\|^2`$ from $T$ onwards. Then at every $t\ge T$ the actual probability of blank or incorrect sign satisfies

```math
p_{\rm bad}(t)\le
\min\left\{1,
\left[\sqrt{q(t)+(1-q(t))e_s}
+\lambda_s\int_0^t\sqrt{q(r)}\,dr\right]^2\right\}.
```

This accounts for all runs, including any failure to write. The clock trajectory appearing here is computable without the signal.

**Proof.** In the coordinates rotated by $W^\dagger$ the true generator is $K\otimes I+I\otimes H+Q\otimes\Delta$. The initial vector in these coordinates is unchanged. Purify any mixed signal using a passive mathematical reference. Compare to the product of $\chi(t)$ and a vector on signal, pointer and reference. That vector evolves under $H$ up to $T$, then under $H+\Delta=U^\dagger H U$. This switch belongs only to the comparison calculation. The apparatus Hamiltonian is constant.

The residual of the product in the true equation is bounded by $\lambda_s\sqrt{q(t)}$ on both intervals. The vectors meet continuously at $T$. Variation of constants and unitarity bound the distance to the true vector by the integral in the display. Rotate back by $W$. On the $Q$ part of the comparison vector at $t\ge T$, the signal and pointer have evolved by

$$
U e^{-i(t-T)U^\dagger H U}e^{-iTH}
=e^{-i(t-T)H}U e^{-iTH}.
$$

Thus the pointer on this component has error probability $e_s$, since $H$ leaves the pointer alone. Bound the error probability on the orthogonal clock component by one. Projecting onto the bad pointer outcomes cannot increase the vector distance. The triangle inequality gives the stated estimate.

For a selected interval $[t_0,t_1]$ after $T$, an error tending uniformly to zero follows from $e_s\to0$, $\sup_{t_0\le t\le t_1}q(t)\to0$ and $`\lambda_s\int_0^{t_1}\sqrt{q(r)}\,dr\to0`$. No claim of a permanent record follows. A finite clock can return.

## 2. A physical preparation and short interactions

The spin example uses a family of anticommuting Hermitian involutions $c_j$ and $C(v)=\sum_j v_j c_j$ with real coefficients. The signal has skew coefficient generator $M$ defined by $-i[H_s,C(v)]=C(Mv)$. In R144, $H_s=-i\sum_j c_jc_{j+1}$ over the active bonds and $`(Mv)_j=2(v_{j-1}-v_{j+1})`$ with missing edges omitted.

Add an inert lab generator $`c_*`$ anticommuting with all active ones. Write $`D(v)=i c_* C(v)`$. Every $D(v)$ for a unit vector is a Hermitian involution. The inert generator commutes with the signal Hamiltonian, so the evolution of $D(v)$ is exactly $D(e^{tM}v)$. For launch and readout unit vectors $a,b$ set

$$
A=D(a),\qquad B=D(b),\qquad \rho=(I+A)/N.
$$

Here $N$ is the Hilbert space dimension of the signal including the inert site. In the spin representation $`\mathrm{Tr}\,D(v)=0`$ and $\mathrm{Tr}(D(v)D(z))/N=v\cdot z$. These facts follow by anticommutation and cyclicity. The setting-dependent error and the error-rate coefficient are

```math
e_s=\frac{1-s\,b\cdot e^{TM}a}{2}=\frac{\|e^{TM}a-sb\|_2^2}{4},
\qquad
\lambda_s=\|Mb\|_2 .
```

The formula for $\lambda_s$ follows from $-i[H_s,B]=D(Mb)$ and $`D(z)^2=\|z\|_2^2 I`$. The two-generator encoding has the same probabilities as the odd-string readout in R144. Its advantage is that a suitable laboratory realizes both observables on a few neighbouring spins.

**Laboratory layout.** Work just in the real coefficient space of the laboratory. The remote change is entirely outside. Let $M_0$ be the skew generator restricted to the laboratory. Let the fixed seed space $V_0$ be spanned by the inert coordinate, $a,b$ and the boundary direction coupled to the exterior. Its dimension $r$ is at most four in R144. Include *all* boundary directions for a more general interface, assuming their number remains bounded. The basis and its calibration must be common to both settings.

Construct

$$
V_{j+1}=V_j+M_0V_j,\qquad L_j=V_j\ominus V_{j-1},\qquad V_{-1}=0.
$$

Only $M_0 L_j$ can add directions at step $j+1$. Thus $\dim L_{j+1}\le\dim L_j\le r$. Moreover $M_0 L_j$ lies in $V_{j+1}$ and is orthogonal to $V_{j-2}$, since $M_0^\mathsf T=-M_0$ and $M_0V_{j-2}\subseteq V_{j-1}$. Couplings therefore connect only equal or adjacent blocks. The unused orthogonal complement at termination is invariant and decoupled from the exterior. It can be omitted or put in independent two-dimensional skew blocks and zero modes. This is the [block Lanczos construction](https://arxiv.org/abs/2001.02926) in real skew coordinates.

Order the nonempty blocks in reverse with the seed closest to the exterior. Use one spin per coordinate and realize each new $c_j$ by the product of $Z$ on earlier spins followed by $X_j$. A bilinear $i c_j c_k$ acts only on the interval from $j$ to $k$. For any skew matrix in this basis the signal Hamiltonian is $`\sum_{j<k}(i/2)M_{jk}c_j c_k`$. This realizes the same coefficient evolution by direct commutation. The transformed internal lab terms involve at most $2r$ consecutive spins. For the R144 chain $A$ and $B$ involve at most four. Choose the original boundary direction as the last vector of the seed, possible since $a,b$ vanish there. Then the crossing bond is the original nearest-neighbour unit coupling, the exterior terms remain unchanged and the remote setting is still at distance $d$. No property of an unknown setting enters this choice.

Only the transformed signal laboratory is being engineered. This exhibits a new bounded-range realization with the required probability law. It does not claim a fixed physical spin chain can be rewired or transformed for free. For R144 the entry bound $|M_{jk}|/2\le2$ follows from $`\|M\|\le4`$. The R144 budget bounds the norm across each full exterior cut by one. It allows these terms inside the laboratory. A local layout can place the two clock sites of the controlled edge, pointer and seed next to each other. The clock and the remaining lab spins occupy additional space. Constant support does not restrict the detector to two-body interactions.

**Resource account.** In this basis the exterior is initially maximally mixed. The signal has entropy deficit one bit relative to the normalized identity, all held in the small seed. Tensoring with a pure clock and blank pointer in combined dimension $R$ changes the squared normalized Hilbert–Schmidt norm of the full density perturbation to $2R-1$. Explicitly the perturbation is $R(I+A)\otimes|\mathrm{ready}\rangle\langle\mathrm{ready}|-I$, up to order of factors. Thus $\log R=o(d)$ suffices for the preparation condition in R144. If there are $n$ physical clock qubits, count the full factor $2^n$ even for a single-excitation clock. Initial purity, an agreed start, couplings and calibration are inputs. A maximally mixed exterior is an assumption about the prepared ensemble. The calculation derives no thermodynamic preparation protocol.

## 3. A sharper coefficient estimate for the original echo

Take the normalized compact envelope from R144,

```math
f_w(x)=\frac{\cos^4(\pi x/(2w))}{\sqrt{35w/64}}
\quad (|x|<w),
```

zero elsewhere with integer $w\ge3$. For every real shift $y$, the vectors of first and third derivative samples on the integer line have norms

```math
\|f'_w(\cdot-y)\|_2=\frac{2\pi}{\sqrt7\,w},
\qquad
\|f'''_w(\cdot-y)\|_2=\frac{4\pi^3}{\sqrt7\,w^3}.
```

Indeed, before normalization and scaling the envelope is $3/8+\cos(\pi x)/2+\cos(2\pi x)/8$. Its first derivative has sine coefficients $-\pi/2,-\pi/4$ and its third derivative has coefficients $\pi^3/2,\pi^3$. Over the $2w$ samples in a shifted period the two sine vectors are orthogonal with squared norm $w$ each. Endpoint samples of both derivatives vanish. The zero extension is three times continuously differentiable.

The readout is the alternating-sign envelope supported strictly inside the lab. The centered difference is an integral of the first derivative over a length of two, with coefficient two in $M$. Thus

```math
\lambda_s\le\frac{8\pi}{\sqrt7\,w}.
```

For the R144 travelling envelope the norm of the residual in the centered difference equation is bounded by $2/3$ times the third derivative norm above. This follows by writing Taylor remainders in integral form on each of the two unit intervals and then using the triangle inequality for the vector of samples. The signed image construction multiplies that norm by at most $\sqrt2$ because the two contributing halves are disjoint. At $T=(2d+3+4w)/4$, under the same boundary conditions as R144, the image differs from the target by one lattice shift. Integrating its first derivative bounds that discrepancy. Hence at the midpoint

```math
\sqrt{e_s}\le \frac12\left(
\frac{8\sqrt2\,\pi^3T}{3\sqrt7\,w^3}+\frac{2\pi}{\sqrt7\,w}
\right).
```

These constants apply to the specific R144 trajectory. The general clock argument takes the corresponding $e_s,\lambda_s$ of whatever model is actually used.

## 4. Can the pointer be checked more than once?

For fixed inspection times let $P_j$ now denote the success projectors in the Heisenberg picture of the complete undisturbed apparatus, and let $p_j$ be their respective failure probabilities in independent undisturbed runs. The probability of *any* failure in a single sequence of ideal projective readouts obeys [Gao's quantum union bound](https://arxiv.org/abs/1410.5688),

```math
1-\|P_m\cdots P_1\psi\|^2\le4\sum_{j=1}^m p_j.
```

To see this for a purified state, write $\phi_0=\psi$, $\phi_j=P_j\phi_{j-1}$ and $`F=1-\|\phi_m\|^2=\sum_j\|(I-P_j)\phi_{j-1}\|^2`$. Telescoping inner products and using Cauchy–Schwarz gives

$$
F/2\le 1-\mathrm{Re}\langle\psi,\phi_m\rangle
\le\sqrt{\sum_j p_j}\sqrt F .
$$

The first inequality uses $`\mathrm{Re}\langle\psi,\phi_m\rangle\le\|\phi_m\|`$. This yields the claim, including $F=0$. If the undisturbed bound is $\epsilon_d$, any specified sequence with $m\epsilon_d\to0$ has vanishing probability of a blank or wrong sign anywhere in that sequence. This allows measurement back-action. The extra inspection operations and their scheduling are not supplied by the one internal write gate.

## 5. Reproduction and a check that failed

Run **python -B clock_check.py** with NumPy and SciPy. [Software checks](clock_check.py) · [Expected output](clock_check.txt)

The script compares the original and transformed coefficient evolutions, tests the norms of shifted envelope derivatives, and builds small spin matrices directly. A separate small signal coupled to a clock and pointer tests the gauge estimate and repeated readouts. The integral is bounded above with a rectangle rule and an explicit Lipschitz correction. This is a floating-point consistency check. It supplies no experimental validation.

An early numerical assertion treated the upper bound on the comparison vector's failure probability as an equality. That failed. In the unwritten clock component the comparison propagator after the nominal time can itself change the pointer. The proof charges the full weight of this component as possible failure. The test now checks the exact contribution on the written side and the inequality on the full vector. A separate numerical issue arose for almost dependent block directions. After singular-value rank selection the code orthogonalizes those directions against prior blocks again, then refreshes the basis by QR.
