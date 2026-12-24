[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Recoil/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A moving quantum receiver and the sign of its recoil

**Daniel John Murray · Bounded Observer R123 · Research draft · 25 December 2026**

[Operator estimates](Estimates.md) · [Local support and gravity](Stress.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R123/Recoil/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R123/Recoil/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean) · [Theorem dependencies](../../../../papers/records-2026-12-25/Inside-R123/Recoil/Recoil-log.txt)

A pulse passes through a transparent receiver. It loses no energy but emerges late. Where did the missing travel distance go?

The simplest moving version of the R122 quantum station gets the right bit and pushes the receiver the wrong way. Translation symmetry and conservation of total momentum alone do not catch this mistake. Requiring the center of energy to move correctly reveals an extra momentum term. With that term the register still works, the receiver moves forward, and the leading reaction can be supported by an elastic body with subluminal sound speed.

This is a quantum calculation for a moving center of mass on a line. A separate leading-order calculation uses its fixed-center stress to drive a classical support and linearized gravity. The match between them is the first moment of the support energy. There is no claim here of a complete, Lorentz-invariant finite-mass field theory or of a measured effect.

## 1. What the apparatus predicts

Take $\hbar=c=1$. A signal is a pair of chiral fermion excitations, sent either through a potentially delayed rail or through an identical free bypass. A third, empty rail keeps the two control settings symmetric in the vacuum. The two messages have identical free energy distributions. An internal qubit starts blank in $(|0\rangle+|1\rangle)/\sqrt2$. At control value zero it delays the first rail. At one it delays the empty rail. The signal in the bypass is always free. The delay is $\delta=\pi/(2k)$ for carrier wave number $k$.

For unit source width, unit station width, a freely moving support of mass $10^8$ with a unit-width center wave packet, and $k=512$, we find the following bounds.

| Quantity | Prediction |
|---|---:|
| Initial mean energy above support rest mass | below 1024.026 |
| Trace distance between the two register states before time 2 | below 0.0000104 |
| Wrong sign probability for either message at any one time from 5 through 6 | below 0.000241 |
| Mass times the difference between mean support displacements, same read interval | greater than 1.46 |
| Heavy-support limit of that last quantity | $E\delta/2$, approximately 1.571 |

$E$ is the free pulse energy. Displacement is positive along the transmitted beam. The state of motion alone need not resolve the messages in a single trial. The difference in the means is tiny compared with the width of the initial packet. The readout uses the qubit. The front bound for a finite mass is approximate. The relativistic square-root kinetic energy does not imply exact compact propagation of a positive-energy center wave function.

## 2. The stationary problem with all vacuum terms included

Use three independent rails of two complex right-moving fermions each. The one-particle operator is $p=-i\partial_x$. Fill negative momenta and use the normal-ordered energy $H_0$ with vacuum $\Omega$. Both particles and holes travel right with energy $|p|$. Write $T(f)$ for the sum over the two species on a selected rail of the normal-ordered lift of $h_f=(fp+pf)/2$. Thus $T(1)$ is the free energy of that rail. $T(x)$ below denotes its density instead of a smeared operator. On the other rails keep the free energies.

For a station starting at $a$, let
$$
 G(x)=x-\delta b((x-a)/w),\qquad
 b'=\tfrac23(1-\cos 2\pi u)^2\mathbf1_{[0,1]}(u),
 \qquad b(-\infty)=0 .
$$
Its speed is $v(G(x))=G'(x)$ with $m=1-8\delta/(3w)>0$. Thus the speed is one outside $[a,a+w-\delta]$. The map on test functions is $U_G f(G(x))=f(x)/\sqrt{G'(x)}$. Denote its Fock implementer by $W$ and use the branch Hamiltonian

```math
 H_v=W H_0W^\dagger
 =H_0+T(v-1)+\frac C2\int\frac{v'^2}{v}\,dx,\qquad C=\frac{2}{24\pi}.
```

