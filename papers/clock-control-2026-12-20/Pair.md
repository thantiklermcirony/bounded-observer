# Two meters that can each leave a record

[Illustrated guide](Two-Meters.pdf) · [Returning source](Actuator.md) · [Outgoing record](Radiate.md) · [Bounded probes](Soft.md) · [Calculation](Pair.py) · [Results](Pair.txt) · [Lean](TwoMeters.lean) · [Turn one meter](Polarize.md)

A meter can respond to a passing signal and still spoil a joint measurement by recording too much about the source. Here we let **each meter act as a source for the other**. First we predict a joint test using only separate preparations. Then we calculate both responses and the information lost to a field. The two arguments can fail separately.

* **Measurement result.** Two directional contrasts of at least 0.98 imply an expected Bell score above 2.715 under a common quantum channel and trusted qubit measurements even if the labels slip. A separate observer holding the discarded records can then guess either final label with success at most 64%. This conclusion needs no model of distance, waves, vacuum or gravity.
* **Field example.** For a specified quantized linear tidal field, two overlapping-in-time quadrupole pulses give a score above 2.78 even after discarding the field. We give a continuum calculation with separated finite sources and a separate infinite-grid example. This is a prediction at chosen strengths. No trial data enter.
* **Physical gap.** A positive stress history for either choice does not supply a coherent switch between them. A device that secretly copies the choice can reproduce the stress histories and erase the effect completely.

