# Which tensor does a quiet meter select?

[Guide](One-Axis-Is-Not-Enough.pdf) · [Calibrated pulse](Pair.md) · [Silent controls on a lattice](LocalTensor.md) · [Bounded readouts](Soft.md) · [Checks](TensorChoice.py) · [Output](TensorChoice.txt)

A single rod can get exactly the expected answer from a scalar wave. Even turning the rod and repeating the same experiment along every new axis leaves an ambiguity. A more informative test combines several orientations **before** measuring the fluctuation.

**[P] Conditional result in three spatial dimensions.** Assume a stationary homogeneous positive-frequency field on one massless cone, ordinary rotations, and a causal mean commutator. Use matched symmetric tensor controls. One compact control with exactly zero variance restricts the observed range to the plane of two transverse traceless components that rotate through **twice** the angle of the apparatus. We derive the full remaining family of possible response and noise tensors.

* If the spectral numerator grows no faster than the fourth power of frequency over the whole high-frequency tail, one further, finite-duration measurement of nonzero strength fixes the entire two-point law. The two circular polarizations must have equal strength even without a reflection postulate.
* With any known higher power bound, a finite list of tones suffices. A nonzero static result fixes the leading long-wave strength even when the power bound is unknown.
* With no known bound on derivative order, **no finite list of the specified linear measurements** can certify the exact frequency dependence. There are positive, causal alternatives matching the list exactly.

These are implications from exact expectation values. The quiet control and gain have not been measured in this project. The assumptions supply a spatial metric, rotations, a propagation speed and the massless dispersion. They do not follow from finite access. Section 4 gives a finite-error bound and spells out what a binary meter would have to measure.

## 1. What is assumed

Write $E_{ij}=E_{ji}$ for six centred Hermitian observables, treated as spacetime distributions. Use the ordered tensor product pairing $Q:H=\sum_{ij}Q_{ij}H_{ij}$, so a mixed entry occurs twice. A real smooth control of compact support specifies one linear combination of observables. The same calibration is used for perturbing and reading. Put $c=1$. Assume the connected two-point function has the form

```math
 \langle E_A(t,x) E_B(0,0)\rangle
 =\int e^{-irt+i k\cdot x}\,dS_{AB}(k),\qquad r=|k|.
```

Here $A,B$ index an orthonormal basis of symmetric tensors. The matrix measure $dS$ is positive semidefinite and grows at most polynomially as a measure. There is no atom at $k=0$. This is a positive-frequency assumption on the state, stronger than stationarity. Removing the atom excludes an arbitrary spatially and temporally constant random tensor.

Require covariance under simultaneous proper rotations of positions and tensor indices. Assume the mean commutator vanishes for $|x|>|t|$, as a distribution. Define the response using the kick $e^{i\lambda X}$ and the derivative $i\langle[Y,X]\rangle$ for a later readout $Y$. No Lorentz boosts, field equations for massive sources, transverse constraints, or tensor polarizations are imposed.

**Why the spectral weights cannot hide on isolated rings.** The commutator Fourier transform in space has terms $e^{-irt}dS(k)-e^{irt}dS(-k)^{\mathsf T}$. Differentiating in time is legitimate after spatial testing, since $dS$ has polynomial growth. Its derivative at time zero times $i$ has position support only at the origin by causality. Thus
$$
 r[dS(k)+dS(-k)^{\mathsf T}]=M_0(k)\frac{d^3k}{(2\pi)^3} \tag{1}
$$
for a polynomial matrix $M_0$. Indeed a distribution supported at one point depends on finitely many derivatives there. On a fixed compact neighbourhood use its finite order $m$. Subtract the order-$`m`$ Taylor polynomial of a test function near that point and cut the remainder down to a shrinking ball. Its derivatives through order $m$ tend uniformly to zero by Taylor's theorem, even with the cutoff. This proves the finite-derivative statement. Its Fourier transform is polynomial.

Both measures added on the left are positive. Away from zero neither can have any singular part. One may take the trace first and use positivity of every two-by-two minor. We may therefore write
$$
 dS(k)=\frac{M(k)}{2r}\frac{d^3k}{(2\pi)^3}.
$$
At this stage only $[M(k)+M(-k)^{\mathsf T}]/2$ is known to be polynomial. Retaining this distinction matters if the field has a preferred handedness.

## 2. A single compact null experiment

