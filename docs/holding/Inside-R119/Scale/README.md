[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Scale/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Can an internal quantum reference tell the two scales apart?

[Classical inverse problem](../Action/README.md) · [Reconstruction and coherence checks](../../../../papers/records-2026-12-25/Inside-R119/Scale/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R119/Scale/check.txt) · [Algebra](../../../../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean)

An expanding classical solution and one twice as large can give identical field histories even with different couplings. Can a reference contained in the same constrained system detect the change? And what becomes of motion when the scale is perfectly sharp?

We obtain two conditional results. **One calibrated quantum of momentum makes the missing clock momentum visible. If that clock momentum has exactly one value, the other degrees of freedom have no changing statistics relative to this clock in the unprobed quantum model.** The second conclusion is an obstacle to inserting a perfectly sharp quantum calibration straight into a changing classical solution.

## 1. What is added

Use the homogeneous scalar clock $r$ of [the gravitating example](../Action/README.md), with fixed comoving coordinate cell of volume one. Its canonical momentum is $`p_r=V\,dr/dt=\Lambda`$ in proper time. With gravity, other matter and all other modes in the rest Hamiltonian constraint $C_{\rm rest}$, the free clock contributes $p_r^2/(2V)$. Introduce a homogeneous circular coordinate $\vartheta$ of period $2\pi$ with kinetic term $V f^2\dot\vartheta^2/2$ in that gauge. It contributes $p_\vartheta^2/(2V f^2)$. The positive constant $f$ fixes its normalization relative to the clock. Multiplying by $2V$ gives
$$
 p_r^2+p_\vartheta^2/f^2=A,\qquad A=-2V C_{\rm rest}.
$$
Both kinetic energies are included. This reduction requires a separable free clock, homogeneous truncation and an autonomous rest constraint independent of both reference coordinates.

Now assume a self-adjoint realization of $A$, periodic rotor quantization $p_\vartheta=n\hbar$, and the positive-$`p_r`$ reduced theory with the usual Schrödinger inner product on a slice of fixed $r$. Restrict to a spectral subspace $P=\sqrt A>a=\hbar/f$ and rotor states 0 and 1. Write
$$
       K_0=P,\qquad K_1=\sqrt{P^2-a^2}.
$$
Between interactions the two branches evolve by $\exp(iK_j r/\hbar)$ with the convention $p_r=-i\hbar\partial_r$. This is a **specified reduced quantization**. Use of a scalar as internal time and a square-root generator has precedents in [Ashtekar, Pawlowski and Singh](https://arxiv.org/pdf/gr-qc/0602086#page=3). Their cosmological dynamics are different. We have not constructed a full quantum gravity operator for the inhomogeneous fields or resolved its ordering and domain choices. The results apply to every such self-adjoint $P$ on the stated subspace.

The added standard is the action quantum at fixed $f$, with the rotor period and scalar normalization calibrated. The classical similarity in the other paper scales $P$ by $\gamma$ and $\eta$ by $\gamma^2$. The spectrum of $p_\vartheta$ at fixed $\hbar$ cannot be continuously rescaled while preserving a specified one-quantum change.

## 2. Two contacts, one count

Prepare the same rest state $\rho$ and an empty rotor for each trial. At $r=0$ split the rotor equally into 0 and 1. At $r=L$ undo that split. Read the rotor number or copy it to a degenerate bit. Use a unitary two-channel matching at each of those scalar readings. Equivalently, in the first-order reduced equation add localized interactions in $r$ with the specified unitary transfer matrices. Between contacts the charge is constant. At a contact $p_r$ changes to compensate the rotor contribution on each outgoing branch. The contacts preserve the value of $A$. The detector must be able to exchange rotor momentum and mix those two levels. There is no assumed exact superselection of rotor number during a contact. If that operation is forbidden the test is unavailable.

These controls are additional boundary conditions in relational time. The free second-order constraint alone does not supply them. A finite apparatus implementing them autonomously with a regular covariant action would require further work. The changing clock supplies the reference. An experiment forbidden to couple to $r$ cannot take the timing resource for free.

For the spectral probability measure $\nu$ of $P$ in the incident rest state, the chance of finding the rotor back at zero is

```math
 \begin{aligned}
 p_0(L)&=\frac{1+\mathrm{Re}\, Z(L)}2,\qquad
 Z(L)=\int e^{i L d(p)}\,d\nu(p),\\
 d(p)&=\frac{p-\sqrt{p^2-a^2}}{\hbar}
       =\frac{a^2}{\hbar(p+\sqrt{p^2-a^2})}.
 \end{aligned} \tag{1}
```

This follows by adding the two branch amplitudes before taking the trace. A fixed extra phase at the second contact can read the other quadrature. The energy cost enters under the square root. Replacing the clock by an unchanged external time parameter would lose precisely this information.

The frequency is strictly decreasing from $a/\hbar$ to zero, with inverse
$$
 \boxed{ p=\frac{a^2+(\hbar d)^2}{2\hbar d}. } \tag{2}
$$
A sharp value can be identified from the probability at $L_0=\pi\hbar/a$, since $\cos(L_0 d)$ is one-to-one on this range. A probability requires repeated preparations. For two proposed scale-related measures, with $p$ replaced throughout by $\gamma p$ for $\gamma>1$, the return probability at $L_0$ strictly increases. Thus **one setting orders these scale alternatives even for a broad incident spectrum**. It cannot identify an unrestricted distribution by itself.

With $a=\hbar=1$, take $p=5/4$ and $\gamma=4$. The two incident momenta give probabilities 0.5 and about 0.975. These are model probabilities for the added reference. Only if a classical calibration identifies that momentum with the $\Lambda$ of a particular classical solution and keeps the same field normalization could one combine it with $\eta/(F\Lambda^2)$ and $F$ to infer $\eta$. This last step is not a theorem about general quantum histories.

## 3. Exactly how many settings?

Assume the incident measure has at most $K$ distinct momenta. Put $x(p)=\cos(L_0d(p))$. Then $2p_0(jL_0)-1$ is the expectation of the degree-$`j`$ Chebyshev polynomial $T_j(x)$. These polynomials have nonzero leading coefficients. Step zero gives normalization. Thus the $2K-1$ nonzero steps up to $(2K-1)L_0$ give all moments through degree $2K-1$. The difference of two candidate laws has at most $2K$ distinct atoms, and the Vandermonde system forces every signed weight to vanish. Equations (1) and (2) then recover all momenta and their probabilities.

There is a constructive version. The $K$ by $K$ moment matrix with entries $m_{i+j}$ for $`0\le i,j<K`$ has rank equal to the actual number $k$ of atoms, by its Vandermonde factorization. Solve the leading $k$ by $k$ system for the monic degree-$`k`$ polynomial orthogonal to degrees 0 through $k-1$. It vanishes at the atoms by interpolation. Its roots and the first $k$ moments determine the weights.

The last setting is necessary in this consecutive, real-quadrature protocol. Choose $2K$ ordered distinct $x_i$ in $(-1,1)$ and signed weights $b_i=1/\prod_{j\ne i}(x_i-x_j)$. Interpolating monomials and comparing the coefficient of degree $2K-1$ gives $\sum b_i x_i^s=0$ for $s<2K-1$ and one at that degree. The alternating signs give two different $K$-atomic probability measures after normalization of the two parts. They agree through the penultimate setting. This is an exact use of polynomial interpolation. Near collisions can make numerical inversion ill-conditioned.

All nonnegative integer steps determine any probability law on the interval since polynomials uniformly approximate continuous functions there. This determines the spectral distribution. The basis inside a degeneracy and the phases of off-diagonal coherences remain inaccessible.

## 4. A sharp price for actually seeing motion

Compare two experiments with identical incident rest preparation. In an unprobed trial the empty-rotor branch has generator $P$. Let $D(T)$ be the largest possible difference in probabilities of any fixed binary effect on the rest at readings 0 and $T$. In a calibration trial measure the fringe visibility $|Z(L)|$ by varying the final phase. For a known compact spectral interval $[p_-,p_+]$ above $a$ and a nonzero $L$ small enough to avoid a full phase wrap, define
$$
 C=\sup_{p\ne q}\frac{|\sin((p-q)T/(2\hbar))|}
                         {|\sin((d(p)-d(q))L/2)|}
$$
over this interval. The diagonal limit is finite because the derivative of $d$ never vanishes on it. Then
$$
 \boxed{ D(T)^2\le C^2(1-|Z(L)|^2). } \tag{3}
$$
To prove it, purify the initial rest state, evolve its rest factor alone, and bound distinguishability by the trace distance of the two purifications. The squared distance is $`1-|\int e^{ipT/\hbar}\,d\nu|^2`$. This equals twice the expectation of $\sin^2((p-q)T/(2\hbar))$ for independent $p,q$ drawn from $\nu$. The analogous identity holds for the fringe. Compare integrands. For a pure superposition of two spectral points the first bound is equality and the ratio is precisely the displayed pair ratio. Thus no smaller constant works for the class of arbitrary spectra on the interval. For a particular system one can restrict to its spectral support.

For $`0<L\le L_0`$ and $T>0$, a convenient weaker version is
$$
 1-|Z(L)|^2\ \ge\
 \left[\frac{2L}{\pi T}
 \left(\frac{p_+}{\sqrt{p_+^2-a^2}}-1\right)\right]^2 D(T)^2 .
$$
Use $|\sin x|\le |x|$, $\sin x\ge2x/\pi$ for $0\le x\le\pi/2$ and the minimum magnitude of $d'$ on the interval. The cap is essential for a uniform estimate. Two equal-weight momenta going to infinity with separation $\pi\hbar/T$ give perfect distinguishability at $T$ but fringe visibility tending to one at fixed $L$. A spectral mixture can also lose visibility while remaining stationary. The converse implication would be false.

In particular an exactly sharp clock momentum makes the unprobed rest stationary. The phase then common to the entire state changes no probability. A changing internal history requires support across different clock momenta and some coherent relation between them. A test that infers a single perfectly sharp value while demanding measurable motion from that same isolated generator is inconsistent. A classical sharply specified trajectory and a quantum momentum eigenstate are different preparations.

## 5. Audit

The [replay](../../../../papers/records-2026-12-25/Inside-R119/Scale/check.py) uses an explicit two-channel unitary, finite mixed and pure rest states, near-degenerate and widely separated spectra, exact rational interpolation witnesses and a sharpness example. The [Lean checks](../../../../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean) cover algebraic parts. Cosmological reduction, spectral calculus, the contacts and their operational availability remain physical assumptions or written arguments. No different prediction from ordinary quantum theory with the same constraints is claimed.
