# What fits in the backward cone of one observer?

**R66 · Finite-speed circuits and local energy**  
[R65 model](../../R65/Coupled/README.md) · [Earlier threshold](../../R65/Coupled/Threshold.md) · [Lean statements](Causal.lean) · [Compiler output](Lean-log.txt) · [Numerical checks](check.py) · [Transcript](results.txt)

The size of a world and the size of the part that can influence a particular answer are different resources. A detector reading one site by a deadline only has the gates in its backward cone. The relevant budget counts how often those gates can respond to the unknown law, how strongly, and on which states.

There is a further obstacle to importing the R65 power of eight into a local model. **The assumed fourth-order input signal needs to be justified.** In a direct local quantization of the winding energy, controlling even the centered absolute change at fourth order can require divergent kinetic energy per fixed cell. Section 5 proves a lower bound and exhibits four different sensitivity rates with the same local generator. The model there isolates one term. It is not a quantization of all local gravitational constraints.

## 1. A one-site theorem that includes entangled inputs

Take a finite metric graph and a circuit of $D$ layers of disjoint gates with support diameters at most $r$. A layer may include identities. Output is one site $o$ and a local effect or measurement there. All candidate laws $K=-1,0,1$ start from the **same** state. Purify it if necessary, retaining any prior entanglement. Common controls are arbitrary, including local coherent versions of recorded feedback. Count any transport, conditional operations and messages in the circuit. The geometry of allowed gates is common to the laws. A global measurement or immediate classical message across the apparatus is outside this model.

Run the circuit diagram backward. Demand site $o$ first. In each layer retain just the gates touching a demanded site and demand all their input sites one layer earlier. A backward step moves by at most $r$. After $j$ steps every demanded site lies in $B(o,jr)$. At step $j+1$ disjointness assigns each retained gate a different site from that ball. Thus the number $M$ of retained law-dependent gates satisfies
$$
 M\le\sum_{j=0}^{D-1}|B(o,jr)|.
$$
If each site is exposed to the law only once and each exposure acts on a different site, the bound is $|B(o,Dr)|$. No Euclidean power has entered. Polynomial growth, a tree, a thin strip and a saturated finite graph can all give different counts.

Replace all discarded gates by identity on the original Hilbert space. Conjugating the final effect backward proves exact equality of output statistics, since each omitted unitary commutes with the effect at that step. The same argument applies to every local input observable of every retained gate. Hence its input energy and every spectral moment are unchanged. Disjoint gates within a layer can be ordered arbitrarily. This pruning argument does not assume product inputs. It applies to finite-depth circuits, not directly to continuous-time lattice dynamics with nonzero tails.

For label $K=\pm1$ compare with $K=0$. At retained gate $i$ write the relative unitary as

```math
 U_{0,i}^* U_{K,i}=e^{i\phi_i} e^{-i t_i G_i},\qquad G_i=G_i^*,\quad t_i\ge0 .
```

The times, generators and scalar phases can depend on the pair. Remove the scalar phases. A term common to the **whole gate** carries no information. A phase conditional on a subspace can be measured relative to another subspace and must be included in $G_i$. Let $x_i,y_i$ be the actual purified states in the two pruned circuits just before gate $i$, with the phase convention just chosen. Common unitaries preserve their inner product. The change in that inner product at gate $i$ is
$$
             \langle x_i,(e^{-it_iG_i}-I)y_i\rangle .
$$
The spectral inequality $|e^{-it\lambda}-1|\le t|\lambda|$ and Cauchy–Schwarz give
$$
 1-|\langle x_{\rm end},y_{\rm end}\rangle|
 \le 1-\Re\langle x_{\rm end},y_{\rm end}\rangle
 \le B_K=\sum_i t_i
 \sqrt{\langle |G_i|\rangle_{x_i}\langle |G_i|\rangle_{y_i}}. \tag{1}
$$
This uses only first absolute moments in the two *actual* histories. No energy bound on a fictitious sequence of hybrids is required.

If $\Delta_K$ is the largest difference in probability of any output event, then

