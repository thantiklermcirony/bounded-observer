# The same factor controls echo strength and quantum recoil

Daniel John Murray · Bounded Observer programme · R92 · Homogeneous-mode calculation

[Guide](../README.md) · [Signal amplitude](../Readout/README.md) · [Wave speeds](../Sound/README.md) · [Nonlinear correction](../Neighbour/README.md) · [Lean](Rotor.lean) · [Checks](check.py) · [Output](results.txt)

A classical calculation can quietly assume an infinitely precise time reference. Here we charge for making the clock phase readable. In a finite comoving region the inertia that suppresses recoil is fixed by the derivative of the very current used to infer the two wave speeds. This yields a finite-duration obstruction even if the two classical speeds are tuned very close together.

## 1 · Keep one quantum mode

Assume a fixed expanding background, fixed comoving label configuration and a comoving volume $V$ with a homogeneous phase mode. One can use the whole closed spatial slice, or an ideal isolated cell with no exchange through its boundary. Neglect the other modes and treat the geometry classically. A whole-slice measurement is not automatically available to a local observer. A real cell, its isolation and its couplings have yet to be constructed. Use ordinary canonical quantization of this reduced system, retaining a periodic phase. These are additional hypotheses.

For the [uncorrected example](../Medium/README.md) the part of the action depending on the homogeneous phase is exactly that of a rotating degree of freedom,

$$
L_0=\tfrac12 I(\dot\alpha-b)^2,\qquad
I=V a^3 K,\qquad H_0=bP+\frac{P^2}{2I},\qquad b=1/a.
$$

Here $P$ is the total charge relative to the classical zero-current solution. The time-dependent Hamiltonians commute. For other actions this is a local quadratic description when the linear term is the locked rate and the charge curvature is $1/I$. The precise treatment of the [corrected example](../Neighbour/README.md) follows below. Define

$$
\mathcal N=\frac{VWa^4}{\hbar},\qquad
\frac{Ib}{\hbar}=f\mathcal N,\qquad f=\frac{b^2 K}{W}.
$$

$\mathcal N$ is an action in quantum units. It is a resource of the specified region, not a count of particles. In our worked medium $f=1$.

Take $Z=e^{i\nu\alpha}$ with $\nu=2$ so the comparison survives the sign identification of the two-mode chart. In the sector used here $P_n=n\hbar\nu$ for $n\in\mathbb Z$, and $Z$ raises $n$ by one. Keeping a finite populated band does not turn the rotor into a finite cyclic shift. A different choice of global sector requires checking the allowed charges.

## 2 · Two ways to read the same quantity

For fixed coefficients compare the neighboring level slopes with the central tick. Using $E_n=H_0(P_n)$, the dimensionless spectral curvature is

$$
\mathcal R=\frac{E_1-2E_0+E_{-1}}{\hbar\nu^2 b}
=\frac{\hbar}{Ib}=\frac1{f\mathcal N}.
$$

The central rate $b$ in this formula is itself $(E_1-E_{-1})/(2\hbar\nu)$ in the quadratic model. This is an instantaneous comparison. Finite measurements integrate the rates. One way to read the second difference without a net charge superposition is to compare the two-copy states $(+1,-1)$ and $(0,0)$ at equal total charge. Doing so requires two identical decoupled modes and coherent preparation and readout. It does not give a free central rate reference.

In the [two-wave example](../Readout/README.md), an independent measurement on a reflected slow front with jump magnitude $J$ gives

```math
\boxed{\frac{\mathcal R_{\rm em}}{\mathcal R_{\rm rec}}
=\frac{(fWa^4)_{\rm rec}}{(fWa^4)_{\rm em}}
=\left(\frac{J_{\rm em}}{J_{\rm rec}}\right)^2.}
```

The volume cancels when the cell is unchanged. In the dust-shaped case $Wa^4=Da$, this ratio gives the metric redshift. Indeed $(E_1-E_{-1})^2/[4\hbar(E_1-2E_0+E_{-1})]=Ib^2/\hbar=VD/\hbar$ then has a constant proper-time frequency. Constructing this combination from measured rates differs from deriving an actual atomic transition at that frequency. In the radiation-shaped case $Wa^4$ stays constant. Both readings again miss the expansion.

## 3 · A finite resource prevents a perfectly steady reading

In one preparation with no intervening reset let $\epsilon$ bound the circular variance $1-|\langle Z(t)\rangle|^2$ at the times of interest. This measures availability of a sharply localized phase. It does not model the disturbance of repeated measurements. A phase comparison requires a reference and cannot be replaced by asserting an absolute phase in a state of fixed total charge.

Relative to the starting time, the quadratic evolution makes the two Heisenberg shifts obey

$$
Z(t)Z(0)=e^{i\Gamma}Z(0)Z(t),\qquad
\Gamma=\nu^2\hbar\int\frac{dt}{I}=\nu^2\int\frac{d\eta}{f\mathcal N}.
$$

