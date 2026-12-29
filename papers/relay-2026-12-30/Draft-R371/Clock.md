# Can an internal clock actually read a negative local excess?

**R371 · Pairwise qubit construction · Written proof and numerical checks**

[Python](clock.py) · [Output](clock.txt) · [The earlier local-assignment problem](../Draft-R365/Boundary.md)

**Yes, with an explicit coupling.** On a finite graph, one qubit on every edge and one clock qubit at every vertex suffice. The ground state is unique and the total energy is nonnegative. A prepared packet gives the requested signed current and quadratic energy in expectation, and a finite clock experiment reads the local excess. There is a decisive restriction. If the current really changes a bounded local charge, it cannot conceal a sustained source at equilibrium. A second construction stores a stationary flux at the price of specifying the edge levels. These two meanings of current lead to different conclusions.

## 1. A fixed Hamiltonian with a calibrated local response

Orient the edges. Write $s_{ve}=+1$ for a tail and $-1$ for a head, and sum only over incident edges. Use $\hbar=1$, $c_e=1$ and the clock rates $a_v$. The desired expectation is

$$n_v(q)=\sum_{e\ni v}\left(q_e^2/2-s_{ve}q_e\right).$$

Write $n_e=(I-Z_e)/2$ on edge qubit $e$ and $N_v=(I-Z_v)/2$ on clock qubit $v$. The edge qubit represents two complementary occupations at the ends of the edge. The graph of the physical qubit interactions is the incidence graph. Define

$$
B_v=\sum_{e\ni v}(n_e-s_{ve}X_e),\qquad
H_0=2\sum_e n_e=\sum_v B_v,\qquad
H=H_0+\sum_v N_v(\Omega_v I+4B_v),\quad
\Omega_v=4\deg(v)+2 .
$$

Every term acts on at most two qubits. All clock occupations commute with $H$. The two eigenvalues of $n_e-s_{ve}X_e$ are $(1\pm\sqrt5)/2$. Consequently each $\Omega_v I+4B_v\ge2I$, so $H\ge H_0+2\sum_v N_v$. Its sole ground state is the all-zero state, of energy zero, with gap at least two.

In a fixed clock sector $a_v=1+4N_v$ takes values 1 or 5. After subtracting the known bare clock energies the edge $e=i\to j$ sees

$$H_e(a)=(a_i+a_j)n_e-(a_i-a_j)X_e.$$

Changing both endpoint rates equally removes the signed term. Changing one endpoint alone produces an actual field on the edge qubit. Replacing every $B_v$ by $\sum_{e\ni v} n_e$ leaves the bare and uniformly rescaled dynamics unchanged but changes this local experiment. This is the operation that distinguishes two assignments with the same total. Its coefficients were put into the Hamiltonian.

## 2. A real transport current and its limit

With the clocks off, the complementary occupations assigned to the tail and head are $(I+Y_e)/2$ and $(I-Y_e)/2$. Their total is one. With $Q_v$ the sum of the occupations at $v$,

$$
i[H_0,Q_v]=-\sum_{e\ni v}s_{ve}X_e,\qquad
B_v=\sum_{e\ni v}n_e+i[H_0,Q_v].
$$

Thus $X_e$ is the actual transfer current for this choice of charge. These are two modes of one edge qubit. No extra independent qubit at each end or onward transfer between different edges is implicit.

For $|q|\le1$ prepare each edge with the state

$$\rho(q)=\tfrac12[I+qX+(1-q^2)Z].$$

Its Bloch length squared is $1-q^2+q^4\le1$. Thus $\langle X_e\rangle=q_e$, $\langle 2n_e\rangle=q_e^2$ and $\langle B_v\rangle=n_v(q)$. The bare energy is $\sum q_e^2$ and is positive for every nonzero packet. The rates above give the specified mean $\sum_{i\to j}[(a_i+a_j)q_e^2/2-(a_i-a_j)q_e]$ on that packet.

This equality uses **the square of the mean current**. The operator $X_e^2$ is identity. Other states at the same current need not have this energy. In fact the smallest bare energy at mean current $q$ is $1-\sqrt{1-q^2}$ by the Bloch ball. Also a nonisolated vertex of degree $b$ has $B_v$ eigenvalues $(b+(2j-b)\sqrt5)/2$ for $0\le j\le b$. None is zero. Interior cancellation in this construction is an expectation, never an exact zero-eigenvalue constraint.

**Duration bound.** Suppose $m>0$ at one vertex and $`|m+\langle B_v(t)\rangle|\le\epsilon<m`$ throughout an undriven interval of length $T$. Integrating the charge identity gives

```math
(m-\epsilon)T+
\int_0^T\sum_{e\ni v}\langle n_e(t)\rangle\,dt
\le \langle Q_v(0)\rangle-\langle Q_v(T)\rangle\le\deg(v).
```

The proof also applies to a region by summation. Any stationary state of $H_0$ has zero mean divergence and nonnegative local excess. A time-averaged residual satisfying the same tolerance obeys the same bound. More generally the argument needs only bounded regional charge, a nonnegative part and a true continuity equation. The probe perturbs the dynamics, so this bound concerns the free source between interventions.

A second equilibrium check allows positive rates to vary continuously as Hamiltonian parameters. With $a_+=(a_i+a_j)/2$ and $x=a_i-a_j$, the ground energy of the bare edge expression is $a_+-\sqrt{a_+^2+x^2}$ and $\langle X_e\rangle=x/\sqrt{a_+^2+x^2}$. This has the same sign as the unconstrained quadratic minimizer $x/(a_i+a_j)$ and a different susceptibility. Moreover $X_e$ is the original current observable. In the changed Hamiltonian the actual tail-to-head current is $a_+X_e-xZ_e$ and its ground expectation vanishes. The baseline cost of an excited clock was omitted in this parameter comparison.