```math
 \Delta_K\le\sqrt{1-|\langle x_{\rm end},y_{\rm end}\rangle|^2}
 \le \|x_{\rm end}-y_{\rm end}\|\le\sqrt{2B_K}.
```

The first bound follows by diagonalizing the difference of the two pure-state projectors on their span, with nonzero eigenvalues $\pm\sqrt{1-|\langle x,y\rangle|^2}$ when the rays differ. At equal priors, compare the three correct-label effects to their probabilities under the common flat law. Their flat probabilities sum to one. Therefore
$$
     P_{\rm success}\le\frac{1+\min(1,\Delta_-)+\min(1,\Delta_+)}3 . \tag{2}
$$
Asymptotically perfect success requires both pair overlaps to vanish, hence $\liminf B_K\ge1$ for both comparisons. A total cap on energy in a far larger world is insufficient to impose a size-independent bound on a local budget. Energy already concentrated nearby before launch counts at full strength.

A related statement covers a gate implemented over a continuous interval. Along the two internal paths $\xi,\upsilon$, the overlap derivative has magnitude $|\langle\xi,(H_K-H_0)\upsilon\rangle|$ after dropping scalar offsets. If the difference is a sum of forms $F_j$ with $|F_j(u,v)|\le g_j\sqrt{E_j(u)E_j(v)}$, integrate the same bound with the actual time-dependent energies. This assertion requires differentiable solutions on a common domain, or a justified weak overlap identity. A sufficient form bound for $F_j$ is $F_j(u,v)=\langle A_j^{1/2}u,B_j A_j^{1/2}v\rangle$, $A_j\ge0$, $`\|B_j\|\le g_j`$. The circuit support assumption still applies between gates.

## 2. Occupation tails determine the sensitivity exponent

Write $S=\sum_i t_i$. A bound $`\|G_i y_i\|\le L`$ on the second moment's square root gives the vector estimate $\Delta_K\le LS$ directly by the triangle inequality. An operator bound modulo a scalar suffices. In contrast, (1) with first moments at most $E$ gives $\sqrt{2ES}$. These two powers are genuinely different even at one site.

**Interpolation.** For $1\le q\le2$ assume $\langle |G_i|^q\rangle\le E_q$ in both paths for every retained gate. Then

```math
                    \Delta_K\le(1+\sqrt2)\sqrt{E_q}\,S^{q/2}. \tag{3}
```

Use the sharper endpoint bounds above at $q=1,2$. For $S>0$ split the spectrum at $`L_*=1/S`$. Let $`d_i=\|x_i-y_i\|`$. Replace $G_i$ temporarily by its restriction to $`|G_i|\le L_*`$, zero on the complement. The new vector distance after that gate would be at most $d_i+\ell_i$ with $`\ell_i=t_i \sqrt{E_q L_*^{2-q}}`$. Restoring the high part changes the squared distance by at most $`r_i=2t_i E_q L_*^{1-q}`$ by the overlap argument in (1). Thus
$$
 d_{i+1}^2\le(d_i+\ell_i)^2+r_i,\qquad
 d_{\rm end}\le\sum_i\ell_i+\sqrt{\sum_i r_i}.
$$
The second assertion follows by induction, using $\sqrt{R+r_i}\ge\sqrt R$ in the cross term. Substitution proves (3). The zero-dose case is immediate.

**Sharp examples.** Take an oscillator with number operator $N$ and phase gates $e^{-iKtN}$. Repeated identical exposures without intervening controls have accumulated dose $S$. Set $n$ large, $S=2\pi/(3n)$, and prepare the pure superposition of occupations $0,n,2n$ with positive amplitudes and probabilities
$$
 p_1=1/(2n^q),\qquad p_2=1/(2(2n)^q),\qquad p_0=1-p_1-p_2 .
$$
Every history has $\langle N^q\rangle=1$. A three-point Fourier read on these occupations gives
$$
 P_{\rm success}=\frac{(\sqrt{p_0}+\sqrt{p_1}+\sqrt{p_2})^2}{3}
 =\frac13+\Theta(S^{q/2}).
