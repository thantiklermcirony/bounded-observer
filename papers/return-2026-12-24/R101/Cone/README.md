# Can one retained bit select the propagation law?

**R101 · Cone · 24 December 2026 · Conditional mathematical result**

[Research map](../README.md) · [R100 decision criterion](../../R100/Select/Decision.md) · [Original returns](../../R98/Foundation/README.md) · [Matrix and ring checks](check.py) · [Results](results.txt)

A signal carries a mark with two possible meanings. Let it travel in two directions coherently, bring the alternatives back together, and actually record which output fired. The reader keeps both the output label and the remaining system. Can the reader still tell what the mark meant, for every allowed earlier journey?

**In one precise continuum setting, protecting a single binary mark this way selects a Dirac propagation law.** All internal components acquire the same characteristic cone. In a connected four-component system with three active directions the mass must be nonzero, although its value remains free. No spatial metric or Clifford matrices enter the premises.

The test is demanding. It protects the same mark after many different preparations, requires actual interference and allows the reader optimal access after the port is recorded. The apparatus need not be balanced. Even the required phase can be deduced for a fixed analyzer. A working observer need not satisfy the test. In a coupled counterexample everything communicates, the two kinds of signal share their fastest detectable edge, and the law still fails. In another example, replacing continuous time with discrete ticks preserves the mark but loses the exact dispersion relation.

## 1. Statement

Take $d\ge2$ independent translation coordinates and $N$ internal complex amplitudes. Use a strongly continuous unitary group in real time on $L^2(\mathbb R^d,\mathbb C^N)$, commuting with translations. Assume finite propagation in the sense that the convolution kernel at time $t$ is supported inside $|t|K$ for some compact set $K$. No shape of $K$ is prescribed. There are no subsidiary constraints or inaccessible components in this Hilbert space. We use $\hbar=1$.

The theorem concerns a homogeneous medium. Spatial translation symmetry, continuous time, the Hilbert description, strict locality and the coherent comparisons below are extra inputs to the bounded-observer programme. This is a first-order wave system or a single-particle amplitude model including both frequency signs. It does not construct the field vacuum, a lower-bounded many-body theory, an interacting quantum field or the source of spacetime curvature.

In each momentum fibre write $U_t(p)=\exp(-itH(p))$. Section 2 proves $H(p)=B+A(p)$ with $A$ real-linear in the covector $p$ and Hermitian. Remove the common drift by subtracting the scalar $`\mathrm{tr}\, A(p)/N`$ from the Hamiltonian. The interferometer must compensate that relative phase. Hereafter $A$ denotes the centered coefficient. Require $A(k)\ne0$ for every nonzero covector $k$. Otherwise first quotient out the invisible directions. Define

$$
g(k,l)=\mathrm{tr}(A(k)A(l))/N,\qquad q(k)=g(k,k).
$$

These are obtained from the signal, and $q>0$ off zero. They can be measured as second-order responses even in models which fail the one-cone test.

**Connectivity.** For the one-bit version assume the available prior propagation operators at different momenta have no nontrivial common invariant subspace. During these prior trips one may switch momentum with kicks that act trivially on the internal mark. This assumption is testable in the calibrated matrix model. The full-memory version instead requires protection of every internal distinction, and needs no connectivity assumption.

**Comparison.** At center $p$ let the two arms carry momenta $p+k,p-k$ for a common time $t$. Undo the momentum offsets, mix the arms in their equal real sum and difference basis, and write an irreversible classical port label. The reader can use the label, the known controls and the complete remaining internal system. Protection requires perfect recovery of the original binary meaning for every prior trip and every comparison. The receiver can choose a new decoder when the controls change. The requirement does not give the receiver the preparation label or access to coherence between recorded ports.

**Result.** In the connected case, protection is equivalent to the following normal form, up to the common drift already removed,

```math
\boxed{H(p)=C+A(p+b)+M,\qquad
\{A(k),A(l)\}=2g(k,l)I,\quad
\{M,A(k)\}=0,\quad M^2=m^2 I.}
```

Here $b$ is a fixed momentum offset and $C$ is a constant scalar energy. Under full-memory protection without connectivity, the same formula holds with $C$ any Hermitian matrix commuting with all $A(k)$ and $M$. On each eigenspace of $C$ the frequency relative to that energy satisfies