Gravity-mediated entanglement has a substantial prior literature, including [Bose et al.](https://arxiv.org/abs/1707.06050), [Marletto and Vedral](https://arxiv.org/abs/1707.06036) and the causal treatment of [Christodoulou et al.](https://arxiv.org/abs/2202.03368). [Hidaka, Iso and Shimada](https://arxiv.org/abs/2211.09441) analyze the two directions of influence for a free scalar mediator. Our calculation specializes the question to the project's matched tidal probes. We make no priority claim.

## 1. A prediction from four control preparations

Each lab has a qubit. Its two labels are the eigenvalues of $Z$. It also has phase references defining $X,Y$. A plus preparation means $X=+1$. The same trace-preserving quantum process acts in every run, with fixed ancillary inputs, including all apparatus and shared fields. This excludes a switch informed of which ensemble is being tested. Keep all outcomes. Define the two controls

$$
 d_A=-\tfrac12\sum_{b=\pm1} \langle Y_A Z_B\rangle_{+,b},\qquad
 d_B=-\tfrac12\sum_{a=\pm1} \langle Z_A Y_B\rangle_{a,+}.
$$

Here the signs in the sums are labels in the $Z$ basis. Check the probability of a changed output label at the lab that started with a definite label. Let $\epsilon_A$ bound each such probability in the experiments defining $d_A$ (so it bounds changes at B), and conversely for $\epsilon_B$.

In the joint run start both qubits in plus. Put $C_A=-\langle Y_A Z_B\rangle$ and $C_B=-\langle Z_A Y_B\rangle$. Then

$$
 2d_i-1\le C_i\le 2d_i+1,\qquad |C_i-d_i|\le 2\sqrt{\epsilon_i}.
$$

**A shorter route that needs no slip estimate.** The equally weighted mixture of the two label states is exactly the same input state as the equally weighted mixture of the two $X$ eigenstates, namely $I/2$. Leave the other lab at plus. Denote the control observable's expectation with the varied lab at $X=-1$ by $C_i'$. Linearity gives $2d_i=C_i+C_i'$. Since $|C_i'|\le1$, the first interval follows. This uses a fixed channel without an extra copy of the input ensemble identity. It would fail if the apparatus were told whether to run the controls or the joint test.

**A second route for small slip rates.** Include the environment and purify fixed ancillary states. The two outputs for the first control are unit vectors $u_+,u_-$ in a common isometry, including all discarded degrees of freedom. The joint preparation gives $(u_++u_-)/\sqrt2$. The diagonal part of the expectation of $O=-Y_A Z_B$ is exactly $d_A$. The off-diagonal part is $`\mathrm{Re}\,\langle u_+,O u_-\rangle`$. The operator preserves the two output label sectors, so Cauchy–Schwarz bounds this part by the sum of the two wrong-sector norms. The other direction works identically.

Use the **reported** output label. If we weight the local $Y$ reading by the prepared label instead, the result differs by at most $2\epsilon_i$, since the sign changes only on a wrong label. This term must then be included. No selection of successful trials is allowed.

Take A's settings $Y,Z$ and B's settings $-(Z+Y)/\sqrt2,-(Z-Y)/\sqrt2$. The four-correlator expression is

```math
 S=E_{00}+E_{01}+E_{10}-E_{11}
   =\sqrt2(C_A+C_B)\ge\sqrt2\sum_{i=A,B}\max\{2d_i-1,\ d_i-2\sqrt{\epsilon_i}\}.
```

For $d_A,d_B\ge0.98$ the first bound gives $S\ge1.92\sqrt2>2.715$ for any slip rate. The other bound alone would give $S>2.48$ with $\epsilon_i\le1/400$, and becomes exact at zero slip. For equal contrasts $d$, the first bound exceeds two as soon as $d>(1+1/\sqrt2)/2\simeq0.853554$. The control thresholds must hold for the underlying expectations, for instance by simultaneous confidence limits. Even if the score falls short of two, $C_A+C_B>1$ excludes separable qubits under the trusted axes. On each product state this follows by taking a scalar product of two Bloch vectors projected onto the $Y,Z$ plane. Mixtures preserve the inequality.

For local preassigned answers $a,b,p,q=\pm1$, the expression $a(p+q)+b(p-q)$ has magnitude two. Randomness shared before independent choices preserves the bound. The above prediction from controls **uses quantum mechanics**. A Bell test still requires actually choosing the final settings independently, separating the readouts so no signal can pass between the choices and the other results, and addressing losses and statistics. Earlier interaction is allowed. In particular this is no test of faster-than-light signals.

### What could a third observer know?

For the underlying tradeoff between an interference pattern and a record of the path see [Englert](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154). Here we bound a record of the **final label** in the joint run. Give an observer any external system E, even a collection of the controllers and the escaped radiation, before the final settings. The observer may also learn A's final $Z$ label when guessing B's. No access to B's readout, a future message or a choice of which trials to keep is allowed. A binary guess can be represented by a sign observable $R$ on E, possibly controlled by $Z_A$. To allow a general two-outcome measurement with effects $F_\pm$, apply the isometry $\psi\mapsto(\sqrt{F_+}\psi,\sqrt{F_-}\psi)$ within each $Z_A$ sector and read the summand sign. Equivalently dilate each Hermitian contraction $D=F_+-F_-$ to the reflection with blocks $`\left(\begin{smallmatrix}D&\sqrt{I-D^2}\\\sqrt{I-D^2}&-D\end{smallmatrix}\right)`$ using a fixed auxiliary input. Thus $R^2=I$ and $[R,Z_A]=0$.

Put $P=-Z_A Y_B$ and $Q=Z_B R$. They are binary observables that anticommute. Write $c=\langle P\rangle=C_B$ and $r=\langle Q\rangle=2p_{\rm guess}-1$. The operator $cP+rQ$ has expectation $c^2+r^2$ and square $(c^2+r^2)I$. Its nonnegative variance gives

$$
 c^2+r^2\le 1,\qquad
 p_{\rm guess}\le\frac{1+\sqrt{1-c^2}}2 .
$$

With $d_B\ge0.98$, section 1 gives $c\ge0.96$, hence **at most 64% correct**. Interchange the labs for the other guess. This applies to any processing of the external record. It does not stop someone from simply reading B when that is allowed, or retaining a copy of the input when the process replaces it.

**Sharpness with just the common-channel assumptions.** For $1/2\le d\le1$ put $c=2d-1$ and $p=(1+\sqrt{1-c^2})/2$. A single channel measures both inputs in the $X$ basis. It prepares $e^{i\pi Z_AZ_B/4}|+,+\rangle$ in all cases, where both plus signs denote $X=+1$. This state has both desired signed correlations equal to one. Only when both input results were plus, couple each output label to a separate record. The two record states have real amplitudes $(\sqrt p,\sqrt{1-p})$ and $(\sqrt{1-p},\sqrt p)$. Their overlap is $c$. Reading the record in that basis guesses its label with success $p$. Each single-flip correlation acquires exactly one factor $c$. Both controls therefore give $(1+c)/2=d$ while the joint score is $2\sqrt2 c$. At $d=0.98$ the limits on the score and the record are attained together.

This example requires an entangling preparation during the channel and permits replacement of the input labels. It establishes tightness for the stated operational assumptions and also shows why good controls alone cannot identify the responsible interaction. A verified label-preserving switch obeys the stronger $C_i=d_i$, giving a guessing ceiling below 60% at the same contrasts.

## 2. Where the phase and the loss come from

Take local kicks $\exp(iZ_i X_i(t))$ with Hermitian linear field observables $X_i(t)$ including their weights. Assume the unequal-time commutators are scalar operators, stronger than a match to an average impulse. Assume the corresponding Weyl relations for exponentials, since a formal commutator of unbounded operators alone is insufficient. Simultaneous kicks across labs commute. Define $L_i=\sum_t X_i(t)$ and real directional gains

$$
 u=\sum_{t>s} i[X_A(t),X_B(s)],\qquad
 w=\sum_{t>s} i[X_B(t),X_A(s)] .
$$

Use integrals in continuous time, first with smooth sources. Multiply later kicks on the left. All nested commutators vanish, so the product, up to a common phase, is

$$
 U=e^{i\alpha Z_AZ_B}e^{i(Z_A L_A+Z_B L_B)},\qquad
 \alpha=(u+w)/2,\qquad i[L_A,L_B]=u-w .
$$

In a reciprocal arrangement with identical switching $u=w$. For a zero-mean Gaussian field let the two $L$ variances be $v$ and the symmetrized covariance $c_{AB}$. In the label basis the joint density matrix after tracing out the field has entries

```math
 \rho_{ab,hj}=\tfrac14 \exp\!\left[
 i\alpha(ab-hj)-i(hb-ja)(u-w)/2
 -\tfrac12\{v[(a-h)^2+(b-j)^2]+2c_{AB}(a-h)(b-j)\}\right].
```

Indeed the field factor is the expectation of $e^{-i(hL_A+jL_B)}e^{i(aL_A+bL_B)}$. The second phase matters for unequal gains. With $h=-a,j=b$ only the phase $2abu$ and the loss $e^{-2v}$ remain. The other single flip gives $2abw$. Thus

$$
 C_A=e^{-2v}\sin(2u),\qquad C_B=e^{-2v}\sin(2w).
$$

The cross covariance cancels. More generally the visibility on side $i$ is the real part of $\langle e^{2iL_i}\rangle$ in the chosen phase convention. After subtracting a known mean it is at least $1-2v_i$ by the cosine inequality, with no Gaussian assumption. For zero gains the commuting integrated fields give a mixture of local rotations, even with correlated noise. For two temporally ordered single kicks the last lab couples to just one field variable. Resolving its spectral measure before tracing gives a mixture of product states if the last lab began independent. See [Simidzija, Jonsson and Martín-Martínez](https://arxiv.org/abs/1803.11214). The pulses below have repeated interactions in both directions.

If unobserved, independent local apparatus states retain label overlaps $\lambda_A,\lambda_B$ in $[0,1]$ after phase correction, multiply the corresponding single flips by these factors. Copying each label to a perfectly distinguishable memory sets both contrasts to zero while preserving every prescribed classical source. Conversely with both overlaps at least 0.8 an ideal symmetric score above 2.78 leaves a lower score above 2.224. Even allowing a shift of 0.02 per correlator and a further confidence allowance of 0.02 per correlator leaves a lower limit above two. These numbers are budgets. Unmodelled correlated records need the controls of section 1 or another bound.

## 3. Two separated mass distributions

Here we import flat spacetime, $c=1$, canonical quantization, two transverse traceless polarizations with kinetic density $\mu\dot h:\dot h/2$, conserved sources, the tidal coupling of [Tides](Tides.md) and a vacuum in the free modes. These are substantial inputs. In particular the following spatial metric and isotropic dispersion are additional structure. Section 1 used neither.

Place the centres on axis 1 a distance $R$ apart. Start with the signed source potential $f_{11}=q Z s(t) W(\mathbf x)/2$ in each lab, with all other components zero. The two shapes $W$ are translated copies of a smooth nonnegative radial unit integral supported in radius $d\le R/10$. The switch is common. The conserved difference from the reference is

$$
 \delta T^{00}=\partial_1^2f_{11},\qquad
 \delta T^{01}=-\partial_t\partial_1 f_{11},\qquad
 \delta T^{11}=\partial_t^2 f_{11}.
$$

The raw second moment change per label is $q Z s(t)$ with zero mass and dipole change. Assume a common positive reference, prescribed branch histories without transitions, calibrated local phases, and no other interaction between the qubits. Conditional encoding over each source must be prepared causally within that lab. No operation over a finite region in zero time is implied. All other controls and supports must be restored coherently or their records counted.

The coupling is $q Z s E_{11,W}/4$ in the Hamiltonian, where $`E_{11}=2R^{(1)}_{0101}=-\ddot h_{11}`$ for free transverse traceless waves. This sign corresponds to $X=-q s E_{11,W}/(4\hbar)$ per time. The two disjoint sources avoid the local terms in [Tides](Tides.md). We assume this free-field exchange description, with no double counting of a separate instantaneous potential. Keep finite smooth sources for the time-ordered products. For a piecewise smooth temporal switch take smooth limits in the cross terms and the noise. Self phases independent of labels cancel.

### Fluctuation

For $k=|\mathbf k|$ the vacuum spectral density of $E_{11}$ in measure $d^3k/(2\pi)^3$ is $\hbar k^3\Pi_{11,11}/(2\mu)$, where $\Pi_{11,11}=(1-k_1^2/k^2)^2/2$ averages to $4/15$. Hence

```math
 v=\frac{q^2}{240\pi^2\hbar\mu}
 \int_0^\infty k^5|\widehat s(k)|^2|\widehat W(k)|^2\,dk .
```

A single prescribed branch displaces the vacuum to a coherent state with occupation $v$. The two opposite branches differ by twice the displacement, giving the overlap $e^{-2v}$ as in [Radiate](Radiate.md). This is the record lost to the field even with a perfect mechanical reset of the drive. Here the label qubit itself survives.

### Causal response

After extracting $q^2/(16\hbar\mu)$ the positive-time commutator has multiplier $k^4\Pi_{11,11}\sin(kt)/k$. Thus for two point centres it is $\tfrac12(\partial_2^2+\partial_3^2)^2$ applied to $\delta(t-R)/(4\pi R)$. On axis the squared transverse Laplacian of a radial function is $8(F''/R^2-F'/R^3)$ by expanding in transverse distance. The result is

$$
 K_R(t)=\frac{3\delta(t-R)+3R\delta'(t-R)+R^2\delta''(t-R)}{\pi R^5}.
$$

To smear twice, average the outgoing kernel $e^{i\omega r}/r$ over a shell of radius $`p<R`$. Substitution of $r$ for the polar cosine gives $e^{i\omega R}\mathrm{sinc}(\omega p)/R$. Repeat for the second source using disjointness. The factor $|\widehat W(\omega)|^2$ is the characteristic function of a difference $\zeta$ of two independent axial coordinates drawn from $W$. Differentiate with respect to the centres after the shell averages. Only the argument of the delta functions gets the added delay. For $`A(l)=\int s(t)s(t-l)\,dt`$,

$$
 \alpha=\frac{q^2}{16\pi\hbar\mu R^5}
 \mathbb E_\zeta [3A(R+\zeta)-3R A'(R+\zeta)+R^2 A''(R+\zeta)] .
$$

Thus a common pulse shorter than $R-2d$ gives no phase. In the slow limit the leading term is $3q^2\int s^2/(16\pi\hbar\mu R^5)$. Matching $\mu(\partial_t^2-\nabla^2)h=T^{\rm TT}/2$ to the linear Einstein convention in Tides sets $\mu=1/(32\pi G)$. The coefficient becomes $6Gq^2/(\hbar R^5)$, just the Newtonian cross action from $(Gq^2/4\hbar)\partial_R^4(1/R)$. Agreement checks the normalization already supplied. It does not derive the field equation.

## 4. A finite pulse with explicit margins

Let $b_j$ be the convolution of $j$ unit interval indicators on $[0,1]$. Use $s(t)=b_4(t/T)$ of duration $4T$. Then $|\widehat s(k)|=T|\mathrm{sinc}(kT/2)|^4$ and $A(Tz)=T a(z)$, where $a(z)=b_8(4+z)$. The truncated-power formula $`b_8(y)=\sum_{j=0}^8(-1)^j {8\choose j}(y-j)_+^7/7!`$ gives on $0\le z\le1$

$$
 a(z)=151/315-z^2/3+z^4/9-z^6/36+z^7/144 .
$$

Put $x=R/T$, $\Lambda=q^2T/(16\pi\hbar\mu R^5)$, $D_x(z)=3a(z)-3x a'(z)+x^2 a''(z)$. Then $\alpha=\Lambda\mathbb E D_x((R+\zeta)/T)$ and

```math
 v\le \frac{\Lambda x^5 I}{15\pi},\qquad
 I=\int_0^\infty y^5\mathrm{sinc}^8(y/2)\,dy
 =72\log(4/3).
```

To obtain $I$, put $y=2u$ and integrate $64\sin^8 u/u^3$ twice by parts. Expand $128\sin^8 u$ in cosines of $0,2u,4u,6u,8u$ with coefficients $35,-56,28,-8,1$. Use $\int_0^\infty(\cos au-\cos bu)du/u=\log(b/a)$ for positive frequencies, obtained by inserting exponential damping and taking it to zero. With power six instead of five the integral is $20\pi$ by the same expansion and $\int_0^\infty(1-\cos au)du/u^2=\pi a/2$. Multiplying each occupation by $\hbar k$ bounds the single-branch energy by $q^2/(12\pi\mu T^5)$ or $8Gq^2/(3T^5)$ at Einstein normalization. Both spectral bounds become equalities in the point limit for this switch. Two simultaneous sources can interfere, so this energy is for one alone.

Choose $x=1/2$ and $\Lambda=1/2$. The delay argument lies in $[0.4,0.6]$. The polynomial $D_{1/2}$ on this interval has all eight degree-seven Bernstein coefficients between 1.52 and 1.54. [The exact calculation](Pair.txt) gives the extrema of the coefficients. [Lean](TwoMeters.lean) expands both inequalities as nonnegative sums on the unit interval. The expectation therefore gives

```math
 1.52\le 2\alpha\le 1.54,\qquad
 v\le I/(960\pi)<0.007,\qquad
 S\ge 2\sqrt2(1-0.014)\,0.998>2.78 .
```

At Einstein normalization this requires $q/R^2=\sqrt{\hbar/G}/\sqrt8$. For two nonnegative mass configurations confined within $d$ of the centre, their raw axial second moments lie in $[0,M_{\rm lab}d^2]$. Their peak difference is $4q/3$, requiring $M_{\rm lab}\ge4q/(3d^2)$. This is only a necessary resource estimate. A slow pulse at fixed separation can reduce the required $q^2$ as $1/T$ while its field variance falls as $T^{-5}$. Extra decoherence during the longer experiment has to be measured.

### A source with finite travel times inside the instrument

We can replace the separable profile $s(t)W(\mathbf x)$ with the actual axial stream profile of [Actuator, section 3](Actuator.md). Use its axis vector $e_1$, speed $1/2$, active half-length $a_0=R/100$, flight time $F=R/50$ and support half-length $2a_0$. The two opposite central commands are $\pm q s(t)/(4a_0^2)$ in that paper's energy units. Take a radial average of independent parallel copies within $d\le R/100$. This smooths the line. Assume the command timing was prepared within each lab beforehand. Reference stream and store energies can be increased to keep both classical histories positive. The weak-background condition and coherence remain physical requirements.

By the change of variables in Actuator, the normalized source is an average of delayed, translated copies of the previous source. For two independent uniform dummy variables $l,h\in[0,F]$ the axial shift is $(l-h)/2$ and time delay is $l+h$. These integration variables label pieces of a single coherent drive. The on-shell Fourier factor has magnitude at most one, so the same noise bound applies. Reflection symmetry ensures equal directional gains.

For each pair of source elements write $r$ for the shifted axial distance and $\eta$ for the difference of time delays. Then $0.98R\le r\le 1.02R$, $|\eta|\le0.04R$. Including radial smearing, $z=(r+\eta+\zeta)/T$ still lies in $[0.4,0.6]$. The gain is now $`\alpha=\Lambda D_*`$ with

```math
 D_*=\mathbb E [(R/r)^5 D_{r/T}(z)] .
```

Since $|r/T-1/2|\le0.01$, the pointwise change of $D$ at fixed $z$ is bounded by $0.01(3|a'|+1.01|a''|)<0.03$ using sums of absolute polynomial terms at 0.6. Convexity and $\mathbb E r=R$ give $\mathbb E(R/r)^5\ge1$. Thus $`D_*>1.49`$. Tune $`\Lambda=\pi/(4D_*)`$ using the known gain, or calibrate it separately before the joint runs. Now $v<0.0074$ and $S\ge2\sqrt2(1-2v)>2.78$. The calibration differs from the preceding radial example. This step connects two positive, causal stress histories to a **conditional** quantum calculation. It gives no isometry implementing the required switch or preserving its phase in a real material.

## 5. Independent check on the unwrapped grid

Use the exact dimensionless [Quiet](Quiet.md) 11 ports separated on axis 1 by $R$ cells with the tick of [Quanta](Quanta.md). We assume the free canonical field, disjoint source contacts and coherent controls as above. Integrate with normalized torus measure. Write $m_i=2-2\cos k_i$, $H=m_2+m_3$, $\ell=m_1+H$, $\cos\theta=1-\ell/8$. The cross response at lag $n>0$ is

$$
 \chi_R(n)=\int \cos(Rk_1)\frac{H^2}{8}\frac{\sin(n\theta)}{\sin\theta}.
$$

The time factor is a polynomial of degree $n-1$ in $\cos\theta$. It gives zero through $n=R$ and $5/(2\cdot4^R)$ at $R+1$ from its leading term and $\int H^2=20$. Use $s_j$ equal to the convolution of four length-$`M`$ lists of ones divided by $M^3$, with total $M$. Set $r_n=\sum_j s_j s_{j+n}$ and let $g$ be the kick strength. Then

$$
 \alpha=g^2\Phi,\quad \Phi=\sum_{n>0}r_n\chi_R(n),\qquad
 v=g^2 V_M,\quad V_M=\int\frac{H^2}{16\sin\theta}\left|\sum_j s_j e^{ij\theta}\right|^2 .
$$

For the noise use $\sin\theta=\sqrt\ell\sqrt{1-\ell/16}/2$ and the geometric sum bound $|\sum_j s_j e^{ij\theta}|\le M\min(1,4/(M\sqrt\ell))^4$. The spectral factor is at most $\ell^{3/2}/4$. Using three powers from the filter and $\sqrt\ell\ge2|k|/\pi$ bounds the integrand by $16M^{-1}\min(1,2\pi/(M|k|))^5$. Radial integration over all space gives $V_M\le160\pi/(3M^4)<168/M^4$. This estimate uses an infinite grid, not a discrete sum on a fixed finite torus.

At $R=4,M=32$ the exact rational recurrence gives $\Phi\simeq0.0263914676$. Set $g^2=\pi/(4\Phi)$, giving $v<0.00477$ and $S>2.80$. [Pair.py](Pair.py) computes polynomial moments from the coefficient of $e^{iRk}$ in $(2-2\cos k)^j$, namely $(-1)^R{2j\choose j-R}$. It cross-checks against the direct tensor recurrence in [Quiet.py](Quiet.py). Printed bounds are rounded for display. A zero lower bound at short duration is inconclusive.

Large individual kicks are unnecessary asymptotically in this model. Let $\Delta^2$ denote the centred second difference. Shifting the sine sum gives

$$
 2(1-\cos\theta)\sum_{n>0}r_n\sin(n\theta)
 =r_0\sin\theta+\sum_{n>0}(-\Delta^2r_n)\sin(n\theta).
$$

The first difference of a single normalized box has absolute sum $2/M$. Convolution gives $`\|\Delta s\|_1\le2`$ and $`\|\Delta^2r\|_1\le4`$ by placing one difference on each factor. Consequently

$$
 |\Phi-r_0\kappa_R|\le 8\sqrt{12},\qquad
 \kappa_R=\int\cos(Rk_1)H^2/(2\ell)>0 .
$$

Indeed $H^2/(2\ell\sin\theta)\le2\sqrt\ell$. For $H>0$ the $k_1$ coefficient of $1/\ell$ is $\xi^R/\sqrt{H(H+4)}$ with $\xi=(H+2-\sqrt{H(H+4)})/2$, by solving the decaying second-order recurrence with unit source at zero. Since $r_0\ge M^2/(4M-3)$, at fixed separation $g^2=O(1/M)$ suffices for the same phase and $v=O(M^{-5})$. This agreement in scaling with the continuum does not identify a unique microscopic geometry.

## 6. How this could fail

1. Run independent controls in both directions with the same channel, gains, timing and inclusion rules. Register the target score and uncertainties before joint trials. A confirmed failure of the control bound calls into question the common channel, qubit preparation or trusted measurement model. Gravity is irrelevant to that first consistency test.
2. Independently measure local loss of visibility, response to the two prescribed histories, other paths for the signal and label retention. Vary strength and separation. For the specified free-field coupling phase and variance scale quadratically in source strength. A phase remaining for disjoint causal supports would contradict this model after excluding other interactions. A silent or leaking controller may fail much earlier.
3. A high score could come from another interaction or previously shared entanglement. Attribution to gravity requires excluding those explanations. A detector made of bounded parts can have finite readouts even for an unbounded field. [Soft](Soft.md) concerns the stricter demand that the same bounded local generator realize every calibrated wave impulse at minimum noise.

[TwoMeters.lean](TwoMeters.lean) checks fourteen algebraic and inequality steps including the polynomial range, sine and score margins, product and classical bounds and the arithmetic of the two control bounds and the record limit. The isometry, field theory, continuum limits and material assumptions above are separate arguments. [The transcript](Pair.txt) includes four-state matrix calculations, sample isometries, rational polynomial and integral bounds and exact grid comparisons. None is an experimental observation.

**Following the record through a cycle.** Compare the [real spin readouts](Observed.md), [reversible source](Stores.md), [autonomous clock](EchoClock.md), [tidal time threshold](Window.md) and [reserve test](Reserve.md). The measured data concern the control relation in silicon.

[Two local clocks](Drive.md) generates the pulses autonomously and accounts for both supplies in a finite-time effective model. The internal pointers still need a material realization.