$$
For arbitrary small $S$, round $n$ to the nearest integer. The phase error per occupied step is $O(S)$ and the real parts of the correctly phased cross terms change by relative $O(S^2)$. Thus the optimal worst-case power under the moment cap is sharp. At $q=1$ rare high occupations improve the small-dose advantage to square-root order despite bounded mean energy. For a number gate, a fixed occupation cutoff, or simply a uniform second moment, rules out this enhancement. Small-dose advantage is distinct from perfect discrimination.

**Gradient alternative.** If $G=Q$ with $[Q,P]=i$ and $Q^2+P^2=2N+1$, a mean number cap already gives the linear bound $\Delta_K\le S\sqrt{2E+1}$. For the vacuum, the two opposite displacements have overlap modulus $e^{-S^2}$. Using the binary optimal test for $+$ and $-$ and never reporting $0$ attains $(1+\sqrt{1-e^{-2S^2}})/3$ at equal three-way priors. This gives a linear advantage with zero initial mean occupation. The intermediate occupation is bounded for small total dose. A susceptibility claim needs a specified generator as well as an energy budget.

## 3. Exact three-law energy price in the additive case

There is a sharper constant when all dependence is the unitary $e^{-i K X}$ for a single **nonnegative** accumulated phase operator $X$. This includes commuting positive number exposures with positive weights on a common input, after removing a scalar baseline. It need not include adaptive or noncommuting gates. Exact success requires
$$
 \langle e^{-i X}\rangle=\langle e^{-2i X}\rangle=0,
 \qquad \boxed{\ \langle X\rangle\ge2\pi/3\ } . \tag{4}
$$
Conversely an equal superposition at accumulated phases $0,2\pi/3,4\pi/3$ attains equality and is exactly readable. If those spectral points are unavailable the lower bound need not be attainable. The resource in (4) is the expectation above the chosen lower baseline. An unrestricted signed generator has no such absolute price.

To prove the constant put $A=2\pi/3$, $u=A/\sqrt3$, $b=-2A/3$, $d=-A/3$, $c=(-2-2u)/3$ and $e=(u-2)/3$. Then
$$
             p(x)=A+b\cos x+c\sin x+d\cos2x+e\sin2x\le x,\qquad x\ge0 .
$$
Indeed $f=x-p$ has zeros at $0,A,2A$, $f'(0)=3$ and $f'(A)=f'(2A)=0$. Rolle gives two other derivative zeros strictly between the consecutive contact points. There are at most four counting multiplicity in $[0,2\pi)$ because $f'$ becomes a polynomial of degree at most four after multiplying by $e^{2ix}$, in the variable $e^{ix}$. Thus all four zeros are simple. The derivative begins positive, switches sign at each zero, and $f$ never goes negative. Extend by periodicity of $p$. Taking expectations proves (4). Equality forces support on the three contact points and the first vanishing moment then forces uniform weights.

If the mean error is $\rho$, each individual error is at most $3\rho$. For any two labeled states split their overlap with the correct effect for the first state and its complement. Cauchy–Schwarz gives modulus at most $2\sqrt{3\rho}$. Thus the finite-error version is
$$
  \langle X\rangle\ge A-
     2\sqrt{3\rho}\left(\sqrt{b^2+c^2}+\sqrt{d^2+e^2}\right) .
$$

## 4. How many ticks before one site can know?

Specialize now to unit graph steps on a cubic grid in dimension $m\ge1$. Let $t_i\le\delta$ per exposure and first moments be bounded by a constant in both histories. Since $|B(o,j)|\le(2j+1)^m$, any fixed positive average advantage requires
$$
  D=\Omega(\delta^{-1/m})\quad\text{for one exposure per site},\qquad
  D=\Omega(\delta^{-1/(m+1)})\quad\text{for repeated exposures}.
$$
This follows from (1)–(2) and the gate counts. Ancillary entanglement cannot evade these bounds if the same moment and causal budgets hold. If $\delta$ is proportional to $\epsilon^4$ and $m=3$, the respective tick powers are $\epsilon^{-4/3}$ and $\epsilon^{-1}$. At fixed depth the advantage vanishes as $\delta\to0$ regardless of remote volume.

