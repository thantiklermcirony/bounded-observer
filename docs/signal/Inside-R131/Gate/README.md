[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Gate/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A stationary reader with a finite clock delay

**Daniel John Murray · Bounded Observer R131 · 25 December 2026 · Conditional construction**

[Lean algebra](../../../../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R131/Gate/Gate-log.txt) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R131/Gate/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R131/Gate/check.txt)

An instrument need not carry a list of the cell's energies. A single continuous band of clock energies and a four-state indicator suffice to ask how much of a local launch lands near a chosen frequency. The question has finite resolution. It cannot certify the absence of a line of arbitrarily small weight.

The cost of precision is in the set of clock delays that can be implemented. The underlying clock has infinitely many possible energies. A finite set of fixed clock levels generally fails for the exact additive constraint. These are important differences between a finite output, a finite band and a finite underlying system.

## 1. Launch and reference

Take the R129 and R130 model, with $P=W^4,\ W\ge2^{20},\ L=9W,\ c=1/(4P)$ and real symmetric matrix potential $V$ on $[0,L]$,
$$
 H=c\partial_r^2+V,\qquad C(q)=q+H.
$$
Dirichlet walls, compact resolvent and $V=2P I$ on $J=[1/2,1]$ are required. The variable probe in $[0,1/2]$ is untouched. Use a common radiation clock with continuous offset $`-1024<q<1024`$ and Lebesgue measure. Only roots strictly inside the band count. Clock plus system in the unconstrained Hilbert space has zero ordinary square-integrable kernel. We assume the physical inner product obtained by inserting $\delta(C)$ between test states, a group averaging prescription. For the unmodified constraint this amounts to
$$
 \langle F,G\rangle_{\rm phys}
 =\sum_{|E|<1024}\langle P_E F(-E),P_E G(-E)\rangle .