Pick a real smooth $f(t,x)$ with compact support, radial in $x$, of nonzero integral. Pick a unit axis $a$ and a length $l>0$. Form the real control
$$
 F_{ij}=\delta_{ij} f+\frac l2(a_i\partial_j f+a_j\partial_i f). \tag{2}
$$
Measure the centred variance of $E(F)$. **The extra premise is that this variance is zero.** A sum of variances of separately read components would be a different experiment. The apparatus must coherently combine the weighted components, including the mixed ones.

With $S(a,k)=(ak^{\mathsf T}+ka^{\mathsf T})/2$, the control on the mass shell is $\widehat f(r,k)[I+i l S(a,k)]$ up to the Fourier sign convention. The common filter is nonzero for almost every $k$. Along each ray its restriction is analytic and nonzero at zero, so any zeros are isolated. By (1) they carry no hidden spectral mass. The variance is the integral of a nonnegative quadratic form. It vanishes only if $M$ annihilates the indicated column almost everywhere.

By rotation covariance the same test with $a$ replaced by each of $\pm e_1,\pm e_2,\pm e_3$ has zero variance. Taking sums and differences yields
$$
 M I=0,\qquad M S(e_j,k)=0\quad (j=1,2,3).
$$
Only finitely many almost-everywhere statements were combined. Since $M$ is Hermitian its range is orthogonal to these four directions. Every observable polarization $Q$ in the range has zero trace and $Qk=0$. For $k\ne0$ this space is two-dimensional.

To see why both terms in (2) matter put $n=k/r$, $P=I-nn^{\mathsf T}$. A scalar with tensor coupling $r^2 P/\sqrt2$ is local in the differential sense and transverse. A scalar with coupling $r^2(nn^{\mathsf T}-I/3)$ is traceless. Neither passes the whole test. The first has, on every single rod $Q=aa^{\mathsf T}$, exactly the same power as the unit transverse traceless law below,
$$
 \tfrac12 r^4(Q:P)^2=r^4 Q:\Pi Q.
$$
Thus isotropy, positivity and locality alone do not resolve even this simple ambiguity.

## 3. What causality then fixes

For a symmetric matrix $Q$ put $C v=n\times v$ and define
$$
 \Pi Q=PQP-\tfrac12 P(P:Q),\qquad
 JQ=\tfrac12(CQP-PQC).
$$
Both vanish on the four excluded directions. With $n=e_3$ an orthonormal basis of the remaining plane is
$$
 U=(e_1e_1^{\mathsf T}-e_2e_2^{\mathsf T})/\sqrt2,\qquad
 V=(e_1e_2^{\mathsf T}+e_2e_1^{\mathsf T})/\sqrt2 .
$$
Here $JU=V$, $JV=-U$ and $\Pi$ is the identity. A physical rotation about $n$ through $\theta$ rotates this plane through $2\theta$. The two complex circular combinations transform by $e^{\pm 2i\theta}$. This is the precise rotation content meant here by helicity two.

A matrix commuting with all those rotations is a linear combination of the identity and $J$ on that plane. Hermiticity therefore gives $M=a(r)\Pi+i b(r)J$ with real $a,b$ and $a\ge |b|$. For an almost-everywhere density one can first average its rotated versions over the rotation group. Covariance of the measure preserves the density almost everywhere and gives this form at almost every radius. Since $P$ is even and $J$ is odd in $n$ and skew under transposition, $M(-k)^{\mathsf T}=M(k)$. Now (1) gives $M=M_0$. Use this continuous polynomial representative. Covariance and positivity extend to all $k\ne0$.

On a signed coordinate axis the diagonal coefficient is an even polynomial and the imaginary off-diagonal coefficient an odd polynomial in the signed wave number. Thus $a(r)$ is polynomial in $r^2$ and $b(r)$ is $r$ times such a polynomial. The 11 to 11 entry on $k_3=0$ is
$$
 \frac{a(r)k_2^4}{2(k_1^2+k_2^2)^2}.
$$
Since $k_1^2+k_2^2$ is coprime to $k_2$, polynomiality requires $r^4$ to divide $a(r)$. Positivity gives $b(r)=O(r^4)$ at zero. Its odd parity raises its first possible power to five. Consequently the complete form is
$$
 \boxed{M(k)=r^4\left[A(r^2)\Pi+i r B(r^2)J\right],\qquad
           A(r^2)\ge r|B(r^2)|.} \tag{3}