This follows by applying the two products to $|n\rangle$. Their added phase difference is the integrated second difference of the energies divided by $\hbar$. For unitaries $U,V$, Cauchy–Schwarz gives $|\langle UV\rangle-\langle U\rangle\langle V\rangle|\le\sqrt{(1-|\langle U\rangle|^2)(1-|\langle V\rangle|^2)}$, and likewise with reversed order. Apply the triangle inequality to the two products. For related unitary uncertainty relations see [Massar and Spindel](https://arxiv.org/abs/0710.0723). Here the resulting constraint is

$$
|\sin(\Gamma/2)|(1-\epsilon)\le\epsilon .
$$

Isolated readings can alias after whole turns. Requiring the same quality **throughout the interval**, with $0<\epsilon<1/2$, gives the stronger monotone bound $\Gamma\le2\arcsin[\epsilon/(1-\epsilon)]$ by continuity from zero.

Combine this with the [wave inequality](../Sound/README.md) for any locked medium in this exact quadratic homogeneous class. Assume the fastest longitudinal mode has speed one, the slower speed is always at least $v_0>1/3$ and $`\mathcal N\le N_*`$. Then

```math
\boxed{
\Delta\eta\le
\frac{2N_*}{\nu^2}
\left(\frac{1-v_0}{v_0-1/3}\right)^2
\arcsin\frac{\epsilon}{1-\epsilon}.
}
```

At fixed resources and precision, forcing both material speeds toward light speed shortens the allowed interval. This couples a quantum limitation to a classical signal test. The bound is necessary. It makes no sufficiency claim and it is specific to this class of clocks.

There is also a cost for a single sharp reading. From $[P,Z]=\hbar\nu Z$ and Cauchy–Schwarz on both centered products,

```math
\mathrm{Var}\,P\ge\frac{\hbar^2\nu^2(1-\epsilon)}{4\epsilon}.
```

At zero mean charge in the quadratic theory the extra mean energy density divided by $W$ is at least $\nu^2(1-\epsilon)/(8\epsilon f\mathcal N^2)$. The calculation with prescribed geometry is inconsistent as an exact backreacting cosmology if the extra stress is ignored. Small corrections must be checked at the proposed resolution.

## 4 · The correction to the action matters even here

The simple quadratic action has faster-than-light neighbors. The [local repair](../Neighbour/README.md) changes the homogeneous Hamiltonian. At a fixed epoch put $x=\dot\alpha/b-1$ and write the phase Lagrangian as $`V a^3 W\,l(x)`$ with

$$
l(x)=x^2/2+c x^3+x^4,\qquad
c=(5+3\zeta)/16,\qquad \zeta=4F b^4/(3W)\in[0,1].
$$

The Hamiltonian is $`bP+V a^3 W\,l^*(p)`$ where $p=P/(Ib)$ and $`l^*`$ denotes the Legendre transform. Here $f=1$. The function is strictly convex since $l''=1+6cx+12x^2\ge13/16$. Thus $|x|\le16|p|/13$. If $|p|\le p_0$ over all levels used, **including the next two levels** and throughout the evolution, set

$$
X=16p_0/13,\qquad \delta=\frac{16}{13}(3X+12X^2).
$$

The inverse curvature $`(l^*)''=1/l''`$ differs from one by at most $\delta$. The adjacent second difference divided by the squared step is a triangular average of that derivative. Therefore the spectral curvature in §2 has at most this relative error if normalized by the actual background $b$. The antisymmetric gap used there to estimate $b$ may also be biased in this asymmetric spectrum. The simple quadratic formula for a constant frequency is not exact after the correction.

On an initial charge band $`|n|\le n_*`$ one may take $`p_0=\nu(n_*+2)/\min\mathcal N`$. The norm of the two-shift commutation error on this band is at most $\delta\Gamma$, by integrating the change in each adjacent second difference and using the chord bound. It follows that

$$
2|\sin(\Gamma/2)|(1-\epsilon)\le2\epsilon+\delta\Gamma .
$$

With $\nu=2$, $\mathcal N\ge20000$, $`n_*=48`$ we get $\delta<0.024$. For a 1% circular variance target this excludes reaching $\Gamma=0.024$ while maintaining quality, even with that correction. Whether the full classical speed condition also holds over the populated band depends on the unquantified radius in the neighborhood proof.

[The replay](check.py) also tests a finite example. Take a momentum Gaussian truncated to 97 levels, with variance parameter $1/0.018$, prephased to focus at the midpoint. At 501 samples across a recoil phase span 0.018 the circular variance stays below 0.009 in the quadratic spectrum and in two constant-coefficient repaired spectra. These are spectral illustrations, not full self-consistent cosmological histories or continuous-time certificates. The [Lean checks](Rotor.lean) cover the triangle inequality with commutation error, the visibility product, energy-bound algebra, convexity estimate and quadratic spectral ratio. Quantization, Cauchy–Schwarz for operators, the integral bounds and the physical validity of the isolated mode are separate inputs.