$$
(\omega-C)^2=q(p+b)+m^2 .
$$

In this display $C$ stands for the corresponding eigenvalue. The principal characteristic equation is $\omega^2=q(k)$ in the drift frame. Restoring drift $v$ replaces $\omega$ there by $\omega-v\cdot k$. In spacetime coordinates the null tangent directions therefore satisfy $`g^{-1}(dx-v\,dt,dx-v\,dt)=dt^2`$. The spatial quadratic form and the Lorentzian difference of squares describe different comparisons. The cone fixes a conformal class. Units and a physical gravitational response are further questions.

| How much of the test is imposed? | What follows |
|---|---|
| Homogeneity, unitarity and strict finite propagation | An affine Hamiltonian in momentum |
| Protection through the leading port response in short time | One characteristic cone and the spatial Clifford relations |
| Also the fourth-order response at varied central momenta | A shared mass magnitude and a restricted local mixing term |
| Also the sixth-order response | The remaining internal offset commutes with the mass, giving the exact law for every time |
| Just communication, including bidirectional mixing | Two speeds remain possible |

Sections 3–5 prove the result and give a finite set of exact comparisons. The implication from a numerical tolerance to a cone test is weaker. Section 6 gives that bound separately.

## 2. Why the generator is first order

For each $t$, the compactly supported distribution kernel has a smooth Fourier multiplier $U_t(p)$, unitary almost everywhere and hence everywhere. To see the derivative bounds without presupposing a physical distance, choose a smooth compactly supported cutoff equal to one near $K$. Rescale it as $\chi(x/|t|)$. Multiplication of the kernel by this function changes nothing. In Fourier space this expresses $U_t$ as a convolution with $|t|^d\widehat\chi(|t|p)$ up to Fourier normalization. Its first and second coordinate derivatives have integrable norms bounded by constants times $|t|$ and $t^2$ respectively. Since $`\|U_t(p)\|=1`$, the same orders bound the multiplier derivatives.

The group identity holds everywhere by continuity in momentum. Strong continuity at zero implies convergence to $I$ in mean square over any bounded momentum box, by testing constant internal vectors on that box. The first derivative bound then gives pointwise convergence everywhere. Each fibre is a continuous finite-dimensional unitary group, so it has a Hermitian generator. Every second difference along a fixed covector of $(U_t-I)/t$ tends to zero by the second derivative bound. Its pointwise limit $-iH$ is locally Lipschitz by the first derivative bound. Vanishing second differences and continuity make it affine. This argument would fail for exponentially small propagation tails in place of strict support.

Conversely the normal form defines a strongly continuous homogeneous unitary evolution. The conserved density $\psi^\dagger\psi$ has currents $\psi^\dagger A_j\psi$ in the drift frame. In a covector direction $k$ the absolute flux is bounded by $\sqrt{q(k)}$ times the density because $A(k)^2=q(k)I$. Integrating outside moving half-spaces gives finite propagation. Squaring the principal symbol exhibits the characteristic speeds in each direction, with both signs present by anticommutation with a perpendicular generator.

## 3. From one mark to two closed returns

Prepare a fixed unit vector $u$ for one meaning and the normalized projector onto $u^\perp$ for the other. Allow a known prior trip $G$. At the split the two possibilities occupy the ray $w=Gu$ and its orthogonal complement. Put

$$
U_\pm=U_t(p\pm k),\quad K_0=(U_++U_-)/2,\quad K_1=(U_+-U_-)/2,\quad
F=K_1^\dagger K_1,\quad V=U_+^\dagger U_-.
$$

The two effects are $I-F,F$. For each recorded port the two output supports must be orthogonal to distinguish the alternatives perfectly. This is equivalent to $\langle w|F|z\rangle=0$ for all $z\perp w$. Thus $w$ must be an eigenvector of $F$. Orthogonality also suffices by measuring the corresponding support projectors at each port.

All prior rays form a connected set, since all durations in a finite word can be run continuously down to zero. Their span is invariant and hence the full space by connectivity. The continuously varying eigenvalue $\langle w|F|w\rangle$ takes only finitely many values and is therefore constant. **One movable mark forces $F$ to be scalar.** Conversely scalar $F$ makes both Kraus operators proportional to unitaries or zero. A port-dependent inverse restores any internal state, even one correlated with a separate system. For full-memory protection one can simply use all initial rays.