$$
Here $A,B$ are real polynomials. Conversely $r^4\Pi$ and $r^3J$ are polynomial in $k$. The indicated inequality makes (3) positive and its commutator is a finite spatial differential operator on the massless wave commutator, hence causal. This proves sufficiency at the two-point level. A Gaussian realization can use the positive square root of the spectral density on independent oscillator modes.

If the signal is nonzero, both helicities have positive weight except at isolated nonnegative frequencies. Indeed a polynomial $A(r^2)\pm rB(r^2)$ vanishing on an interval would force both polynomials to vanish by parity. If $A(0)>0$, the relative handedness tends to zero at long wavelength. The two helicities can differ at finite frequency. For instance $A=1+l^2r^2$, $B=2l$ gives eigenvalues $r^4(1\pm lr)^2$. This comes from adding the symmetrized spatial curl of a transverse traceless observable to itself with coefficient $l$.

**The order assumption.** Suppose $M=O(r^{2m})$ at high frequency, for a known integer $m\ge2$. For example, a coupling by at most $m$ spacetime derivatives to canonically normalized massless waves with bounded angular polarization amplitudes has this bound. The converse identification of a microscopic coupling is unnecessary. Then $\deg A\le m-2$ and positivity forces $\deg B\le m-3$, with negative degree meaning zero. For $m=2$ we get $M=g r^4\Pi$, $g\ge0$. No choice of handedness was made. The assumed growth cap and low-frequency positivity close that freedom.

## 4. What a bounded meter can read

The distribution $E$ need not be a bounded operator. For a compact control $F$ let $X=E(F)$ be a self-adjoint observable with finite variance. Suppose a binary interferometer can measure the real and imaginary parts of $V(b)=\langle e^{ibX}\rangle$ at a chosen strength. Such access is an apparatus assumption. In a linear free field the time ordering of a controlled pulse contributes a scalar phase which must be accounted for. A co-located mathematical sum of controls need not be a single physical switch. Distributed operations need preparation and a causal collection of their results.

**Exact null.** If $|V(b)|=|V(\sqrt2 b)|=1$ for $b\ne0$, the two phases are each constant almost surely in the spectral distribution of $X$. Two distinct possible values would differ by an integer number of periods for both choices, which is impossible. Thus the variance is zero. In a Gaussian state one strength suffices, with $|V(b)|=\exp[-b^2\mathrm{Var}(X)/2]$. Exact equalities refer to underlying probabilities. Finite numbers of shots cannot certify such equalities unaided.

**Approximate null.** Let $v$ be any valid upper bound for the variance in (2). For Gaussian statistics this follows from a positive lower visibility bound. Without Gaussian statistics nearly unit visibility alone allows rare large values. If instead $X$ has been centred and $\langle X^4\rangle\le K_4$, one can use

```math
 \mathrm{Var}(X)\le 2(1-\mathrm{Re}\,V(b))/b^2+b^2 K_4/12
```

from the fourth-order cosine bound. No such fourth-moment bound follows from the binary readout itself.

There is a useful consequence even when $v>0$. Average the variance over the six signed axes of (2), equal by covariance. At each $k$ the resulting control matrix, with the common filter removed, is
$$
 H=|I\rangle\langle I|+
       \alpha\sum_i|S(e_i,n)\rangle\langle S(e_i,n)|,
       \qquad \alpha=(lr)^2/3 .
$$
On the two normalized longitudinal shear tensors it has eigenvalue $\alpha/2$. On the normalized scalar pair $P/\sqrt2,nn^{\mathsf T}$ its matrix is

```math
 \begin{pmatrix}2&\sqrt2\\ \sqrt2&1+\alpha\end{pmatrix}.
```

Its smaller eigenvalue is at least determinant divided by trace, $2\alpha/(3+\alpha)$. It follows for $lr\ge\sqrt3$ that $H\ge(I_{\rm sym}-\Pi)/2$, with $I_{\rm sym}$ the identity map on all six tensors. Hence

```math
 \int_{lr\ge\sqrt3}|\widehat f(r,k)|^2\,
           \mathrm{tr}[(I_{\rm sym}-\Pi)dS(k)]\le2v . \tag{4}
```

This bounds the unwanted power in the indicated **weighted** band. It leaves frequencies suppressed by the filter and very long wavelengths poorly constrained. One cannot insert a small nonzero $v$ into the exact classification as if it vanished.

