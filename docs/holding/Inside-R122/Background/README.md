[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Background/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How could an observer read a bend in time?

**Daniel John Murray · Bounded Observer R122 · 25 December 2026 · Research draft**

[Light and matter theorem](Matter.md) · [Calculations](../../../../papers/records-2026-12-25/Inside-R122/Background/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R122/Background/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R122/Background/Background.lean) · [Dependency report](../../../../papers/records-2026-12-25/Inside-R122/Background/Background-log.txt)

If a clock has three equally spaced energy levels, changing the time coordinate can hide one drifting frequency. The difference between its two adjacent frequencies survives a shared change of dial. R121 used this difference to test whether one time law could work for all the levels. A physical question remained. **What reference can read the phase without quietly supplying another clock?**

The most obvious experiment fails. Compare a pair of clocks on branches $(0,2)$ and $(1,1)$. In one common gravitational constraint the total rest energy is the same. Taking the root of the total gives exactly zero phase difference. Adding up phases computed in two separate universes would produce the wrong prediction for this apparatus.

This note gives an explicit alternative using three contributions to the gravitational constraint. They begin at equal total energy, accumulate unequal phases and recover equality at a second volume. The largest available phase at fixed initial energy falls as the fifth power of the scale-factor interval in a short experiment. The ideal preparation and test can therefore conserve instantaneous total energy at both ends. In the example, a calibrated projection passes with probability one for the root law and below 0.501 for **any** phase affine in the branch label. The difference distinguishes two mathematical models under the specified controls. It supplies no laboratory confirmation of the root law.

The [companion calculation](Matter.md) shows which assumptions on the actual matter relate clock phases to the range of a light signal. A finite horizon forces finite accumulated phase error under the null energy condition in three spatial dimensions. The converse fails even with a positive convex canonical scalar potential and gravitating dust and radiation.

## 1. The conservation obstruction

Use the flat homogeneous Einstein constraint in units $\hbar=c_{\rm light}=1$. Pick a unit coordinate cell, $V=a^3$, $u=\log V$, $C=\sqrt{2/(3\kappa)}$. After multiplying the lapse constraint by $2V$ the flat gravitational term is $-p_u^2/C^2$ and matter contributes $2\rho V^2$. Use the expanding branch and quantize the reduced generator. Assume the finite branch labels used below remain coherent, all energy terms are diagonal in a fixed basis and there are no additional geometric phases.

For common background term $D(u)^2$ and two independently conserved components, the squared root argument in branch $j$ is

```math
 X_j^2=D^2+A_j f(u)+B_j g(u),\qquad
 \Psi_j(u)=\Psi_j(0)\exp\left[-iC\int_0^u X_j(v)\,dv\right].
```

Here $f,g$ are positive with different endpoint ratios. Assume the initial density matrix commutes with $X(0)$ and the entire terminal measurement effect commutes with $X(u_f)$. Include the reference and its charge in this accounting. There are no intermediate interactions.

A term sensitive to a relative phase between $j$ and $k$ needs both an initial coherence and a terminal effect joining those branches. Thus $X_j=X_k$ at both endpoints. Subtract the two squared values and divide by $f$ at each endpoint. Two equations at distinct values of $g/f$ force $A_j=A_k$ and $B_j=B_k$. The phases are identical throughout. This includes the one-component case. The argument uses only the support of the density and effect, so degeneracies of arbitrary size are harmless. Supplying an independent phase reference, extra pulses or components outside this span changes the hypothesis.

## 2. An exactly soluble escape

Conservation $`d(\rho V)=-P\,dV`$ gives the following coefficients for separately conserved, constant-pressure-ratio components.

| Component | Pressure ratio | Term in $2\rho V^2$ |
|---|---:|---:|
| Free homogeneous scalar momentum | $1$ | $A$ |
| Isotropic massless radiation | $1/3$ | $B a^2$ |
| Rest energy | $0$ | $2M a^3$ |
| Vacuum energy | $-1$ | $Q^2 a^6$ |

The classical constraint can also be written with conserved momenta $P_i$ and matter Hamiltonian $\sum_i P_i V^{-w_i}$, where $w_i$ are these ratios. Hamilton's equations give $\dot P_i=0$, and $-\partial_V(P_iV^{-w_i})=w_i\rho_i$ at fixed momentum. Quantization with the corresponding commuting positive spectral labels is one homogeneous model. Use discrete spectra containing the chosen levels, or idealized conserved labels in a finite effective Hilbert space. The stress scaling alone does not establish the ability to make coherent superpositions of different fluid contents.

Use one vacuum contribution common to all three branches. For endpoint scale factors $1,t$ with $t>1$, let consecutive branches differ by a multiple of
$$
 q_t(a)=t^2-(t^2+t+1)a^2+(t+1)a^3
       =(a-1)(a-t)((t+1)a+t).
$$
The change is zero at both endpoints and strictly negative in between. The radiation term decreases with the branch label, so give the first branch enough radiation for all the coefficients to stay nonnegative. This proves that three distinct redshifts suffice in the same commuting class where two fail. The common background need not differ between branches.

For a numerical example put $C=1$, $t=2$, $N=602$, $j=0,1,2$ and
$$
 X_j(a)=N\sqrt{E_j(a)},\qquad
 E_j(a)=a^6+8j+(28-14j)a^2+6j a^3 .
$$
All material coefficients are nonnegative. Their ordinary physical energies at fixed volume are $X_j^2/(2V)$. The endpoint values are $E_j(1)=29$ and $E_j(2)=176$ independently of $j$. The pressure histories do differ. The components and their gravitational load are accounted for on each branch. $N$ scales the energies as $N^2$ and was selected to bring one phase close to $\pi$.

Let $`\phi_j=3N\int_1^2\sqrt{E_j(a)}\,da/a`$. The invariant combination $\Omega=2\phi_1-\phi_0-\phi_2$ obeys

```math
 \Omega=6N\int_1^2
 \frac{(8-14a^2+6a^3)^2\,da}
 {a(\sqrt{E_0}+\sqrt{E_1})(\sqrt{E_1}+\sqrt{E_2})(\sqrt{E_0}+\sqrt{E_2})}.
```

Rationalize each gap twice, using the equal spacing of the squared arguments. The integrand is positive in the interior. In particular common scalar and linear phase corrections cannot eliminate the sign of the accumulated bend.

## 3. One observable and its null model

Prepare $(1,\sqrt2,1)/2$ in the three-branch space at $a=1$. At $a=2$ project onto the vector predicted by the root evolution. Both operations are within a degenerate total-energy space at their own endpoint. A degenerate pointer can record the projection by a controlled flip there. Assume the required rotations of that space are available with known phases. This is a finite-setting idealization. It requires more control than a population read of each fluid alone.

The exact law passes with probability one. Compare any evolution with a phase affine in $j$, including any scalar shift and any common retiming of a generator linear in these matter labels. After removing a constant and a linear phase the root target is $(1,\sqrt2,e^{i\Omega})/2$. The affine candidate has form $(1,\sqrt2e^{i\theta},e^{2i\theta})/2$. The pass probability is
$$
 \left|\frac{1+2e^{i\theta}+e^{2i\theta-i\Omega}}{4}\right|^2
 =\frac{1+y^2+2y\cos(\Omega/2)}4,\qquad y=\cos(\theta-\Omega/2).
$$
The maximum occurs at an endpoint of $[-1,1]$ and equals $(1+|\cos(\Omega/2)|)/2$. A random mixture of such phase laws obeys the same bound. The comparison includes a common prescribed background time and additive proper matter energies. An extra nonlinear phase, an unaccounted reference, dissipation, or a control depending on the true phase can invalidate the test.

The [integer certificate](../../../../papers/records-2026-12-25/Inside-R122/Background/check.py) divides $[1,2]$ into 16,384 cells. On each, bound the numerator using separate endpoint ranges of $2(a-1)(2-a)(3a+2)$. Every $E_j$ is increasing. Enclose the three radicals by integer square roots after multiplying each $E_j$ by the sixth power of the grid denominator. Enclose each cell integral outward on a $10^{-15}$ grid before multiplying by $N$. Alternating arctangent sums bound $\pi$. The result is
$$
 3.139381062792114\le\Omega\le3.14221870753609,\qquad
 \max P_{\rm affine}<0.501.
$$
Midpoint quadrature independently gives $3.14079959$ radians. The affine probability that 20 independent preparations all pass is below $10^{-6}$. The ideal root probability for the same event is one. More generally, if the trace distance of the actual output from its model is at most $\epsilon$ and the effect differs in operator norm by at most $\delta$, single-run probabilities move by at most $\epsilon+\delta$. The two predictions remain separated when this combined bound on each side is below 0.249. This sensitivity statement presumes an external error estimate.

## 4. A sharp speed cost

The finite test has a price even before a measurement gate is built. Suppose the three nonnegative stress coefficients $A_j,B_j,2M_j$ vary affinely with $j$, the squared root arguments agree at $a=1,t$, and the remaining common background is nonnegative and nondecreasing in its **squared root contribution**. The latter follows for a separately conserved background with $w\le1$. Set $S=X_j(1)>0$. Then
$$
 \boxed{0\le\Omega\le C S (t-1)^5/160.}
$$
This fifth power is significant for a short experiment. Halving the available scale-factor interval raises the lower bound on initial physical energy for a specified bend by a factor of 1,024. Indeed that energy is $S^2/2$ in the unit initial cell.

**Proof.** The adjacent difference of squared root arguments must be $k q_t(a)$ for some real $k$. This follows from the two endpoint equations on three coefficients. Relabel $j\mapsto2-j$ if necessary so $k\ge0$. Nonnegative final-branch radiation forces $B_0\ge2k(t^2+t+1)$, hence $k\le S^2/(2(t^2+t+1))$. Every $X_j(a)\ge S$. The rationalized bend is

```math
 \Omega=6 C\int_1^t
 \frac{k^2 q_t(a)^2}{a(X_0+X_1)(X_1+X_2)(X_0+X_2)}\, da.
```

The ratio $((t+1)a+t)^2/a$ increases for $a\ge1$ by differentiation and reaches $t(t+2)^2\le(t^2+t+1)^2$. The difference is $(t-1)(t^3+2t^2+t-1)$. Insert these bounds and $`\int_1^t(a-1)^2(t-a)^2\,da=(t-1)^5/30`$ to obtain the claim.

The coefficient is optimal in the short-interval limit. Drop the common background and choose
$$
 A_j=jk t^2,\qquad B_j=(2-j)k(t^2+t+1),\qquad 2M_j=jk(t+1),
 \qquad k=\frac{S^2}{2(t^2+t+1)}.
$$
Then $X_j/S\to1$ uniformly on $[1,t]$ as $t\downarrow1$, and the normalized ratio involving $a,t$ above tends uniformly to one. Thus $\Omega/(C S(t-1)^5)\to1/160$. This is an energy bound for this particular redshift family and endpoint policy. It imposes no universal clock speed limit on other interactions.

## 5. Which problem has been solved?

There is a physical difference between resolving the two adjacent clock gaps mathematically and measuring their relative phase with an energy-conserving device. Equal endpoint energies make the second possible in the finite model above. There is still a real cost. The coherent superposition links three different compositions of the cell. The endpoint controls are stipulated. Their duration, synchronization from within the world, localization, the erasure of which-branch records and possible additional superselection rules have not been derived. A closed apparatus with extra constraints could lose the advantage. Twenty repetitions mean independent preparations. Twenty clocks inside one common root need a separate calculation.

The finite test measures the nonlinearity of a particular reduced gravitational evolution. It does not require deciding whether a future event horizon exists. The asymptotic [light and matter theorem](Matter.md) asks a different question about the residual phase of a rest clock in a specified background. Radiation compensation changes that clock, so the finite experiment does not directly measure the asymptotic integral.

Run **python -B check.py** with Python 3.12 for the integer certificate, independent phase calculation, short-interval scaling, causal histories and scalar trajectories. Run **lean -j4 -DwarningAsError=true Background.lean** with the project's Lean 4.37.0-rc2 and mathlib environment. The 19 Lean statements check endpoint algebra, elementary inequalities and selected identities. The continuous-time analysis, physical assumptions and integrals remain written mathematics. No measurement or priority claim is made.