The powers are achievable in the ideal switchable number-gate model, **including preparation and collection**. Put one register with levels $0,1,2$ at each site of a cube of side $s$. At a corner form an equal superposition. Propagate its basis label into zeros with nearest-neighbor controlled additions modulo three. Fill one axis at a time in parallel along the already filled face. After $m(s-1)$ layers the three alternative configurations are all zeros, all ones and all twos in coherent superposition. This copies a basis label, never an arbitrary unknown state. Dwell for $w=1$ or $w=s$ ticks, applying the number gate at every site each tick. Uncompute the additions, then Fourier read the corner. The mean occupancy in every exposed site is one. With total exposures $M=s^m w$, set the per-gate dose to $A/M\le\delta$ using the smallest sufficient integer $s$. The global phases of the three configurations are $0,-KA,-2KA$. This attains (4) in $2m(s-1)+w+O(1)$ ticks. For a fixed unadjustable dose $\delta$ the same rounding gives $M\delta=A+o(1)$ and error tending to zero. We assume ideal local controls, complete shielding outside dwell, a stable phase reference and an available cube. No claim that a fixed gravitational clock supplies these ticks follows.

## 5. Does the fourth-order signal survive a local field?

The [R65 radicand](../../R65/Coupled/README.md) contains a winding contribution with $f_{-1}=\cosh$ and $f_0=1$. Its comparison trajectory has homogeneous $\sigma=O(\epsilon)$, giving an order-$`\epsilon^4`$ change in energy density. Test a different interpretation in which a **local** scalar coordinate $S$ has canonical momentum density $P=-i v^{-1}\partial_S$ in a cell of volume $v$, with $\hbar=1$. Use the uncut real scalar coordinate and the winding energy term at unit initial stretches. The hyperbolic-minus-flat *bare winding energy density* is
$$
              D_\epsilon(S)=\tfrac12\epsilon^2\sinh^2 S .
$$
This is a separate local model. It does not replace the reduced positive square root by its radicand as a statement about the dynamics. It tests a proposed bound on a term inside that radicand. The smooth large-coordinate extensions in R65 need not have the same tails.

### 5.1 A floor that survives unknown additive offsets

Let $k=\langle P^2\rangle$ be finite. Purify arbitrary entanglement into a Hilbert-valued wavefunction $\psi(s)$ in the kinetic form domain. Its marginal density $`\rho=\|\psi\|^2`$ satisfies

```math
 \|\rho\|_\infty\le\tfrac12\int|\rho'|\le\|\psi\|_2\|\psi'\|_2=v\sqrt{k}.
```

Indeed $\rho$ is absolutely continuous, vanishes at both infinities and its total variation is at least twice its maximum. For every real $c$ the set $|\sinh^2 s-c|\le r$ has length at most $2\sqrt{2r}$. On the positive half-line its image in $\sinh^2 s$ lies in an interval of length at most $2r$. Taking square roots and using that $\mathrm{arsinh}$ is 1-Lipschitz proves the bound there, then reflect. Hence
$$
 \Pr(|\sinh^2 S-c|\le r)\le\sqrt{8v^2kr}.
$$
Integrate the complementary bound from zero to $1/(8v^2k)$. For **any** scalar offset $\lambda$ this yields
$$
 \boxed{\quad \langle |D_\epsilon-\lambda|\rangle
                  \ge\frac{\epsilon^2}{48 v^2 k}.\quad} \tag{5}
$$
The inequality passes to mixed states and other ancillary systems by the purification argument. If the absolute moment diverges the inequality is automatic. Finite kinetic energy alone does not ensure finite winding energy.

For an average kinetic density $k/2\le E$, an order bound $\langle|D_\epsilon-\lambda|\rangle\le C\epsilon^4$ requires
$$
                    v\ge\frac{1}{\epsilon\sqrt{96 CE}} .