**Reading a response.** In the scalar-commutator Weyl model the ratio of the meter signal for $e^{ibY}$ after a kick $e^{iaX}$ to its unkicked signal, when the denominator is nonzero, equals $e^{iab\chi}$ with $\chi=i\langle[Y,X]\rangle$. This follows by conjugating $Y$. An a priori range for $\chi$ allows unwrapping. Two incommensurate products $ab$ also distinguish all real values for exact data, with no uniform precision guarantee. In a more general model one needs the matched linear-response limit or a separate calibration. Nothing here proves a finite local Hilbert space can implement exact field probes. See [Soft](Soft.md).

## 5. A finite-duration measurement of the strength

For $t>0$ the spatial response from (3) is the inverse Fourier transform of $M(k)\sin(rt)/r$. Indeed the two terms of the commutator have equal matrices after reversing $k$. In three spatial dimensions the scalar kernel is $\delta(t-|x|)/(4\pi|x|)$, as follows by averaging $e^{-ik\cdot x}$ over the sphere of radius $t$. Polynomial multiplication is a finite number of spatial derivatives. It does not enlarge the cone surface.

Use a source and receiver with real radial smooth profiles $W_s,W_d$ of integral one and radii summing to $d$. Separate their centres by $R e_1$, with $R>d$. Use $Q=e_1e_1^{\mathsf T}$ on both. A receiver clock samples a smooth window on $[-a,a]$ with $R>d+2a$. Keep the sender at a plateau throughout
$$
 [-R-d-a,-R+d+a]
$$
and switch it smoothly on and off outside that interval, ending before the receiver starts. The plateau has unit amplitude. A constant or a sinusoid of angular frequency $\omega$ suffices. All retarded times, including any derivatives needed, see only the selected plateau. Smooth cutoff regions may be put slightly farther out. No infinite train or asymptotic frequency resolution is required.

For a complex tone $e^{-i\omega t}$ the transfer, before the known receiver time filter, is
$$
 \mathcal R_{11,11}(\omega)=A(\omega^2)
 \widehat W_s(\omega)\widehat W_d(\omega)
 \frac{e^{i\omega R}}{\pi R^5}
 [3-3i\omega R-(\omega R)^2]. \tag{5}
