[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R137/Local/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Two collisions select the curve. Two more rule out the ledger.

**Daniel John Murray · Bounded Observer R137 · Finite local quantum model**

[Reproduce](../../../../papers/signal-2026-12-25/Inside-R137/Local/check.py) · [Numerical replay](../../../../papers/signal-2026-12-25/Inside-R137/Local/check.txt)

Imagine testing moving bodies one at a time. Their measured currents fit a hyperbola exactly. Two kinds of body then meet and exchange their motions. Requiring a common momentum account for two such exchanges selects the hyperbola even if we initially allow a parabola or ellipse. Now let the same local interaction turn two bodies of one kind into two of the other. The proposed energy and momentum accounts become incompatible.

This happens on **24 sites with one fixed reversible update**. It persists if the conserved quantities may include arbitrary interaction corrections that tend to zero with the coupling. We derive the free frequencies from the local step, then find the reactions it connects. The assumption being tested is that a common mechanical law describes both the measured currents and additive charges.

## 1. A rule at each site

Two distinguishable walkers each carry a direction bit and a species bit $s=A,B$. For each walker apply the two-state rotation $\exp(-i\theta_s\sigma_x)$ to its direction, then move one site right or left according to that direction. Use $\theta_A=\pi/12$ and $\theta_B=\pi/3$. At any site containing both walkers, apply $\exp(-ig X_1 X_2)$ to their species bits, where $X$ flips a bit. Elsewhere do nothing. Repeat. Reverse by undoing those operations in reverse order.

The step is translation invariant. Every gate uses information at a site and the shift reaches only a neighbor. The coins and the interaction are stipulated. No check of an incoming energy or momentum controls the interaction. The model assumes discrete time and a periodic chain. A continuous-time Hamiltonian with local couplings has not been constructed here.

For one free walker put $c_s=\cos\theta_s$, $b_s=\sin\theta_s$ and $k=2\pi j/24$. A spatial wave proportional to $e^{ikx}$ sees

$$
U_s(k)=e^{-ik\sigma_z}e^{-i\theta_s\sigma_x}.
$$

Its determinant is one and its trace is $2c_s\cos k$. Write the eigenvalue of interest as $e^{-i\omega_s}$ with $0<\omega_s<\pi$. Then

$$
\cos\omega_s=c_s\cos k,\qquad
v_s(k)=\frac{c_s\sin k}{\sin\omega_s}
=\frac{\sin k}{\sqrt{\tan^2\theta_s+\sin^2 k}} .
$$

Here $v_s$ is the expected number of right steps minus left steps per tick. To obtain it, expand $`U_s=\cos\omega_s I-i\sin\omega_s\,\mathbf n\cdot\boldsymbol\sigma`$. The unit vector $\mathbf n$ has components $(b_s\cos k,b_s\sin k,c_s\sin k)/\sin\omega_s$. The selected spinor has mean $\sigma_z=n_z$. A shift does not change direction probabilities and a full step preserves this mode, so $n_z$ measures the actual current. Differentiating the interpolating phase gives the same speed. The current calculation needs no derivative on a finite set.

On this branch $\sin^2\omega_s-c_s^2\sin^2k=b_s^2$. Thus each free mode admits an exact shell in transformed variables, with speed equal to their ratio. This alone says nothing about their conservation.

The code checks all 48 modes. It also propagates two packets on a 288-site ring. Total signed flux, including crossings of the seam, equals the probability-weighted mean of the velocities at every free step by orthogonality of the spatial modes. For one packet it is 0.88083049. Dividing the mean transformed momentum by the mean transformed energy gives 0.88117056. Mixing the two readouts can create a false discrepancy.

## 2. Four couplings of the same gate

Write $(s,t,j)$ for two free modes with species $s,t$ and wavenumbers $k,-k$ in that order. Each row below connects states with zero total wavenumber and **equal free phase sums**, strictly between zero and $\pi$. There is no ambiguity from phase wrapping in the comparison.

| Input | Output | Equality used |
|---|---|---|
| $(A,B,2)$ | $(B,A,2)$ | Exchange at $k=\pi/6$ |
| $(A,B,3)$ | $(B,A,3)$ | Exchange at $k=\pi/4$ |
| $(A,A,4)$ | $(B,B,1)$ | $c_A\cos(\pi/3)=c_B\cos(\pi/12)$ |
| $(A,A,5)$ | $(B,B,4)$ | $c_A\cos(5\pi/12)=c_B\cos(\pi/3)=1/4$ |

The last identity uses $\cos(\pi/12)\sin(\pi/12)=1/4$. Denote the two equal single-walker phases in the conversion rows by $\omega_1,\omega_2$ respectively and set $S_i=\sin\omega_i$. We have $S_2>S_1>0$.

Let $\Pi$ project onto coincident sites, $V=\Pi X_1X_2$ and $U_g=e^{-igV}U_0$ for the two-walker step. Between the specified input $i$ and output $f$,

```math
\langle f|V|i\rangle=
\frac{\langle u'_1|u_1\rangle\langle u'_2|u_2\rangle}{24},
\qquad
\langle f|U_g|i\rangle=-i\sin g\,\lambda\langle f|V|i\rangle ,
```

where $u$ are direction spinors and $\lambda$ is the common free eigenvalue. Summing the plane waves over the 24 coincident sites gives the denominator. Both overlaps are nonzero. All participating modes have $|k|<\pi/2$, so their spin vectors have positive first component and cannot be antipodal. The contact projector alone preserves species, leaving just the flip term between these states.

The resonance matters under repetition. Differentiating $U_g^n$ at zero gives $n$ equal contributions to this matrix element. The first-order amplitude is $-ign\lambda^n\langle f|V|i\rangle$ with error at most $(ng)^2/2$. Each first or second derivative of one step has norm at most one, giving the bound by the product rule. The replay checks eight successive ticks per row. These are finite-ring transitions. We make no inference about asymptotic scattering of separated packets.

## 3. What exchanges alone require

Test a common conic law with species-dependent positive inertia $M_s$, kinetic cost $K$, signed momentum $P$ and a common coefficient $\kappa$. Allow arbitrary constant energy offsets per species. Require

$$
P^2=2M_s K+\kappa K^2,\qquad
v=\frac{P}{M_s+\kappa K},\qquad M_s+\kappa K>0 .
$$

The second relation is a physical calibration. It is the slope of the proposed energy curve when that curve has a differentiable interpretation. No observation of a current by itself forces that identification. The allowed signs of $\kappa$ cover a hyperbola, a parabola and an elliptic patch.

Solving for momentum from the measured current gives

$$
P_s(k)=\frac{M_s v_s(k)}{\sqrt{1-\kappa v_s(k)^2}}
=\frac{M_s\sin k}{\sqrt{\tan^2\theta_s+(1-\kappa)\sin^2 k}} .
$$

In an exchange row the incoming total momentum is $P_A(k)-P_B(k)$ and the outgoing total is its negative. Species offsets cancel. Additivity and balance require equality of the individual momenta. Squaring at each of the two distinct $\sin^2 k$ values gives

$$
\frac{M_A^2}{M_B^2}
=\frac{\tan^2\theta_A+(1-\kappa)\sin^2k}
{\tan^2\theta_B+(1-\kappa)\sin^2k}.
$$

Cross multiplication forces $\kappa=1$ since the two tangents differ in magnitude. Then $M_A/M_B=\tan\theta_A/\tan\theta_B$. The value one refers to the chosen site and tick units. This selection used neither conversion.

## 4. Why the conversions break it

At $\kappa=1$, define $a_s=M_s/b_s>0$. The calibrated curve now requires, up to an arbitrary constant $\mu_s$,

$$
E_s(k)=a_s\sin\omega_s(k)+\mu_s,\qquad
P_s(k)=a_s c_s\sin k .
$$

Momentum balance of an exchange demands $a_A c_A=a_B c_B$. Each conversion demands $(a_A-a_B)S_i+\mu_A-\mu_B=0$. Subtracting the two demands forces $a_A=a_B$, impossible because $c_A\ne c_B$. One conversion could always have been fitted by changing the offset. This is why the fourth comparison matters.

**A sharp size for the failure.** At $\kappa=1$ normalize $a_A+a_B=2$. Use the two conversions and the exchange at $\pi/6$. Put $\delta=a_A-a_B$, $D=S_2-S_1$ and $C=(c_A+c_B)/2$. The maximum absolute total charge mismatch $R$ among these three comparisons obeys

```math
R\ge\max\{D|\delta|,\ |c_A-c_B+C\delta|\}
\ge \frac{D(c_A-c_B)}{C+D}=0.052263505\ldots .
```

The first term follows by taking half the difference of the two total energy mismatches. The second is the total momentum mismatch. The triangle inequality gives the last bound. It is attained with $\delta=-(c_A-c_B)/(C+D)$ and $\mu_A-\mu_B=-\delta(S_1+S_2)/2$. This number uses the stated normalization and three comparisons. It is not a tolerance for a fit in which $\kappa$ also varies.

## 5. Why an interaction correction cannot repair it continuously

An interaction might carry energy or momentum itself. Allow a conserved operator $Q_g$ on the **whole pair**, with any many-body correction. Require $[Q_g,U_g]=0$ and convergence in operator norm to an additive free charge $Q_0$ as $g\to0$. Assume the selected free states are eigenvectors of $Q_0$ with the proposed totals $q_i,q_f$.

For any of the four pairs, the equal free eigenvalues give $\langle f|[Q_g-Q_0,U_0]|i\rangle=0$. Consequently

```math
|q_f-q_i|\,|\sin g|\,|\langle f|V|i\rangle|
\le 2\|Q_g-Q_0\|\,\|U_g-U_0\|
=4|\sin(g/2)|\,\|Q_g-Q_0\|.
```

Taking the limit through nonzero small couplings forces $q_f=q_i$ on every row. The preceding contradiction applies to the pair of conserved operators. No differentiability or locality of the correction was required. At $g=0.2$ and $\kappa=1$ the normalized three-comparison bound already puts at least one of the two operator distances above 0.00073014.

The same limiting argument works for a different Hermitian contact generator if its four matrix elements stay nonzero. Hence keeping this mechanical interpretation requires **at least one forbidden coupling** at first order, or a change to another assumption. Suppressing one transition need not suffice. The precise degeneracies depend on the chosen angles and lattice. The conclusion does not cover a singular redefinition of particles at nonzero coupling, a different rule for adding charges or an independently justified speed calibration outside the conic family.

## Scope and replay

Locality, reversibility and a successful free-particle curve do not ensure a common reaction ledger. An experimentally meaningful next check would compare independently measured motion, conversion offsets and allowed reaction channels before extending a one-body calibration to interactions.

For related discrete walks and on-site interactions see [Bisio et al., *Solutions of a Two-Particle Interacting Quantum Walk*](https://arxiv.org/abs/1804.08508). For nonlinear coordinates of free walks see [*Quantum Walks, Weyl equation and the Lorentz group*](https://arxiv.org/abs/1707.08455). The two-species rule here is specified directly above. The numerical checks use no experimental or external data.

Run **python -B check.py** with the standard library. Species 0 and 1 in the replay mean $A$ and $B$. The equalities and obstruction are derived in writing. Floating-point simulations check the chosen example independently in position space. No Lean verification of this section is claimed.
