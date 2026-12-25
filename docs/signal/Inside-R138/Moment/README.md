[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Moment/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Does knowing where energy moves determine how it gravitates?

**Daniel John Murray · Bounded Observer R138 · First moments, boosts and local sources**

[Offline calculation](../../../../papers/signal-2026-12-25/Inside-R138/Moment/check.py) · [Exact checks](../../../../papers/signal-2026-12-25/Inside-R138/Moment/check.txt)

Three experiments measure different things. Track a packet far from a collision. Follow its energy centre throughout the collision. Then compare the phases accumulated by two packets in a nonuniform external field. The first experiment can miss a transient current. Even exact agreement in the first two can leave a measurable difference in the third, given a specified coupling.

The first result below identifies the missing current condition. The second classifies the remaining freedom on a line. The last gives a sharp resolution threshold in one classical field model. No gravitational dynamics is assumed to follow from the reaction table.

## 1. From a first moment to a boost

Work on an open line in units $c=\hbar=1$. Assume that $H$ and $P$ actually generate physical time and space translations, $[H,P]=0$, and

```math
H=\int e\,dx,\qquad \partial_t e+\partial_x j=0,\qquad
K=\int x e\,dx,\qquad J=\int j\,dx .
```

Use localized states and compare matrix elements on a common invariant domain where all moments, derivatives and boundary limits exist. There is no external driving. Translation covariance $e^{iaP}e(x)e^{-iaP}=e(x-a)$ and integration by parts give

$$
[K,P]=iH,\qquad [K,H]=iJ,\qquad \dot K=J .
$$

Thus **$J=P$ as an operator on the tested sector** supplies the missing boost bracket. Then $K(t)-tP$ is conserved. These are Lie algebra relations. Finite unitary boosts require appropriate domains and self-adjoint generators.

For freely separated packets the candidate current is $\sum_s E_s v_s$. Its conservation on asymptotic reaction channels need not give an instantaneous operator identity. One sufficient extra condition is that $J$ itself is conserved and every incoming packet superposition in a dense core has $\langle J-P\rangle\to0$ in the remote past. Each expectation is then zero at all times. Polarization gives the off-diagonal elements. Unseen bound sectors or testing only incoherent particle counts can defeat this argument.

### A local change that spoils the inference

Replace $e,j$ by $e+\partial_x B,j-\partial_t B$. The total energy and local continuity equation are unchanged. With $`D=\int B\,dx`$,

$$
K'=K-D,\qquad J'=J-\dot D .
$$

If $\langle D(t)\rangle=o(|t|)$ the long-time mean currents agree. If both currents are conserved this also forces their equality on the tested states. A related total-derivative ambiguity occurs in [Ercole and colleagues' treatment of thermal transport](https://arxiv.org/abs/1601.00158).

Here is a stronger failure, even with asymptotic agreement at both ends. Take two free real scalar fields with masses $`0<m_1<m_2`$, symmetric canonical stress, and $`B=b:\!\phi_1\phi_2\!:`$ for real $b$. Use one-particle wave functions $(f,if)/\sqrt2$ with smooth normalized $f$ supported on a compact interval of strictly positive momenta. With $\omega_s=\sqrt{p^2+m_s^2}$ and plane-wave factors $1/\sqrt{4\pi\omega_s}$, the spatial integral pairs equal momenta. Its species-changing matrix element is $b/(2\sqrt{\omega_1\omega_2})$. Hence

```math
\langle D(t)\rangle=b\int |f(p)|^2
\frac{\sin[(\omega_2-\omega_1)t]}{2\sqrt{\omega_1\omega_2}}\,dp .
```

Both this function and its derivative vanish at large positive and negative times by integration by parts since the phase derivative in $p$ never vanishes on the support. At zero time the derivative is strictly positive for $b>0$. Free dispersion, scattering and the distant currents agree exactly, while $[K',H]\ne iP$. The modified pair is a conserved energy density and flux. It fails the additional requirement of a symmetric stress with the same total momentum. A coherent input reveals the discrepancy that diagonal particle readings miss.

## 2. Exactly what remains after the boost test

Now compare two **symmetric** conserved stresses on a line, writing their differences as $\delta e,\delta j,\delta s$ for energy, momentum density and spatial stress. Both have the same $H,P$. Work first with smooth spatially compact profiles on each time slice, uniformly localized on finite time intervals.

Put $`U^0=\int_{-\infty}^x\delta e(t,y)\,dy`$ and $`U^1=\int_{-\infty}^x\delta j(t,y)\,dy`$. These are compactly supported. Conservation gives

```math
\delta e=\partial_x U^0,\quad
\delta j=\partial_x U^1=-\partial_t U^0,\quad
\delta s=-\partial_t U^1,\quad
\delta K=-\int U^0\,dx .
```

So the remaining boost shift is a conserved charge. Conversely every such conserved current gives a symmetric conserved difference by this recipe. For a local example take $`U^\mu=b\,j_Q^\mu`$ from an internal conserved current. It shifts $K$ by $-bQ$ without changing either boost bracket. For a scalar charge and a prescribed parity that reverses $K$ this particular shift is excluded. A boost phase proportional to total $Q$ cancels between branches with the same charge. Scattering restricted to such a sector cannot calibrate it.

**Fix the boost itself**, including its origin. Now $\delta K=0$ and there is a unique spatially compact function

```math
F(t,x)=\int_{-\infty}^x (x-y)\delta e(t,y)\,dy
```

with
$$
\boxed{\delta e=\partial_x^2 F,\qquad
\delta j=-\partial_t\partial_x F,\qquad
\delta s=\partial_t^2 F.}
$$

The two matching moments make $F$ vanish also to the right of the support. Conservation supplies the other entries because the constants of integration vanish at the left boundary. Two primitives could differ only by an affine function of $x$, excluded by compactness. The converse follows by differentiation. This classifies profiles or individual matrix elements. A primitive reconstructed by integration need not be a local field operator. Local choices exist, including $F=\xi\phi^2$.

## 3. Where a difference could appear

With signature $(-,+)$ the boxed change is $\delta T^{\mu\nu}=(\partial^\mu\partial^\nu-\eta^{\mu\nu}\Box)F$. **Assume** a weak external metric perturbation $h_{\mu\nu}$ couples through $`\frac12\int h_{\mu\nu}T^{\mu\nu}\,dt\,dx`$. Two integrations by parts, with endpoint terms controlled, give

```math
\delta S=\tfrac12\int F\big(\partial^\mu\partial^\nu h_{\mu\nu}
-\Box h^\mu{}_\mu\big)\,dt\,dx
=\tfrac12\int F R^{(1)}\,dt\,dx .
```

For $h_{00}=-2f$ alone, the energy difference is $`\int f''F\,dx`$. Constant and linear probes are blind. A quadratic probe tests the area under $F$. With coherent paths and a common phase reference the **difference between arms** of the integrated action shift enters the relative phase to first order. Equal arm responses cancel. This distinguishes different stipulated couplings with all apparatus terms held fixed. Changing notation for a source while transforming its coupling consistently cannot by itself change a phase.

In higher dimensions this scalar improvement remains an example. Its linear response vanishes where the linearized Ricci scalar vanishes, even if tidal curvature is present. The one-dimensional classification does not exhaust higher-dimensional stresses. For an explicit field-theory treatment of improvement terms and gravitational form factors see [Hudson and Schweitzer, Sections II–III](https://arxiv.org/abs/1712.05316).

**A finite test.** On $N$ equally spaced sites of unit spacing, a profile difference with zero sum and first moment has exactly $N-2$ free entries. It is the second difference of a unique profile $F$ with zero endpoints and zero exterior. The $N-2$ probes $f_j(i)=\max(i-j,0)$ at interior $j$ read $F_j$ individually by summation by parts. Fewer independent scalar linear readings cannot determine an unrestricted difference. As an example four units at the origin and two units at each of $-2,+2$ have the same first moments. They differ by eight units against $f=x^2/2$. These are model probes, with no claim that arbitrary metric profiles can be generated in a lab.

## 4. Does the resolution of a detector select a unique density?

For a classical free scalar of mass $m$ in flat space with the usual spatial metric, consider just the family

$$
e_\xi=\tfrac12(\dot\phi^2+|\nabla\phi|^2+m^2\phi^2)
+\xi\nabla^2(\phi^2).
$$

The sign convention here defines $\xi$. These candidates agree on all total charges and first moments for decaying fields. Suppose one additionally requires **nonnegative energy in a Gaussian spatial window for every classical preparation**. Write $w=\exp(-x^\top A x/2)$ with symmetric $A>0$ and $`\mu=m/\sqrt{\mathrm{tr}\, A}`$. In one dimension $\mu=m\sigma$ for width $\sigma$.

The sharp allowed interval is

$$
\boxed{
\frac{\max(0,1/2-\mu)^2-1/4}{2}\le\xi\le
\frac{(1/2+\mu)^2-1/4}{2}.}
$$

To prove it put $`\psi=\sqrt w\,\phi`$. Moving the Laplacian onto $w$ gives the coefficient $1/4+2\xi$ of $|Ax|^2\psi^2$ in twice the smeared energy. If negative, translate a compact $\psi$ arbitrarily far from the window centre to violate positivity. Otherwise write $r=\sqrt{1/4+2\xi}$. Completing the square yields

```math
2\int w e_\xi\,dx=\int w\dot\phi^2\,dx+
\int |\nabla\psi+rAx\psi|^2\,dx+
\big[m^2-(r-1/2)^2\mathrm{tr}\, A\big]\int \psi^2\,dx .
```

For $r>0$ use smooth compact cutoffs of $\psi=\exp(-r x^\top A x/2)$ with $\dot\phi=0$ to make the square arbitrarily small relative to the norm. For $r=0$ use a widening bump. Every cutoff gives admissible smooth finite-energy data. Thus the last coefficient must be nonnegative, proving necessity and sufficiency.

For $m=1/4$, a one-dimensional window of width 1 allows $-3/32\le\xi\le5/32$. Halving the width reduces the interval to $[-7/128,9/128]$. At $\xi=5/32$ the narrower detector admits a negative reading. The exact witness uses $\phi=\exp[-x^2/(8\sigma^2)]$, $\dot\phi=0$ and gives $2\int w e_\xi/\int w\phi^2=-3/16$ at $\sigma=1/2$.

Within this family, arbitrarily fine positivity or a massless classical field selects $\xi=0$. Positivity of the **total** Hamiltonian alone imposes no such constraint. The window assumption is stronger and cannot simply be carried into quantum theory. Compare [Fewster and Osterbrink on classical averaged energies](https://arxiv.org/abs/gr-qc/0606009) and [Ford, Helfer and Roman's quantum counterexample for spatial averages](https://arxiv.org/abs/gr-qc/0208045).

Run **python check.py** with Python 3. The program verifies rational examples, discrete reconstruction and the Gaussian identity on trial fields. The continuum proofs are given above. These are proposed tests, with no claim of experimental confirmation or priority.