## 3. An exact finite read without an infinitesimal limit

Set one clock to the positive X state, all others to zero. Evolve with the fixed full Hamiltonian and measure that clock's X or Y on separate copies. Let $\rho$ be the initial edge state and remove the known bare phase,

$$
\chi_v(t)=e^{i\Omega_v t}(\langle X_v\rangle+i\langle Y_v\rangle)
=\mathrm{Tr}\left[e^{itH_0}e^{-it(H_0+4B_v)}\rho\right].
$$

The Ramsey slope is $\chi_v'(0)=-4i\langle B_v\rangle$. The full finite-time expression includes the back action. No replacement of an operator by its mean inside an exponential is used.

For degree $b$, unaffected edges cancel. Each touching edge has off-branch energies $0,2$ and on-branch energies $-2,8$ since the latter Hamiltonian is $6n_e-4s_{ve}X_e$. Frequency differences therefore belong to $`\{-4,-2,6,8\}`$. Write $\chi_v(t)=\sum_{k=-2b}^{4b}z_k e^{-2ikt}$. In the ideal model the slope follows from these samples.

$$
L=6b+1,\qquad t_j=\pi j/L,\qquad
z_k=L^{-1}\sum_{j=0}^{L-1}\chi_v(t_j)e^{2ikt_j},\qquad
\langle B_v\rangle=\tfrac12\sum_k k z_k .
$$

Take the real part in noisy data. If each quadrature at each time uses $K$ independent binary trials, the sum of squared coefficients of the real estimator is $\sum_k k^2/(4L)$ by Fourier orthogonality. The simultaneous operation here is just one scalar estimate. A two-sided failure allowance $\delta$ gives radius $\sqrt{2\log(2/\delta)\sum_k k^2/(4LK)}$ by the bounded-sign inequality. A joint map over several vertices would require its own error allocation.

## 4. A finite example with a control

Take a binary tree of depth six, orient edges away from the root and use $m=1/8$ at the root only. Set $z_0=m$ and use

$$q_k=1-\sqrt{1-z_k},\qquad z_{k+1}=q_k+q_k^2/2$$

for the outward edge from layer $k$ to layer $k+1$. The root excess is $q_0^2-2q_0=-m$. The next interior excess is $z_k+q_k^2-2q_k=0$. The finite register has 127 clocks and 126 edge qubits. The sum of bare energies is 0.0175512623. The outer layer carries 0.1425512623 of excess.

| Test | Root excess or residual |
|---|---:|
| Calibrated excess at launch | −0.1250000 |
| Excess with signed field physically removed | +0.0041713 |
| Residual $m+\langle B\rangle$ at launch | 0 |
| Residual after free delay $\pi/4$ | +0.1291713 |
| Residual after free delay $\pi/2$ | +0.2583426 |

The current is $q_k\cos(2t)$ during free evolution. Cancellation is transient even though the total bare energy stays constant. The [script](clock.py) diagonalizes the exact local clock and incident edge systems because all other clocks are off. Every layer was checked with the finite Fourier inversion. At the root, 50,000 synthetic shots per quadrature at 13 times give −0.120222 with a 99 percent radius 0.030882. This uses 1.3 million readings. It assumes repeatable packet preparation, local addressability, a phase reference and calibrated waits. The clock's own mean excitation cost at launch is $\Omega_v/2+2\langle B_v\rangle$, positive even at the root.

## 5. A stationary comparison and its price

To require the **operator** quadratic law instead, put two binary occupations $n_+,n_-$ on each edge and choose a level $`0<q_e\le1`$. Set

$$J_e=q_e(n_+-n_-),\qquad G_e=q_e^2(n_++n_-).$$

Use $H_0=\sum G_e$ and $B_v=\sum_{e\ni v}(G_e/2-s_{ve}J_e)$ in the same clock coupling. This is still pairwise. All occupations are conserved. In the sector excluding double occupancy, $G_e=J_e^2$ exactly. On the full space $G_e-J_e^2=2q_e^2n_+n_-\ge0$. The all-zero state is the unique ground state. Occupying the positive level on every edge of the example gives exactly the static local excesses and the clock precesses at $\Omega_v+4B_v$ on each such eigenconfiguration.

Here the levels $q_e$ are specified in advance, and $J_e$ is a stored signed flux. It is not a rate of change of the bounded endpoint occupations. The example costs 379 qubits and the smallest bare edge gap has fallen to about $4.95\times10^{-6}$. More generally if all nonzero stored levels are at least $q_{\min}$, then $\langle G_e\rangle\ge q_{\min}|\langle J_e\rangle|$. Maintaining outward mean flux at least $m$ across each of $R$ edge-disjoint cuts costs at least $Rmq_{\min}$ in total bare energy. Bounded energy under that requirement forces smaller levels as the system grows.

There is a reason for using a sector. With direct pairwise couplings to two single clock qubits, their individual frequency coefficients on a bond must be sums of one-site terms and constants. If those coefficients are exactly $J^2/2-J$ and $J^2/2+J$ on the full bond Hilbert space, both $J$ and $J^2$ must be one-site sums. Squaring $J=aI+\sum_j v_j\cdot\sigma_j$ gives a distinct two-site Pauli block $2v_i v_j^{\mathsf T}$ for every nonzero pair. Each must vanish. Thus at most one qubit acts nontrivially, giving at most two eigenvalues. Three levels $-q,0,q$ require a change of premise such as the restricted sector used here.

**Scope.** The construction is deliberately structured. It makes the local assignment experimentally meaningful by specifying which terms a clock actually feels. The signs, couplings, prepared packets and graph are inputs. The calculation derives neither a universal coupling nor a gravitational law.