$$
For independent canonical coordinates at many sites with common cell size $v$, (5) applies site by site even in entangled states. Averaging and using convexity of $1/k$ gives the same bound with the mean kinetic density and mean of the local absolute deviations. Merely adding cells leaves this constraint intact. Cancellations in a signed sum or a nonlocal collective variable require a separate argument.

The volume power is sharp for a single averaged coordinate. A centered minimum-uncertainty Gaussian with variance $1/(4v^2)$ has $k=1$ and
$$
 \langle D_\epsilon\rangle=\frac{\epsilon^2}{4}\left(e^{1/(2v^2)}-1\right).
$$
At fixed $v$ this has second power. At $v=1/\epsilon$ it is asymptotic to $\epsilon^4/8$. In R65 a single homogeneous coordinate has commutator suppressed by the **whole** volume. That is exactly the assumption one must revisit for a truly local scalar. Neither (5) nor its example is a lower bound on a measurement probability.

### 5.2 What a local gate can actually distinguish

Keep the same two laws and the same local coordinate, set $v=1$ and first isolate the relative impulse $e^{-iD_\epsilon}$. Let $A=\sinh^2 S$ and $L=\log(1/\epsilon)$. For pure local probes the trace distance between the two outputs is $\sqrt{1-|\langle e^{-iD_\epsilon}\rangle|^2}$. This bounds the mixed-state distance by purification. Here are sharp **worst-case powers** for this impulse when the uniform constants in the input budgets allow the examples below. All examples also have uniformly bounded kinetic energy.

| Additional uniform input budget | Order of maximum trace distance as $\epsilon\to0$ |
|---|---|
| Only physical winding density $\epsilon^2\langle A\rangle$ bounded | $1$ |
| Also $\langle S^2\rangle$ bounded | $1/L$ |
| $\langle A\rangle$ bounded | $\epsilon$ |
| $\langle A^2\rangle$ bounded | $\epsilon^2$ |

The first upper bound is trivial. For the second use the vector difference. On $|S|\le L/2$ the phase is $O(\epsilon)$, and the norm outside is $O(1/L)$ by the second moment. The last two upper bounds are the first and second moment estimates of §§1–2.

For matching examples take the same real normalized packet in two nonoverlapping intervals of half-width $w=0.08$ centered at zero and at
$$
                       s_\epsilon=\mathrm{arsinh}\big(\sqrt{2\pi}/\epsilon\big).
$$
Use positive amplitudes $\sqrt{1-p}$ and $\sqrt p$ respectively. The profile may be proportional to $\cos(\pi s/(2w))$ inside the centered interval and zero outside, which lies in the kinetic form domain. Both labels use the same prepared state. The far packet has $A$ of order $\epsilon^{-2}$, while its distance from zero grows only as $L+O(1)$. Take $`p=1/2,\,s_\epsilon^{-2},\,\epsilon^2,\,\epsilon^4`$ respectively. These choices obey the budgets. The phase on the near packet is $O(\epsilon^2)$. At $S=s_\epsilon+z$ it is
$$
 \left(\sqrt\pi\cosh z+\sqrt{\pi+\epsilon^2/2}\sinh z\right)^2 ,
$$
within $0.6$ of $\pi$ for $|z|\le0.08$ and sufficiently small $\epsilon$. The variance of the unit complex phase is at least a positive constant times $p(1-p)$ by the two separated arcs. It equals the squared trace distance for these pure inputs. This proves the four lower bounds. A scalar offset cannot affect them.

### 5.3 The high-amplitude example survives kinetic motion

The first counterexample to a uniform weak response is not an artifact of turning off the kinetic term. On one real coordinate take the self-adjoint operators associated to the nonnegative energy forms
$$
 H_0=P^2/2,\qquad H_-=P^2/2+D_\epsilon .
