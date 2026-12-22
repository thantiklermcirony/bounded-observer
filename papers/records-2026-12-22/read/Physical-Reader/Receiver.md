[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Receiver.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Recover two earlier field averages at one small receiver

**Bounded Observer · Constructive field calculation · 21 December 2026**  
[Guide](README.md) · [Joint reading bound](Joint.md) · [Preparation cost](Packets.md) · [Calculation](../../collection/Physical-Reader/receiver.py) · [Log](../../collection/Physical-Reader/receiver.txt) · [Algebra](../../collection/Physical-Reader/Pairing.lean)

Two sets of material clocks can disagree. In the [earlier linearized model](../Quantum-Slice/Relative.md) their difference has a physical, canonically normalized massless mode. A two-window uncertainty calculation specifies what a device should read. Can a local dynamical interaction actually collect **both** readings, including the second value the field would have had if we had left it alone?

**Result.** With two extra massive fields, prescribed smooth switches and a flat background, one can reproduce both desired first moments for every input in the linear theory, exactly at finite coupling. Both pointer fields are read in a ball of one quarter the sampling radius at a later time. A small early part of the second coupling compensates the disturbance caused by the first. The two output operators commute. Their added quantum noises have the opposite commutator to the desired inputs. [The energy calculation](Packets.md) shows how to saturate the resulting variance bound, and why doing so is expensive.

This result uses an externally prescribed interaction. [Switch](Switch.md) and [the energy budget](Budget.md) identify obstructions to having the clocks themselves run it. The classification of general local measurement schemes is established research. See [precedents](Context.md).

## 1. The field and the target

Use dimensionless coordinates in units of the physical radius $R$, and $\hbar=c=1$. Multiply canonically normalized four-dimensional scalar amplitudes by $R$ in these units. Energy is in units $\hbar c/R$. Use $D=\partial_t^2-\Delta$ on flat $3+1$ spacetime. Let $\psi$ be the residual signal, with two massive probe species $\chi_i$ of dimensionless mass $m=2/3$. Use
$$
D\psi=\sum_i g_i\chi_i,\qquad (D+m^2)\chi_i=g_i\psi .
$$
The potential includes $-\psi\sum g_i\chi_i$. All products in the equations are local. Take the ordinary free incoming canonical algebra and linear propagation with these real smooth coefficients. In particular equal-time configuration operators commute. We use the algebra of smeared linear observables. Existence of a common interacting Hamiltonian on the incoming vacuum domain at each instant is not needed for that assertion.

Let $K$ consist of $|x|\le1$ in windows $[0,1/2]$ and $[1,3/2]$. Choose smooth normalized real spacetime densities $f_1,f_2$ supported in the respective windows with $\sup\sum|f_i|\le0.73$. The target readings are

```math
X_i=\int f_i\,\psi_{\rm in}\,d^4x,
```

where the subscript refers to the full **free continuation** of the incoming data. The desired final records are

```math
M_i=-B\int h(x)\chi_i(3,x)\,d^3x,\quad B=216\pi,
```

where $h$ is nonnegative, smooth, of integral one and supported in $|x|\le1/4$. Every coupling event is strictly timelike separated from every readout point. In three spatial dimensions this creates a difficulty for a massless receiver. Free massless propagation in flat space uses the cone surface. An output in this particular delayed region would receive no contribution from sources in $K$. A massive field has a tail inside the cone.

## 2. Solve backward for the switch, run the dynamics forward

Write $R_m$ for the retarded solution operator and $A_m=R_m^\top$ for its advanced transpose on real test functions, with subscript zero for the massless operator. Put $H=-B h(x)\delta(t-3)$, $v_0=A_m H$ on $K$, $u_j=A_0 f_j$ and
$$
V_{ij}=\delta_{ij}v_0+A_m(g_i u_j).
$$
A sufficient pointwise condition on the two switching functions is
$$
\boxed{V^\top g=f.} \tag{1}
$$
To check it, subtract the freely continued signal from the coupled one. Then
$$
\langle f_j,\psi-\psi_{\rm in}\rangle=\sum_i\langle g_i u_j,\chi_i\rangle.
$$
Use $\chi_i=\chi_{i,\rm in}+R_m(g_i\psi)$ in the right side and in $M_j$. The remaining signal coefficient cancels by (1). This gives the operator identity
$$
M_j=X_j+N_j,\qquad
N_j=\sum_i\langle \delta_{ij} H+g_i u_j,\chi_{i,\rm in}\rangle .
\tag{2}
$$
The calculation chooses fixed coefficients in advance with no knowledge of the initial wave. It requires no messages sent backward in time. The two probe input noises commute with the input signal. Independent preparation with centred probe means suffices for unbiased estimates.

## 3. Existence with a positive energy margin

The free massive retarded Green function at future timelike separation has tail $-m^2 J_1(z)/(4\pi z)$ with $z=m\sqrt{(\Delta t)^2-|x-y|^2}$. One can obtain it by iterating the wave equation in the mass term, or by the [retarded Green formula](https://arxiv.org/pdf/1401.5381#page=2) with the sign of $D$ used here. On this support $z\le2$, so the alternating series gives $J_1(z)/z\ge1/2-z^2/16\ge1/4$. Thus $v_0\ge Bm^2/(16\pi)=6$.

For the residual interaction over an interval of length $T=3/2$, the massless advanced sup norm is at most $T^2/2$ by spherical averaging. Iteration in $m^2$ bounds the massive norm by $(\cosh(mT)-1)/m^2<1.23$. Therefore $`\max_j\|u_j\|_\infty<0.83`$. View $V^\top=v_0 I+E$ as acting on vectors with pointwise 1-norm and use the supremum over positions and times. On the closed ball $`\|g\|\le0.133`$ we have

```math
\|E\|\le2(1.23)(0.83)\|g\|<1/2,\qquad
\|(V^\top)^{-1}\|\le 2/11 .
```

Consequently $g\mapsto(V^\top)^{-1}f$ maps the ball into itself, since $(2/11)(0.73)<0.133$. By the inverse difference identity its Lipschitz constant is at most $2(1.23)(0.83)(0.73)(2/11)^2<0.05$. This proves existence and uniqueness within this ball. The update sets $g=0$ outside the target support. The transpose equation and small numerical constants have [selected formal checks](../../collection/Physical-Reader/Pairing.lean).

For regularity use iteration starting with zero. Products with the targets extend by zero and the Green convolutions commute with derivatives on those compact sources. In a differentiated update the only term with the top derivative of the old iterate has the same contraction bound, using the undifferentiated $u_j$ and two bounded inverse factors. All other terms involve only lower derivatives of that iterate and fixed smooth data. Thus each derivative order stays bounded by induction, and differences at that order are bounded by 0.05 times the corresponding preceding difference plus a fixed multiple of lower-order differences. Summing over iterations proves convergence in every fixed smooth norm.

This bound is also strong enough for a positive instantaneous classical quadratic energy on decaying data. Indeed along rays $|\psi(r)|^2\le r^{-1}\int_r^\infty s^2|\partial_s\psi|^2 ds$. Integrate over the unit ball, then use $2ab\le a^2+b^2$. The magnitude of the mixed energy is at most $0.133/(\sqrt2 m)<0.142$ times the positive free energy. [Switch](Switch.md) gives the work estimate and the consequences for material controls. This argument says nothing about the pointwise renormalized stress of the vacuum.

## 4. The disturbance cannot simply disappear

Write $[X_1,X_2]=iC$ with $C>0$ for the stated windows. Since the two configuration readouts commute at equal times, (2) implies
$$
[N_1,N_2]=-iC .
$$
A joint reading that removed both noises would contradict this relation. On the later window $u_1=0$ and (1) forces $g_1=0$ there. Suppose $g_2=0$ throughout the early window. On its open subset where $f_1\ne0$ we must have $g_1\ne0$. The equation for $f_2$ forces $A_m(g_1 u_2)=0$ throughout this subset. Applying $D+m^2$ locally gives $g_1 u_2=0$ there. That would imply $C=\int f_1 u_2=0$ since the windows are ordered. Thus some coupling to the second probe already in the **first** window is necessary in this design. A tiny coefficient can be essential. [A second design](Write.md) improves the bound on switch strength and lowers the work required to store the results.

## 5. Numerical challenge

Let $S(z)=0$ for $z\le0$, $S(z)=1$ for $z\ge1$, and $S(z)=(1+\exp(1/z-1/(1-z)))^{-1}$ inside. Take the radial density proportional to $S(10(1-r))$, and the first time density $S(20t)S(20(1/2-t))/0.45$. Use the same density translated by one for the second. The spatial normalization volume is at least $4\pi(0.9)^3/3$. This gives the required 0.73 cap. The output $h$ is proportional to $\exp[-16r^2/(1-16r^2)]$ inside radius $1/4$ and zero outside.

[The replay](../../collection/Physical-Reader/receiver.py) propagates radial waves through $r\psi$ and $r\chi_i$ with a sine basis out to radius six, with time convolution and an endpoint correction. It iterates the inverse, then evolves a superposition of four spherical standing waves **forward** with zero classical incoming probes. The final integrals reproduce the direct free averages 0.95618147 and 0.56244360 with a same-grid discrepancy below $10^{-11}$. This checks the algebra and implementation. Shared discretization error is larger. The finest two rows give $C=0.07557951$ and $0.07557968$. The independently integrated wave packets in [Joint](Joint.md) provide an additional check. The largest early second-probe coefficient is about $9.35\times10^{-6}$ in magnitude. Using just $g=f/v_0$ leaves a maximum coefficient discrepancy near $6.6\times10^{-5}$.

The taper changes the window. These are **different** observables from the sharp ball used in the older distance estimate. In particular the finite-coupling result has been proved on flat space for an ideal free signal with the specified interactions. Extensions to an evolving quantum geometry, imperfect shape control, a dynamical supply of switching power and a complete receiving observer require further work.