This is positive and implements $F_t=G\circ(x\mapsto x+t)\circ G^{-1}$. A vacuum energy subtraction depending on the material position would itself be a force. Here translation of the complete station changes none of the scalar terms. Every branch has exactly the same speed profile on one rail. [The estimates](Estimates.md) give the implementability, transformation convention and energy-domain checks. For related stress transformations see [Fewster and Hollands](https://arxiv.org/abs/math-ph/0412028).

The pulse on either input rail is $A\Omega$ with $A=C_1(f)C_2(f)$, $C_i(f)=a_i^\dagger(f)+a_i(f)$ and

```math
 f(x)=e^{ikx}\sqrt{8/(3\ell)}\,\sin^2(\pi(x+\ell)/\ell)\mathbf1_{[-\ell,0]}(x).
```

This is an even local unitary using one excitation per species. Only fermion parity is required. A separate exact particle-number rule would require a different preparation. Put $s=2\pi/(\sqrt3\ell)$. One excitation has the $|p|$ distribution of $f$, with $`\|(p-k)f\|=s`$. Consequently $2k\le E\le2\sqrt{k^2+s^2}$ and $`\|(H_0-2k)A\Omega\|\le2s`$.

The station displacement variable $X$ is centered on zero. Its initial normalized wave $g$ is the same sine-squared envelope on $[-L/2,L/2]$ with no carrier. The station starts at $a+X$ with $a>L/2$. At fixed $X$ the initial encoding is disjoint from the station. Before $t=a-L/2$ even the fastest edge cannot reach it. Conjugating the encoding by the dynamics at these times gives the same freely translated local unitary in both branches. The qubit marginal therefore has no dependence on the message, even though the vacuum is evolving.

For $t\ge a+L/2+w+\ell$ the entire encoded operator has passed through. It now acts on the evolved vacuum as an exactly translated local unitary. The translation has lost $\delta$ on the delayed branch. On replacing the evolved vacuum by $\Omega$, the norm error in either branch is at most $4(\delta/w)C_m$ where
$$
 C_m^2=\sqrt{(35/18)(40/9)}/(24m^3).
$$
For the first rail compare the two outgoing pulses to a common one translated by $t-\delta/2$. Removing the two opposite carrier phases costs at most $\delta s$ in norm. The relative phase is $2k\delta=\pi$. For the bypass the relative phase is zero. Thus ideal register targets are the two opposite Pauli $X$ eigenstates, with squared error probability bounded by the square of

```math
 b_* = 4(\delta/w) C_m+\delta s.
```

The same estimate holds in direct integral over the initial support positions, with the mass frozen but the full field retained.

## 3. Two translation-invariant moving bodies

Let $P=-i\partial_X$ and write $H_v(X)$ for the translated station. Total momentum is $Q=P+H_0$, since the chiral free momentum equals the free energy. Define the stationary integrated energy current

```math
 J(X)=H_0+T(v_X^2-1)+\tfrac{3C}{2}\int v'^2\,dx,\qquad v_X(x)=v(x-X).
```

The scalar term comes from the local stress law in [the pressure calculation](Stress.md). For $M>0$ use
$$
 K_M(q)=\sqrt{M^2+q^2}-M,\qquad
 H_M=M+H_v(X)+K_M(\mathcal D).
$$
Compare two choices.

* The direct kinetic choice $\mathcal D=P$ conserves $Q$.
* The current-corrected choice $\mathcal D=Q-J(X)$ also conserves $Q$. Its extra term is localized at the station, with the same scalar subtraction for either setting.

In the frame defined by multiplication by $e^{-iXH_0}$, conjugating the laboratory operators by the inverse of that unitary sends $Q$ to $P$, $H_v(X)$ to $H_v(0)$ and $J(X)$ to $J(0)$. The corrected $\mathcal D$ becomes $P-J(0)$, a difference of strongly commuting operators. $J(0)$ is self-adjoint by the same change of variables as for $H_v$ using speed $v^2$ and the indicated choice of scalar. For direct kinetics use $P-H_0$ in that frame. The Hamiltonian is the positive form sum, densely defined on smooth compact support wave packets times finite field test vectors in this frame. The form is closed by the sum of positive closed forms on their intersection. The fiber variable is the conserved total momentum. Differentiating its kinetic multiplier in the fiber gives $\dot X=\mathcal D/\sqrt{M^2+\mathcal D^2}$. Equivalently take bounded difference quotients of the translated form and use Duhamel. This step uses the bounded first derivative of $K_M$.

The direct choice would be suitable for testing momentum conservation alone. The corrected choice imposes a further criterion. If the leading energy of the rigid support is its rest mass and its kinetic velocities are small, the integral of a symmetric energy flux must be $M\dot X+J(X)$ at leading order. Equating this to the translation generator $Q$ fixes the mechanical momentum to this order. The center-of-energy test for transparent bodies goes back to [Balazs](https://journals.aps.org/pr/abstract/10.1103/PhysRev.91.408). The two-rail quantum calculation here includes a third bypass, vacuum stress, a finite-mass error and a material response model. The criterion fixes no unique higher-order completion.

## 4. Finite mass and the sign test

Let $\psi_f(t)$ be the frozen direct-integral solution after subtracting $M$, and $\psi_M$ the corresponding moving solution with the same initial state. [Here](Estimates.md) we obtain uniform constants $J_1,J_2$ with

```math
 \|\mathcal D\psi_f(t)\|\le J_1,\qquad \|\mathcal D^2\psi_f(t)\|\le J_2 .
```

The scalar inequality $0\le K_M(q)\le q^2/(2M)$ and integration of the frozen residual give

```math
 \|\psi_M(t)-\psi_f(t)\|\le d_t=tJ_2/(2M).
```

Consequently the wrong sign probability is at most $`(b_*+d_t)^2`$ after passage. Before the front the trace distance between the two message-dependent register states is at most $2d_t$. These are finite-time bounds. In particular an infinitely massive fixed holder has not been introduced into the Hamiltonian.

The recoil also has a controlled limit. The scalar multiplier $R_M(q)=Mq/\sqrt{M^2+q^2}$ satisfies $|R_M|\le M$, $|R_M|\le|q|$ and $|R_M-q|\le q^2/M$. Expanding the expectation around $\psi_f$ and integrating gives

```math
 \left|M\langle X(T)-X(0)\rangle_M-\int_0^T\langle\mathcal D\rangle_f\,dt\right|
 \le \frac{T J_2+T^2 J_1 J_2/2+T^3 J_2^2/12}{M}.
```

The integrand error before integration is bounded by $J_2/M+2J_1d_t+Md_t^2$. For the difference of messages double the bound.

Let $e(u)$ be the free initial stress due to the pulse above the vacuum on its input rail. It integrates to $E$, has support in $[-\ell,0]$ by locality and need not be positive pointwise. On a selected branch with the pulse in the delayed rail,
$$
 \Delta T(F_t(u),t)=e(u)/F_t'(u)^2,\qquad F_t'(u)=v_X(F_t(u))
$$
on this support. Here $\Delta$ subtracts the same branch with no pulse. The state-independent Schwarzian term cancels. This transformation gives a physical distinction.

* The canonical field momentum relative to vacuum is $`\int e(u)/v_X(F_t(u))\,du`$.
* Its integrated energy current relative to vacuum is $`\int e(u)v_X(F_t(u))\,du`$.

The total excess momentum is $E$ at all times, including in the frozen system by joint translation symmetry. Thus the respective time integrals of the two mechanical momentum prescriptions after complete passage, with vacuum subtracted, are

```math
 E\int_{\mathbb R}(1-1/G'(x))\,dx
 \quad\hbox{and}\quad
 E\int_{\mathbb R}(1-G'(x))\,dx=E\delta.
```

This follows by integrating along the optical coordinate $u+t$ and using compact support. The first is strictly less than $-E\delta$ by $`0<G'\le1`$ and strict slowing somewhere. In the second the support exactly compensates the first moment lost by a pulse of energy $E$ that emerges late by $\delta$. Neither formula depends on the detailed incoming shape. The difference persists after the pulse has left and the final momenta have returned to their original values in the leading calculation.

The bypass gives zero signal-dependent impulse integral. In the first message only one of two equal-weight branches is delayed, so the mean displacement difference times $M$ is $E\delta/2$ up to the stated finite-mass correction. The same calculation with a second populated selectable rail instead of a bypass would give both messages the same mean motion. That control is a way to check which displacement carries information.

At the parameters of section 1 put $a=2.5$, $L=w=\ell=1$, $J_1<21$ and $J_2<520$. The more precise values used by [the program](../../../../papers/records-2026-12-25/Inside-R123/Recoil/check.py) give a difference tolerance below 0.102 at time 6. Since $E\delta/2\ge\pi/2$ this proves the positive sign with a finite margin. The [stress calculation](Stress.md) obtains the same leading energy displacement from a continuous elastic body and a corresponding weak-field curvature change.

## 5. A lower bound on recoil from the quality of the record

Within this bypass and delay design one can also reason in reverse. Let $p$ be the actual probability of a wrong read for the delayed message after passage, with the Pauli readout calibrated to the free bypass. Remove the moving-support and vacuum errors but keep the packet spectrum exactly. This gives an ideal wrong-sign amplitude norm

```math
 \sqrt{p_{\rm id}}=\|\cos(H_0\delta/2)A\Omega\|
 \le \sqrt p + d_T + 4(\delta/w)C_m.
```

Indeed the wrong projection takes half the sum of the two freely propagated states separated by the delay. The bound follows by contraction under projection. For each $x\ge0$,
$$
 x\ge\pi(1-|\cos(x/2)|).
$$
On $[0,\pi]$ this is the chord bound for the concave cosine on the half interval. Beyond $\pi$ it is immediate. Average over $x=\delta H_0$ in the positive-energy input state and apply Cauchy–Schwarz. If $B_T$ denotes the doubled displacement tolerance in section 4, the result is
$$
 M\Delta\langle X\rangle \ge
 \frac{\pi}{2}\big(1-\sqrt p-d_T-4(\delta/w)C_m\big)-B_T .
$$
Thus in a limit of reliable reads and vanishing corrections this architecture costs at least $\pi/2$ in mass times mean displacement. The packet family attains that limit as $k,M\to\infty$ at fixed widths and fixed post-passage time, since $E/(2k)\to1$ and the derivative bounds stay uniform. In ordinary units the limiting product is $\pi\hbar/(2c)$. This bound depends on the equal blank weights, co-propagating bypass, positive energy and pure delay. The two-selectable-rail control above precludes a general lower bound on displacement contrast for all receivers.

## Limits and a test

The important observable in this example is the **joint** prediction of a memory phase and a mechanical displacement. Delaying either of two equally energetic messages in the same way erases the displacement contrast. Increasing support mass reduces physical displacement inversely while increasing the time window in which the frozen read remains accurate. The same pulse under the uncorrected kinetic choice would give a wrong recoil sign in the heavy limit despite the memory working.

The center degree of freedom is quantized, whereas its elastic completion is driven only by mean stress to first order. Internal phonons, support fluctuations, and feedback of the resulting spacetime on the field are outside the solution. The pressure model has finite signal speed. The quantum Hamiltonian still treats a station's qubit as one degree of freedom across its width. Local interactions among distinct parts of that qubit have not been supplied. The example also assumes a prepared empty rail, blank material and ideal readout. There is no empirical confirmation or general claim about an optical material.

Run **python -B check.py** with NumPy and **lean -j4 -DwarningAsError=true Recoil.lean** with mathlib. [Thirteen Lean statements](../../../../papers/records-2026-12-25/Inside-R123/Recoil/Recoil-log.txt) check selected scalar energy, reaction, displacement and support steps. The quantum dynamics, analytic bounds and gravity response are written arguments. The code uses rational enclosures for the finite-mass margins, then floating-point checks for the independent force, anomaly, acoustic and tidal calculations.