$$
Here each spatial Fourier factor is evaluated at wave-number magnitude $|\omega|$. To derive this, the numerator of the same-axis symbol is $(k_2^2+k_3^2)^2 A(r^2)/2$. Start from $e^{i\omega R}/(4\pi R)$. Each $-\nabla^2$ in $A$ reduces to $\omega^2$ away from contact. Averaging over a shell of radius $`b<R`$ multiplies the outgoing kernel by $\sin(\omega b)/(\omega b)$, by changing the polar cosine to the radial distance. Average both profiles before differentiating, using disjointness. For a radial function $G(R)$ the half squared transverse Laplacian on axis is $4(G''/R^2-G'/R^3)$. Applying it gives (5). No instantaneous interaction was included.

At zero frequency and unit-integral receiving window the measured response is $3A(0)/(\pi R^5)$. Thus the static plateau determines $A(0)$ **even with arbitrary higher derivative terms**. A positive value forces a leading fourth-power tensor law. It does not follow from nonzero total noise alone. For example $A(s)=s$ has a signal but no static gain at disjoint sites.

At a nonzero tone take real and imaginary parts using cosine and sine pulses or choose an appropriate known phase of the source. Avoid zeros of the spatial and temporal profiles, always possible near zero. The bracket in (5) never vanishes for real frequency. For a known growth cap $2m$, measuring $m-1$ values at distinct squared frequencies determines $A$ by interpolation. If these values agree at a positive constant $g$, then $A=g$ and positivity at arbitrarily high frequencies forces $B=0$. The case $m=2$ needs only the constant plateau.

If $A$ varies, one can also recover $B$. Use a source proportional to $U$ and a receiver proportional to $V$ from section 3, cycling axes so the plane is now $(e_2,e_3)$ and $e_1$ points from sender to receiver. The even term vanishes by reflection of a transverse axis. The odd contraction is $V:JU=n_1(1+n_1^2)/2$. Thus the operator after removing $B(\omega^2)$ and the same two profile factors is $(\omega^4\partial_R-\omega^2\partial_R^3)/2$ on the outgoing kernel. With $p=i\omega R$ the remaining multiplier is
$$
 \frac{e^{i\omega R}}{4\pi R^6}p^2(p^3-2p^2+3p-3).
$$
For real $\omega\ne0$ its real and imaginary polynomial parts do not vanish together. Therefore $m-2$ nonzero tones suffice for $B$ when $m\ge3$. The ordering of the two axes fixes the sign.

**Example.** With $m=4$ as the derivative cap, choose time units and use squared frequencies $0,1,4$ and profiles small enough to have no zeros there. If the three normalized estimates of $A$ are within $\eta$ of a common value, interpolation puts $A(2)$ within $2\eta$ of it. The weights are $-1/2,4/3,1/6$. This conclusion assumes the exact tensor selection of section 2. It does not bound extrapolation to all frequencies with finite precision.

**Normalization.** In the raw free tidal convention of [Pair, section 3](Pair.md), $g=\hbar/\mu$ before including source and detector conversion factors. Here it is inferred from the plateau with matched units. Rescaling the field and inversely rescaling the coupling leaves measured products unchanged. Neither the value of Newton's constant nor a universal coupling to matter follows from this measurement geometry.

**An alternative to the growth cap.** [Swept pulses](Sweep.md) give a necessary and sufficient condition in terms of how weak stresses couple to emitted energy. This requires access beyond a fixed bandwidth.

## 6. The limit of any finite list without an order cap

Even observing exactly the predicted gain at squared frequencies $0,1,4$ would leave an alternative
$$
 A(s)=1+[s(s-1)(s-4)]^2,\qquad B=0 .
$$
It agrees there with unit strength but has $A(2)=17$. A single noise measurement and a static measurement also leave freedom. Write the noise of any chosen nonzero smooth-window observation in the even family as $`\int A(s)\,d\nu(s)`$ with positive weight, $s=r^2$. Provided $`\int s\,d\nu>0`$, put $`C=\int s^2d\nu/\int s\,d\nu`$. The law $A=1-s/C+(s/C)^2$ has the same noise and static value as $A=1$ and is everywhere at least $3/4$.

**General obstruction.** Fix a finite list of compact smooth controls and linear functionals of the two-point law, such as variances, cross covariances and separated response measurements. Restrict to $B=0$. Each real datum is a linear functional of the polynomial $A$ and all required moments exist on these controls. Include evaluation at zero if desired. For $N$ real constraints the polynomials of degree at most $N$ contain a nonzero common null vector $p$. Choose the sign of its leading coefficient positive. Then $p$ is bounded below on $[0,\infty)$, so $A=g+\eta p$ is strictly positive for sufficiently small $\eta>0$ when $g>0$. It has exactly the same readings as the constant law $g$. One may explicitly require $p(0)=0$ by adding that constraint. In a Gaussian Weyl model finite lists of characteristic functions and ordered products of fixed smeared Weyl operators are covered by matching the entire finite covariance and commutator matrices. This statement does not include a continuum of adjustable delays or arbitrarily informative nonlinear protocols.

These alternatives genuinely use finite differential couplings. Every strictly positive real polynomial $A(s)$ on $s\ge0$ is $U(s)^2+s V(s)^2$ for real polynomials $U,V$. In a real factorization a negative real root contributes $s+a$ with $a>0$. A conjugate root pair $z,\bar z$ contributes

```math
 (s-|z|)^2+2s(|z|-\mathrm{Re}\,z).
```

Positive constants are squares, and products preserve the form by multiplication of $U+i\sqrt{s}V$. Applying $U(-\nabla^2)+V(-\nabla^2)\partial_t$ to the unit tensor field gives exactly this multiplier in its power and commutator. Positivity, rotation covariance, local propagation and the number of polarizations all survive the change.

The result concerns the two-point law seen through the chosen probes. A hidden sector with zero coupling, other matter laws, different higher correlations and different microscopic implementations can share that law. In particular the rotation weights identify the observed wave sector. They do not establish a unique elementary particle, nonlinear gravity, a preferred state of nature, or the physical origin of the calibrated controls.

**Checks.** Run [TensorChoice.py](TensorChoice.py) with Python 3. The standard-library calculation checks projector and handedness identities on 78 rational directions, the scalar ambiguity, the leakage matrix, both transfer factors by exact differentiation of Laurent powers, and interpolation and counterexamples. The continuum and operator arguments are written proofs. [Transcript](TensorChoice.txt).