$$
Here $P_E$ is the complete spectral projection of $H$. This follows by diagonalizing $H$ and using the unit slope of $q+E$. States are solutions in the weak sense. See [Marolf on group averaging](https://arxiv.org/abs/gr-qc/0011112) and [Höhn, Smith and Lock on relational dynamics](https://arxiv.org/abs/2007.00580).

Take a constant clock profile and a unit launch $x$ supported in $[5/8,7/8]$ with marker in blank state $e$. Write

```math
 p_E=\frac{\|P_E x\|^2}{\sum_{|D|<1024}\|P_D x\|^2}.
```

The inputs to the prescription require no eigensolver. The constraint supplies the selection. Preparing its physical state by a dynamical process is a separate assumption. For example use a fixed unit internal direction and a normalized envelope $\sin^{20}(4\pi(r-5/8))$ times the carrier $`\exp(-2iP\sqrt2\,r)`$ on that interval and zero outside. Conjugating by the carrier leaves $\partial^2/(4P)-i\sqrt2\partial$. The envelope and first nineteen derivatives vanish at the edges. Its Fourier frequencies have magnitude at most $80\pi$. Orthogonality on the interval and ten applications of the operator bound the excluded norm by
$$
 \left(\frac{80\sqrt2\pi+(80\pi)^2/(4P)}{1024}\right)^{10}<3\cdot10^{-5}.
$$
Other launches give other spectral weights. Band retention never supplies a lower bound on any particular $p_E$.

A fixed finite additive clock with levels $q_j$ allows only $E=-q_j$. A strictly rising simple branch intersects these values at finitely many settings. Even countably many fixed levels cover at most countably many settings on that branch. Varying the clock with the unknown energies would reintroduce the calibration problem.

## 2. A positive filter with four states

Choose a target $E_c$ in the band, a reference step $\tau=\pi/2048$ and odd $M=2N+1$. Let $z=\exp(i\tau(-q-E_c))$. We seek the conclusive yes probability proportional to
$$
 K_M(z)=D(z)^2,\qquad D(z)=\frac{1}{M}\sum_{j=-N}^N z^j .
$$
This is a peak-one Fejér kernel. Its expectation is the triangularly weighted time autocorrelation of the band launch, demodulated at $E_c$. Only delays from $-(M-1)\tau$ to $(M-1)\tau$ occur. This Fourier principle also appears in [phase estimation](https://arxiv.org/abs/quant-ph/9708016).

Here is a real unit output vector independent of the cell's spectrum. Since $D$ is real on the circle with magnitude at most one, write $1-D^2=|B(z)|^2$ there, where $B$ has degree at most $2N$. Indeed for $N>0$, multiply by $z^{2N}$ and pair roots related by reciprocal conjugation. Roots on the circle have even multiplicity by nonnegativity. Select one root from each pair and half the multiplicities on the circle. The product polynomial and its reversed conjugate reproduce the cleared polynomial up to a constant. Dividing back on the circle shows the constant is positive and can be absorbed into the product. For $N=0$ take $B=0$. This is the scalar Fejér–Riesz factorization.

Set
$$
 u(q)=(0,D(z),\Re(z^{-N}B(z)),\Im(z^{-N}B(z))),\qquad e=(1,0,0,0).
$$
Then $u\perp e$ and every entry has harmonics of order at most $N$. The yes indicator selects the second component. For an elementary example $M=3$ and $\theta=\arg z$ give entries
$$
 0,\quad (1+2\cos\theta)/3,\quad \sqrt{2}(1-\cos\theta)/3,\quad
 \sqrt{2/3}\sin\theta .
$$
The replay checks this case and a larger construction. For a simultaneous scan of all $M$ Fourier bins, instead use $M+1$ states with output amplitudes $D(z\exp(-2\pi i j/M))$, $j=0,\ldots,M-1$, in addition to the blank coordinate. Discrete Fourier orthogonality gives unit norm. Four states suffice for one selected peak. Changing its center requires a fresh setting.

## 3. Exact finite-delay gate

Take smooth spatial angle $\alpha$ with value zero on the launch interval, $\pi/2$ outside $[9/16,15/16]$, and transitions on $[9/16,5/8]$ and $[7/8,15/16]$. Define
$$
 J_q=u(q)e^T-eu(q)^T,\quad U=\exp(\alpha J_q),\qquad
 C_1(q)=q+c(\partial_r-\alpha' J_q)^2+V .
$$
The potential acts only on the original internal space. Since $(\partial_r-\alpha' J_q)U=U\partial_r$ as operators, $C_1=U C U^T$. Both walls and all energies are preserved. The marker is blank at the launch. It carries $u(q)$ on both outer regions for both propagation directions. Every coefficient in the added connection has harmonics through at most $2N$ because the square contains at most two factors $J_q$. A factor $\exp(i j\tau q)$ translates the coordinate conjugate to the clock energy by $j\tau$ up to sign convention. These are bounded translations on the band under Fourier synthesis. The model assumes access to both signs or coherent compensated delays. This is a bound on the range of clock translations in the interaction. It is no bound on total preparation time, circuit depth or elapsed laboratory time.

This route **adds a matrix connection** to the spatial momentum. It is a change of basis if the detector is rotated too. We fix the marker basis at the source and detector and vary the intervening connection. Their relative orientation is an apparatus assumption. The construction does not generate a measurable effect from a coordinate change alone.

## 4. Alternative using only an added potential

If a derivative coupling is unavailable, the following gate has exactly the same on-shell input and exterior output with a different assumption. It uses a smooth function of the clock energy with no strictly finite translation claim. In each transition interval let $f$ be a nonnegative smooth unit-area bump supported inside. Set
$$
 k=2P\sqrt{2+q/P},\quad s=k+\pi f,\quad A=\sqrt{k/s},\qquad
 \Pi=\tfrac12(e-u)(e-u)^T .
$$
On that interval add to the Hamiltonian
$$
 \frac{1}{4P}\left(s^2-k^2+\frac{s''}{2s}
                    -\frac{3(s')^2}{4s^2}\right)\Pi .
$$
It is bounded on the common band, with spatial size bounded independently of $M$ for fixed bumps. Finer resolution increases its variation with $q$.

In the selected channel both $A\cos\int s$ and $A\sin\int s$ solve the modified equation. Direct substitution uses $2A's+As'=0$ and $A''/A=3(s')^2/(4s^2)-s''/(2s)$. At the outer endpoints $A=1,A'=0$ and exactly $\pi$ extra phase has accumulated. Relative to free propagation both value and derivative are multiplied by $S=I-2\Pi$. This reflection interchanges $e$ and $u$. Two gates give identity for every $q$, including a neighborhood of each root. No energy level or coupling of the unknown region was used to tune them.

**Normalization matters.** Denote this modified constraint by $C_2(q)$. At fixed $q$ launch arbitrary left-wall derivative data independent of $q$. Let $Y$ be the corresponding matrix of fundamental solutions, with zero left-wall values. The final value and derivative matrices for the two gates equal the original unmodified ones as functions of $q$. Differentiate $C_2Y=0$ and integrate by parts. At a root, for columns with zero right-wall value,

```math
 \int Y^\dagger(\partial_q C_2)Y\,dr
       = c Y'(L)^\dagger\partial_q Y(L).
```

The right side is unchanged. For the original problem the left side is the ordinary Gram matrix on the root space. Thus the crossing form is positive definite and identical, even at a multiple root. To see its role, split the constraint at the root into the kernel and its orthogonal complement. The complement is invertible locally after compression. Taking its Schur complement gives the crossing form times $q-q_0$ plus terms of second order. Equivalently, in an orthonormal kernel basis the crossing eigenvalue slopes are the eigenvalues of this positive form. The delta weight is the inverse slope on each such component. In arbitrary root columns $Y$ this gives the kernel $Y(\int Y^\dagger\partial_q C_2 Y)^{-1}Y^\dagger$ at the root. Choosing the old columns orthonormal makes this middle matrix identity.

In the central launch region the new columns equal the original columns multiplied on the marker by $S$. Outside the gates they equal the original columns. Hence injecting $x e$ in the center selects the exterior amplitudes $P_E x\otimes S e$. This gives the same weights $p_E$ and exterior vector as the connection construction. Using the ordinary norm of the modified wave throughout the gate without the slope correction could give a different answer.

## 5. Reading the fixed indicator

We assume a local position mask and marker measurement on the **physical** state. More precisely on each old normalized root space, evaluate the exterior wave, multiply by a position acceptance probability $w$ and project the marker in its fixed basis. The accepted quadratic forms are positive. Their sum is bounded by identity since outside the transitions the wave differs only by a marker rotation. Assign the complement to abstention. The direct sum over the clock energy labels is a physical POVM. This specification does not require measuring the energy label itself. A microscopic detector realizing this POVM is an input.

The following mask avoids assuming which side of the launch the wave occupies. Put $d=1/8$ and let $h$ equal $-d$ from $35/64$ to $61/64$, $13/16$ on the two margins from $33/64$ to $35/64$ and $61/64$ to $63/64$, and zero elsewhere. Set $`w=d+h*\rho*\rho`$ where $\rho$ is the normalized constant density on $[-1/128,1/128]$. Thus $0\le w\le15/16$, $w=0$ on $[9/16,15/16]$ and $w=d$ outside $J$. The mask is independent of $q$.

On $J$ any unmodified normalized eigenfunction is $a e^{ikr}+b e^{-ikr}$ with vector coefficients. Write $`Z=\|a\|^2+\|b\|^2`$. Its intensity is $Z$ plus a sinusoid at frequency $2k$ of amplitude at most $Z$. The integral on $J$ is at least $Z(1/2-1/k)$, hence $Z<3$. The constant component cancels against $\int h=0$. The sinusoid contributes at most

```math
 3\|h\|_1\left|\frac{\sin(k/64)}{k/64}\right|^2
 \le (32/P)^2=\epsilon
```

because $`\|h\|_1=13/128`$ and $k>2P$. For the yes event this gives
$$
 \left|\Pr(\mathrm{yes})-\tfrac18\sum_E p_E K_M(e^{i\tau(E-E_c)})\right|\le\epsilon .
$$
The same error bound holds for every accepted marker event using its corresponding squared amplitudes. The total conclusive probability lies within $\epsilon$ of $1/8$. The probability on the left uses **every** launch. Count the abstentions.

## 6. What the observation can certify

Use a fixed odd $M$ and let $F$ denote the weighted kernel sum. On the band $|\tau(E-E_c)|<\pi$. For radius $r>0$, outside the radius the kernel is at most $\min(1,\pi^2/(M\tau r)^2)=l$ by the chord bound on sine. Within $r_0\le\pi/(M\tau)$ it is at least $4/\pi^2$ by applying the same bound to the numerator. Thus if $|\widehat F-F|\le\delta$,
$$
 \Pr_p(|E-E_c|\le r)\ge\widehat F-\delta-l,\qquad
 \Pr_p(|E-E_c|\le r_0)\le(\pi^2/4)(\widehat F+\delta).
$$
For independent identical physical launches, use eight times the yes fraction and add $8\epsilon+8\sqrt{\log(2/\eta)/(2n)}$ for $n$ launches at one preselected setting with failure probability at most $\eta$. This uses Hoeffding's inequality. It does not cover repeated visits to the same stationary history. Extra instrument errors in the raw probability must be multiplied by eight as well.

With a full band, making the outer leakage at most one percent at $10^{-7}$ cell units needs $M$ at least 204,800,000,000 by this sufficient rule. Even with four marker states the maximum clock translation is about $3.14\cdot10^8$ in model time units. The memory label is cheap compared with the delay.

## 7. Four states cannot remove the clock cost

A definite obstruction applies even if the number of marker states is unlimited. Consider any unit marker state prepared from a fixed blank by
$$
 \partial_l v(q,l)=G(q,l)v(q,l), \qquad G^\dagger=-G ,
$$
where $l$ parametrizes the sequence of gates and the only dependence on $q$ is in these operations. Assume differentiability and finite

```math
 B=\int \sup_{|q|<1024}\|\partial_q G(q,l)\|\,dl .
```

Think of $B$ as the total sensitivity that must be built into the marker operations. The test is for one response as a function of the frequency presented at the marker, before the spatial mask. The same measurement must be used at every frequency.

Integrating the difference of the two evolution equations after conjugation by one propagator gives

```math
 \|v(q_1)-v(q_2)\|\le B|q_1-q_2|.
```

For a common yes effect $0\le R\le I$, the difference in probabilities is at most this distance. Indeed subtract $I/2$ from $R$ without changing that difference, expand in the difference of the two unit vectors and use $`\|R-I/2\|\le1/2`$.

Require the yes probability to match the peak-one kernel to absolute error $\lambda<1/2$ at its center and at a first zero in the band. The zero is $2\pi/(M\tau)$ from the center. Therefore
$$
 B\ \ge\ (1-2\lambda)\frac{M\tau}{2\pi}.
$$
A reader that only has to predict a particular cell with inaccessible frequencies need not meet this uniform test. For a laboratory generator with sensitivity at most $b$ per unit duration, the inequality implies a duration of at least $B_{\min}/b$. The cell construction itself specifies no such laboratory value.

For the connection in section 3, follow one monotone transition from the blank to the exterior. Then $G=\alpha' J_q$ and $\int|\alpha'|=\pi/2$. To bound $`\|\partial_q u\|`$, multiply the Laurent polynomial $u$ by $z^N$ to obtain a vector polynomial $p$ of degree at most $2N$ with unit norm on the circle. Applying the maximum principle to scalar projections of $p$ and of $z^{2N}p(1/z)$ gives $`\|p(z)\|\le\max(1,|z|^{2N})`$. On a circle of radius $1/(2N)$ around any point of the unit circle this is at most $\exp(1)$. Cauchy's derivative estimate and differentiating the removed factor give $`\|\partial_q u\|\le(1+2\exp(1))N\tau`$ for $N>0$. Since $\partial_q u$ is orthogonal to the blank, $`\|\partial_q J_q\|=\|\partial_q u\|`$. The construction thus uses
$$
 B\le \frac{\pi}{2}(1+2\exp(1))N\tau .
$$
The two bounds scale in the same way. An error in the supplied clock energy of magnitude $\sigma$ can move the ideal marker probability by at most $B\sigma$ within the band. This controls the marker response at a given input frequency. It does not control how an imperfect apparatus shifts the cell's spectrum.

## Scope

The [script](../../../../papers/signal-2026-12-25/Inside-R131/Gate/check.py) checks rational bounds, a finite Fourier scan, the four-state example, the mass inequalities and the effect of dropping the mask. [Lean](../../../../papers/signal-2026-12-25/Inside-R131/Gate/Gate.lean) checks ten algebraic steps for the scalar gate, reflection, covariant derivative, rotation, acceptance and filter inequalities. The differential equations, factorization, physical inner product, sensitivity bounds, apparatus interpretation and statistical coverage are written arguments. This is a conditional measurement design. Finite reference accuracy, realizable coupling to the radiation clock, state preparation and independent trials remain open. Neither version certifies that an unseen line is absent.