For a smaller task algebra the corresponding criterion is that $F$ commute with the required sharp questions. The orthogonality proof applies separately to each yes/no split. The polar decompositions $K_j=Q_j\sqrt{K_j^\dagger K_j}$ with unitary extensions $Q_j$ give sufficiency by undoing $Q_j$ and ignoring the port. This relates the test to [R100's decision algebra](../../R100/Select/Decision.md) and to established results on [environment-assisted recovery](https://arxiv.org/abs/quant-ph/0209025) and [correction of observables](https://arxiv.org/abs/quant-ph/0608071).

### The analyzer can be unknown and unbalanced

Replace the equal split and real recombiner by **any fixed, nontrivial coherent comparison** with resolved outcomes

$$
K_j=a_j U_+ + b_j U_-,\qquad
\sum_j (|a_j|^2+|b_j|^2)=1,\qquad \sum_j\bar a_j b_j=0 .
$$

Here the complex amplitudes include the initial path weights and a fixed analyzer on the two paths, with the common drift already compensated. At least one $z_j=\bar a_j b_j$ must be nonzero. For example these equations hold for any initial path superposition and any rank-one path measurement with fully resolved outcomes. The model excludes an internal-state-dependent analyzer or a timing-dependent choice of which port basis to read.

The proof for one ray applies separately to each effect

$$
F_j=(|a_j|^2+|b_j|^2)I+z_j V+\bar z_j V^\dagger.
$$

Since $V=I+2it A(k)+O(t^2)$, its first-order contribution is $-4t\mathrm{Im}(z_j) A(k)$. Any active centered direction is nonscalar. Protection for all small times therefore **forces** every $z_j$ to be real. For one nonzero real $z_j$, scalarity of $F_j$ is exactly scalarity of the balanced difference effect $F$. Conversely if $F$ is scalar and every $z_j$ real, all outcomes are proportional to unitaries or zero. Thus the existence of even one such fixed, interference-sensitive analyzer preserving the mark is equivalent to the same law. The sign and magnitude of its real contrast can be left open. The specific probability and error estimates below use the calibrated balanced version.

### A direct comparison with the original law

Write $\tau=\mathrm{tr}/N$ and $\mathcal V(F)=\tau[(F-\tau(F)I)^2]$. From $F=(2I-V-V^\dagger)/4$,

```math
r_j=\mathrm{Re}\,\tau(V^j),\qquad
\tau(F)=(1-r_1)/2,\qquad
\boxed{8\mathcal V(F)=1+r_2-2r_1^2.}
```

This nonnegative expression vanishes precisely at scalar $F$. If these internal trips form the represented system of the [original return law](../../R98/Foundation/README.md), then $\tau(V^j)=W(v^j)/W(1)$ for the corresponding closed trip $v$. A full apparatus trace cannot be replaced by a subspace trace unless the reduction is justified. The equation checks a property of normalized returns without assigning an external length to a spatial direction. It does not follow from positivity of the return law alone.

A clean control and a maximally mixed internal register can estimate $r_j$ by the real interferometric contrast of controlled $V^j$. The second comparison requires coherent repeated access to the closed trip including the inverse, or an equivalent implementation. It is not two copies of the first recorded bit. See [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9802037) and [an optical trace experiment](https://arxiv.org/abs/1508.01188).

**If time reversal is unavailable**, compare the two forward arms directly for $r_1$. For $r_2$ take two freshly mixed, independent internal registers and compare $U_+\otimes U_+$ with $\mathsf{Swap}(U_-\otimes U_-)$. Both arms use forward evolution only. The real contrast is $r_2/N$ because $\mathrm{tr}(\mathsf{Swap}(X\otimes Y))=\mathrm{tr}(XY)$. A coherent controlled exchange of the two registers trades for the inverse. The reduced contrast costs a factor $N^2$ in the second sample size under the same bounded-sign confidence estimate.

**What the variance costs.** Let $x,y$ be the smallest and largest eigenvalues of $F$, with orthogonal vectors $a,b$. Encode a fair bit in $(a+b)/\sqrt2$ or $(a-b)/\sqrt2$. The optimal probability after reading the port is

$$
P=\tfrac12\left[1+\sqrt{xy}+\sqrt{(1-x)(1-y)}\right].
$$

Indeed the output difference in each port is the sum of the two cross terms between orthogonal images of $a,b$. Its trace norm is twice the product of their norms. Optimizing a binary decision takes half the sum of positive eigenvalues above chance for this unweighted difference. The bracket's two square roots sum to at most $\sqrt{1-(x-y)^2}$ by squaring. Therefore $1-P\ge(y-x)^2/4\ge\mathcal V(F)$, the last inequality following by bounding variance about the midpoint. This witnesses loss of some internal distinction. It need not be the specific initial marker.

## 4. Classification by three short-time coefficients

Let $H=H(p)$ and $A=A(k)$. Scale the arm difference by a real parameter $\lambda$, so the two generators are $H\pm\lambda A$. If $F$ is scalar for every comparison then its quadratic coefficient in $\lambda$ is scalar. By differentiating the exponential, that coefficient, divided by $t^2$, is the square of the Hermitian average $`t^{-1}\int_0^t e^{isH}A e^{-isH}\,ds`$. Conjugate to center the averaging interval about zero. With $`D_j=\mathrm{ad}_H^j A`$ and $`\mathrm{ad}_H L=[H,L]`$, the centered average is

$$
S=A-\frac{t^2}{24}D_2+\frac{t^4}{1920}D_4+O(t^6).
$$

The terms through order four in $S^2$ correspond to orders two, four and six in the original port. Scalarity through any given order is invariant under the analytic conjugation.

### Order two gives the cone

The constant term $A^2$ must be scalar. Taking its normalized trace and polarizing gives $A(k)^2=q(k)I$ and the spatial Clifford relations in section 1. In what follows use a $g$-orthonormal covector basis chosen **after** this step and write $A_i=A(e_i)$. Identity matrices and real scalar coefficients are implicit when a matrix is called scalar.

### Order four isolates a mass

The next term requires $`\{A,D_2\}`$ scalar. Twice commuting $A^2$ with $H$ gives $`\{A,D_2\}=-2D_1^2`$. Fix $A=A_r$. The part of $H$ anticommuting with $A_r$ is

$$
L_r=(B-A_r B A_r)/2+\sum_{s\ne r}p_s A_s,\qquad [H,A_r]^2=-4L_r^2.
$$

Thus $L_r^2$ is scalar at every $p$. Its linear coefficient in $p_s$ requires $`\{A_s,(B-A_r B A_r)/2\}`$ scalar for each $s\ne r$.

The maps $T_i(B)=A_i B A_i$ are commuting involutions. Split $B=\sum_J B_J$ by their simultaneous signs, with $B_J$ anticommuting exactly at indices $i\in J$ and commuting at all others. The preceding condition says

$$
2A_s\sum_{J:\ r\in J,\ s\notin J} B_J\quad\text{is scalar}.
$$

Multiplying by $A_s$ leaves a multiple of $A_s$, whose negative signs are precisely all indices except $s$. Distinct sign spaces are independent. Every nonempty proper $J$ can be tested with $r\in J,s\notin J$. Only the indicated multiples, the empty sign set and the full sign set survive. Hence

```math
B=C+A(b)+M,\qquad [C,A_i]=0,\quad \{M,A_i\}=0.
```

Evaluating $L_r^2$ at $p=-b$ gives $M^2=m^2 I$ with $m\ge0$. These conclusions still allow $C$ to mix opposite mass signs.

### Order six fixes the remaining mixing

Now $D_1^2$ and $`\{A,D_2\}`$ are scalar. Twice commuting each of these with $H$ yields $`\{D_1,D_3\}=-2D_2^2`$ and $`\{A,D_4\}=2D_2^2`$. The fourth-order term in $S^2$ therefore equals

```math
D_2^2/576+\{A,D_4\}/1920=D_2^2/360.
```

Fix any normalized arm $A^2=I$. Decompose $H=C+uA+L$, with $L=M+T$ and $T$ the part of $A(p+b)$ perpendicular to $A$. Thus $`\{L,A\}=0`$ and $L^2=\ell^2 I$. Put $D=[C,M]$. It anticommutes with each spatial generator and with $M$ because $M^2$ is scalar. A direct commutation gives

$$
D_2=2DA+4\ell^2 A-4uL.
$$

Changing the central momentum parallel to the arm changes $u$ while $L$ stays fixed. In $D_2^2$ the only potentially nonscalar coefficient linear in $u$ is $-16DAL$ since $DA$ commutes with $L$. Thus $DAL$ is scalar. Its trace is zero. In fact $\mathrm{tr}(DAT)=\mathrm{tr}(C[M,AT])=0$ and $\mathrm{tr}(DAM)=-2m^2\mathrm{tr}(CA)=0$, the last by conjugating with a perpendicular spatial generator. If $m>0$, both $A$ and $L$ are invertible and $D=0$. If $m=0$, Hermiticity already gives $M=0$. Therefore $[C,M]=0$.

### All times and the number of internal components

Conversely set $J_\pm=A(p+b\pm k)+M$ and $E_\pm^2=q(p+b\pm k)+m^2$. Then

```math
U_\pm=e^{-itC}[\cos(tE_\pm)I-i\,\sin(tE_\pm)J_\pm/E_\pm]
```

with the continuous value at zero. In either port the bracket is a real multiple of the identity plus $i$ times a real linear combination of Clifford generators. Its squared norm operator is scalar. This proves protection at every time, completing the equivalence.

For connected generators $C$ is scalar, since each of its eigenspaces is invariant. Count $s=d$ anticommuting unit generators at zero mass, and $s=d+1$ when the normalized mass $M/m$ is present. In an irreducible system

$$
N=2^{\lfloor s/2\rfloor}.
$$

To see it, pair the generators $\Gamma_{2j-1},\Gamma_{2j}$ and diagonalize the commuting Hermitian involutions $i\Gamma_{2j-1}\Gamma_{2j}$. Choose one joint eigenvector, diagonalizing the unpaired generator too if present. Applying products of the odd member of each pair flips the chosen signs independently. These $2^{\lfloor s/2\rfloor}$ vectors are orthogonal, and their span is invariant under every generator because each even member can be expressed using its partner and the corresponding involution. Connectivity makes that span the entire system.

In three active directions this leaves a two-component massless system or a four-component massive system. A measured dimension alone does not select three directions. Several masses, interactions, a shared metric across isolated systems and the sign or value of gravitational coupling do not follow. With physically separate sectors there need be no coherent requirement across them.

## 5. A finite set of exact comparisons

The following count addresses an ideal calibration with access to exact port effects or exact returns. It bounds the number of settings, not the statistical resolution required.

* Choose any basis $f_i$ of the momentum labels. Use as arms the $d$ basis vectors and their $\binom d2$ pair sums. Use the $d+1$ centers $0,f_1,\ldots,f_d$. At each arm and center take contrasts $\lambda=1,2,3$.
* At each configuration assume all arm generator norms are bounded by $\Omega$. Take times $j\Delta$ for $j=1,\ldots,2N^2-1$, where $0<\Omega\Delta<\pi/2$. Check the two-return identity at each time. Zero time is automatic.

To justify the time grid, subtract the scalar part from $F$. Each matrix entry is a sum of at most $2N^2$ complex exponentials from differences between the two arm spectra and their negatives. Equal frequencies are grouped. The spacing prevents aliasing across $[-2\Omega,2\Omega]$. The first samples, including zero, therefore give a Vandermonde system on distinct phases. Vanishing forces the traceless part to vanish at all times for that configuration. This reasoning applies to the matrix entries after exact scalarity has been certified. It does not count frequencies in the squared variance.

At time order $j\le6$ the uncentered port coefficients are even polynomials in $\lambda$ of degree at most $j$ vanishing at zero. Thus the three positive contrasts determine the coefficient of $\lambda^2$. The order-two test is quadratic in the arm coordinates and so extends to all arms by polarization. At order four, $[H(p),A(k)]^2$ is likewise quadratic in $k$. Once the Clifford relations hold, its term quadratic in $p$ is scalar because $[A(p),A(k)]^2=-4(q(p)q(k)-g(p,k)^2)I$. Its traceless part is affine in $p$ and pinned by the $d+1$ centers. Order six needs just one basis arm and the two centers $0,f_1$ along it after normalization. The variation in $u$ used above cancels all nonscalar terms except the one sought.

**For $d=3,N=4$ this is 72 configurations at 31 nonzero times**, or 2,232 pairs of real returns. No minimality claim is made. The bound on frequencies is experimental information. Without it, a single grid could miss arbitrarily rapid motion. Exact Vandermonde inversion can also be very poorly conditioned.

### One marker with finitely many prior trips

For the connected version, the family at $0,f_i$ already generates all invariant-subspace constraints by affinity. Use short steps $U_\delta$ at these momenta with $`\delta\|H\|<\pi/2`$, so the unitaries separate eigenvalues of the corresponding generators and every ray has nonzero overlap with its image. Starting at $u$, if the current span is proper then one such step sends one of the spanning rays outside. Include that image. After $N-1$ additions there are $N$ independent rays joined by edges of nonzero overlap. Eigenvectors of $F$ joined by such an edge have equal eigenvalues. These $N$ marker preparations suffice at each configuration. Choosing them this way uses calibration. Trying every word of length at most $N-1$ avoids that selection.

### A noncircular check on the missing assumption

Connected dynamics does not provide protection for free. If the receiver simply records **which arm** was taken and never recombines them, each conditional operation is already proportional to a unitary for every Hamiltonian. That test has no selecting power. Conversely a relative phase of $\pi/2$ at recombination generally puts a nonscalar term linear in $t$ into $F$, even for an exact Dirac signal. Section 3 shows why a protective analyzer would have to choose a real relative phase in the drift frame. Neither the availability of a notebook nor conservation of probability forces the choice to record interference.

## 6. Tolerances that do not require spectral inversion

**Short exposures.** Let the norms of both arm Hamiltonians be at most $\Omega$. Replace $K_1$ by $K'=e^{itH(p)/2}K_1 e^{itH(p)/2}$, preserving the eigenvalues of $F$. The constant and quadratic coefficients vanish, the linear term is $-it A(k)$, and the third derivative in operator norm is bounded by $(2\Omega)^3$ by differentiating the three factors. Hence

```math
\|iK'/t-A(k)\|\le 4\Omega^3 t^2/3,\qquad \|K'/t\|\le\|A(k)\|\le\Omega .
```

The second estimate uses the integral formula for the difference of the arm unitaries. Let $`[R]_0=R-\tau(R)I`$ and $`\|R\|_{2,\tau}^2=\tau(R^\dagger R)`$. Squaring the amplitudes and using orthogonal projection off the scalar direction gives

```math
\big\|[A(k)^2]_0\big\|_{2,\tau}\le
\frac{\sqrt{\mathcal V(F)}}{t^2}+\frac83\Omega^4 t^2.
```

The same rightmost term bounds the absolute difference between the two norm readings. The error explicitly trades short-time resolution against finite evolution. It bounds deviations from the Clifford **square** in the tested direction. It is not a stable inference of all parameters from noisy finite observations.

**Imperfect recovery.** For $N$ independent unit rays $w_j$ joined by a tree of overlaps of magnitude at least $\mu>0$, let $\sigma$ be the least singular value of the matrix of columns $w_j$. Suppose the binary task on each ray and its maximally mixed complement, with equal priors, has error at most $\epsilon$. Then

$$
\sqrt{\mathcal V(F)}
\le \frac{\sqrt N}{\sigma}
\left(1+\frac{2(N-1)}{\mu}\right)
(1+\sqrt{N-1})\sqrt{2\epsilon}.
$$

For a ray $w$ let $Q$ accept that ray in the difference port. The false rejection probability there is at most $2\epsilon$. The acceptance weight on any orthogonal unit $z$ is at most $2(N-1)\epsilon$ by positivity and the complement average. Split $\langle K_1 w,K_1 z\rangle$ using $Q$ and $I-Q$ and apply Cauchy–Schwarz. This bounds the approximate eigenvector residual $`\|(F-\langle w,Fw\rangle I)w\|`$ by $\eta=(1+\sqrt{N-1})\sqrt{2\epsilon}$. The expectations along an edge differ by at most $2\eta/\mu$ by Hermiticity. Compare all with one root, bound the Frobenius norm on the $N$ columns and apply the inverse column matrix. The result shows exactly why nearly parallel or nearly disconnected markers carry weak evidence.

## 7. A connected alternative with two speeds

Take three active directions, Pauli matrices $\sigma_i$ on one factor and a second two-state species label. With $a=3/4$, $b_0=1/4$, $h=1/\sqrt2$, compare

$$
H_{\rm split}(p)=(p\cdot\sigma)\otimes(aI+b_0Z)+h I\otimes X,\qquad
H_{\rm common}(p)=a(p\cdot\sigma)\otimes I+h I\otimes X.
$$

The second is a common-speed control with an additional commuting internal evolution. The first has local species conversion and a single connected internal system. Indeed the squared slope along any basis axis separates the two species, so a common commutant must be block diagonal. The three Pauli matrices make each block scalar. The exchange $hX$ forces the two scalars to agree. Nonetheless the positive characteristic speeds are $1$ and $1/2$ and a change of spatial units cannot equate them.

**Why merely seeing the earliest edge fails.** Restrict to propagation along the third axis and spin $+1$. Start with an impulse in the slow species, and let $s=(x-t/2)/(1/2)$ denote time spent fast for a path arriving at $x$. For $`0<s<t`$ the transfer amplitudes per unit $s$, to fast and slow respectively, are

```math
\begin{aligned}
K_{fs}&=\sum_{j\ge0}
\frac{(-ih)^{2j+1}s^j(t-s)^j}{(j!)^2},\\
K_{ss}&=\sum_{j\ge1}
\frac{(-ih)^{2j}s^{j-1}(t-s)^j}{(j-1)!\,j!}.
\end{aligned}
```

There is also a unit slow impulse at $s=0$. To derive the terms, expand the exchange interaction in ordered times. A path with $2j+1$ switches has $j+1$ intervals of each species. For fixed total duration the two simplexes have volumes $s^j/j!$ and $(t-s)^j/j!$. With $2j$ switches there are $j$ fast intervals instead. The series converge absolutely. Close to the fastest edge the first amplitude tends to $-ih$ and the second is $-h^2(t-s)+O((t-s)^2)$. Thus even a slow source and slow receiver have support arbitrarily near the fast front. The direct fast impulse is also present for a fast source. A single common edge need not be a common characteristic law.

**Two returns separate the devices.** At $p=0$, $k=e_3$, $t=\pi/3$, both have $r_1=0$. In each spin block of the split model the closed trip is a scalar phase $e^{\pm 2iat}$ times a determinant-one two-state unitary whose half trace is

$$
\cos\theta=1-\frac{2b_0^2}{h^2+b_0^2}\sin^2(t\sqrt{h^2+b_0^2})=\frac89.
$$

This follows by multiplying the two exponentials of $hX\pm b_0Z$. The common control has $\cos\theta=1$. Since $2at=\pi/2$,

| Reading | Common control | Coupled split model |
|---|---:|---:|
| First real return | 0 | 0 |
| Second real return | $-1$ | $-47/81$ |
| Port variance across internal eigenstates | 0 | $17/324$ |
| Best recovery of the phase bit between extremal rays | 1 | $17/18$ |

The split effect has eigenvalue separation $\sqrt{17}/9$ and symmetric endpoints about $1/2$. The table is a prediction for these prepared devices. It does not assert that vacuum light splits.

**Protocol.** Fix this setting before collecting data. Independently prepare a maximally mixed four-state internal record and a clean control. Randomize between the two controlled returns with 8,192 independent shots per return and report every sign. With at least 99% joint coverage, both real-return errors are at most $\epsilon=\sqrt{2\log(400)/8192}$ under fixed settings by the bounded-sign [Hoeffding inequality](https://doi.org/10.1080/01621459.1963.10500830). Use the lower bound

$$
\mathcal V(F)\ge [1+\hat r_2-\epsilon-2(|\hat r_1|+\epsilon)^2]/8 .
$$

At the exact split means its right side is 0.04732. A positive value excludes full protection for the tested comparison given the assumed access and calibration. Independently bound coherent implementation error, phase drift, mixing-state error and readout bias, and add their return tolerances to the sampling errors. A small measured value at this one configuration does not establish the law. These shots have not been taken.

### Why order six and varied centers matter

Let $A_i=\sigma_i\otimes Z$, $M=I\otimes X$, $C=0.7 I\otimes Z$. Then $[C,M]\ne0$. At $p=0$ every port effect is scalar for all arm lengths and times. Diagonalize spin along the arm. The two spin blocks merely interchange the two arms, and the two internal unitaries in a block are determinant-one two-by-two matrices, for which $V+V^\dagger$ is always scalar. For $p=k=e_3$ the port's first nonscalar time coefficient is at order six, verified in the [power-series calculation](check.py). In contrast, extending the Clifford carrier by a second copy with a different mass magnitude already gives an order-four split. A speed test alone misses both cases.

## 8. What a finite device can actually implement

Exact momentum fibres on the infinite line are a mathematical idealization. For a finite comparison, put the collinear example on a periodic ring of circumference $2\pi$ so $p=0,\pm1$ are normalizable modes. Adding a momentum offset is multiplication by a position-dependent phase. An opposite shift of a second register can keep total momentum fixed, followed by the inverse shifts before recombination. This does not supply an energy-preserving autonomous switch, a free phase reference or a local source at a single site. Momentum preparation, phase alignment and controlled inversion remain experimental resources. [R100's return test](../../R100/Reuse/README.md) is one reason to keep them explicit.

For $n$ ticks use $24n$ sites, step time $\delta=t/n$ and a local translation by $4$ or $2$ sites in the split model, signed by spin. The control translates by $3$ sites. The spacing is $\delta/4$. Apply the on-site mixing $\exp(-i\delta h I\otimes X)$ after each translation. Each step is reversible and has finite range. On either selected arm, the difference between the $n$-step product and the continuum unitary in operator norm is at most

```math
e_n=\frac{t^2}{2n}\|[h I\otimes X,A(k)]\|=\frac{t^2h}{4n}
```

for the split model, and zero for the control. Integrating the two-term product error over the time triangle gives one-step error at most $`\delta^2\|[B,A(k)]\|/2`$ by unitarity. Telescoping the steps gives the displayed bound. The second real return changes by at most $4e_n$ by the same argument on its four factors. The [full site calculation](results.txt) at 384 sites gives $r_2=-0.57995804$ versus the continuum $-47/81$. Even the conservative bound 0.04847 leaves the two devices well separated. This simulation fixes the ring controls, with no sampling noise.

**Counterexample to dropping continuous time.** On a square lattice take one step $U(x,y)=e^{-ix X}e^{-iyY}$, two local conditional shifts in momentum notation. It has determinant one, so for every pair of arms and every integer number of steps $V+V^\dagger$ is scalar. The internal mark always survives. Yet the eigenphase obeys $\cos\theta=\cos x\cos y$. Its leading quadratic form is $x^2+y^2$ but the phases at $(\pi/2,0)$ and $(\pi/\sqrt8,\pi/\sqrt8)$ differ at equal radius. The discrete dynamics lacks the exact continuum shell. Continuous locality is a substantive input even when the test on recorded answers is perfect.

## 9. Scope and reproduction

The project previously asked what follows **if** all scalar polarizations share a metric cone. This chapter asks a different question for a homogeneous first-order complex amplitude system. A particular way of preserving a prior binary distinction forces a common cone and a mass structure. The counterexamples show that communication, the fastest edge, one unshifted comparison or recovery after discrete ticks do not do the same job. There is no proof here that an observer must protect such a mark in this recombination basis. A finite tolerance and the costs of maintaining the phase standard are especially important for that open question.

The argument is local in the sense of a homogeneous propagation experiment. Applying it to a varying background would require a justified freezing limit. Even successful tests of the leading coefficients point by point would leave the connection between local frames and the evolution of the metric to be derived. The finite-time classification of the mixing term relies on homogeneity and cannot simply be applied to time-dependent coefficients.

The prior literature includes [Dirac's linear wave equation](https://www.physics.rutgers.edu/~chakhalian/QM502_2019/Dirac.pdf), [D'Ariano and Perinotti's automaton derivation](https://arxiv.org/abs/1306.1934) and [a Gram-matrix construction for isotropic automata](https://arxiv.org/abs/1703.05890). Those routes and the recovery literature cited above inform the problem. The assumptions, finite comparison criterion and derivations used here are stated explicitly. Priority is unassessed.

Run `python -B check.py` in this directory with Python 3.10 or newer and NumPy. Compare [the saved transcript](results.txt). The program tests the return identity and decision bound on random systems, a spanning one-bit challenge, the weak-arm series, the full finite set of configurations on two models, the two-speed fronts by Fourier quadrature and the finite-site dynamics. Tolerances use floating point. The general operator results are written proofs. No experimental observation, Lean certification of this chapter or selection of the physics of our universe is claimed.