$$
This uses the two exact winding potentials after subtracting a scalar and keeps the kinetic term on. Use a normalized real centered Gaussian $u$ of any fixed positive width, and form $v_\epsilon$ by translating it to $s_\epsilon$ and orthogonalizing it against $u$. Their original overlap decays faster than every power of $\epsilon$. For the same four weights let $`\psi=\sqrt{1-p}\,u+\sqrt p\,v_\epsilon`$. These states have bounded total energy in both laws, conserved separately. The moment budgets of the table hold initially. For each sufficiently small **fixed** time $t>0$ the two exact pure outputs have trace distance $\Theta(\sqrt p)$.

To prove it, write $R(t)=e^{itH_0}e^{-itH_-}$. On $f=u,v_\epsilon$ the following expansions are in vector norm:

```math
 (R(t)-I)f=-itD_\epsilon f+
 \begin{cases}O(t^2\epsilon^2)&f=u,\\ O(t^2)& f=v_\epsilon.\end{cases}
```

Indeed Duhamel's integral uses $e^{itH_0}e^{-i(t-s)H_-}D_\epsilon e^{-isH_0} f$. Replacing this integrand by $D_\epsilon f$ costs at most

```math
 s\,\sup_{0\le r\le t}\|D_\epsilon H_0 e^{-irH_0} f\|
 +(t-s)\|H_-D_\epsilon f\|+ t\|H_0D_\epsilon f\| .
```

All three norm factors are $O(\epsilon^2)$ on $u$ and $O(1)$ on $v_\epsilon$, uniformly for $t$ in a fixed compact interval. The free packet remains a Gaussian with bounded width there. In translated coordinates the potentials and first two derivatives grow at most as a fixed constant times $e^{2|z|}$, with an extra factor $\epsilon^2$ for the centered packet. These estimates also justify the differentiations and domain conditions in the integral.

Put $`\chi=-\sqrt p\,u+\sqrt{1-p}\,v_\epsilon`$. The cross matrix element of $D_\epsilon$ between $u,v_\epsilon$ decays faster than every power by Gaussian overlap. Its diagonal expectation on $u$ is $O(\epsilon^2)$, whereas on $v_\epsilon$ it tends to the strictly positive $`\int\pi e^{2z}|u(z)|^2\,dz`$. Therefore $|\langle\chi,D_\epsilon\psi\rangle|\ge c\sqrt p$. The vector remainder is $O(t^2\sqrt p)$ since $\sqrt p\ge\epsilon^2$. Projection onto $\chi\perp\psi$ gives the lower bound on trace distance for small fixed $t$, and the vector difference gives the upper bound. This establishes **examples** for exact evolution. The full table of worst-case upper bounds was proved for the isolated impulse.

Large translations and measurements of superpositions across them are resources. Starting from a localized packet and preparing the far part by continuous motion with bounded kinetic energy is different from granting it as input. For example with unit cell volume and $\dot S=P$, $\sqrt{\langle S^2\rangle}$ can increase at most by $`\int\sqrt{\langle P^2\rangle}\,dt`$ by differentiation and Cauchy–Schwarz. The constant-advantage example would then cost at least order $L$ in preparation time. A bounded field range, stronger preparation assumptions, or a specified high-field completion can exclude these examples. No unrestricted real-coordinate model of the spherical chart is being assumed.

## 6. What has been tested

[The 13 Lean statements](Causal.lean) cover the backward path radius and gate counts, a scalar telescoping estimate, squared distance, success averaging, energy algebra, the interpolating recurrence, contact identities, three-state advantage, cubic scaling and two local floor steps. The operator arguments, extremal phase proof and kinetic examples include written mathematics.

[The numerical checks](results.txt) replay an entangled seven-site circuit with an inaccessible reference, compare full and pruned outputs and verify invariance under scalar shifts. They exercise the oscillator exponents, the trigonometric minorant, logical three-level exposures, the Gaussian cell calculation and the separated-packet **impulse**. They do not simulate the unbounded kinetic evolution or the full R65 gravitational system.

The finite-speed theorem bounds a reader given a local implementation and a sensitivity budget. R65's common memory, projected gravitational constraint and sharp frequency bands do not define such an implementation. The local winding examples show why even the sensitivity budget must be derived from the actual accessible preparation and evolution.
