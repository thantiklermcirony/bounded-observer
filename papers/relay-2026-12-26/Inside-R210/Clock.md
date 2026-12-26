# A clock, a battery and a record in the same transition

**Daniel John Murray · The Bounded Observer · R210 · Research draft**

[Guide](README.md) · [The conserving transition](Device.md) · [Cost in Lean](Budget.lean) · [Two detectors](Pair.md)

Can the same finite energy band implement a perfectly local drive? The vacuum obstruction rules that out. Can a larger but finite band imitate a given finite sequence on the input states actually used in an experiment? Here is a construction with exact conservation. It includes a clock and an error estimate. It uses a continuous battery of finite bandwidth for each design. There is no finite-dimensional approximation of a whole field in operator norm.

## 1 · Storing the program in the material

Use the two scalar fields of [Device](Device.md). In a device sector of particle number three or four above threshold, each total four-momentum has an infinite-dimensional multiplicity space of internal configurations. For example, in its rest frame the largest individual energy has a continuous range and no atoms under the normalized phase-space measure. Indeed an individual energy has a density on the interior by integrating the radial momentum and using the phase volume of the remaining particles. Endpoints have zero measure. A maximum of finitely many such variables has no atoms.

Apply the cumulative distribution of this maximum at each invariant mass. The result is uniform on the unit interval. The modes $e^{2\pi i j u}$ of that variable $u$ give as many orthogonal symmetric labels as needed, with the constant label included. The distribution varies measurably by the phase-space integral, and the rest-frame energies equal $P\cdot q_i/\sqrt{P^2}$. These labels transform as scalar copies at the same four-momentum. Use them for finite registers, clock positions and additional channels. This supplies a Hilbert space for the memory. Reading the internal labels is an additional measurement assumption.

Consider an ideal finite experiment represented coherently by unitaries $V_1,\ldots,V_n$ on the field and a finite register. Adaptive choices may be controlled by retained earlier records. Failed runs have their own labels. Take the gates at their intended spacetime locations in the interaction picture. A finite sampling of the bounded gates in [Pair](Pair.md) qualifies. Arbitrary integrals or infinite observation time are outside one such experiment.

For neutral gates use the four-particle device for all labels. For sign-changing gates divide labels between the two parities and require that a target-odd step change the parity of the device. This describes an experiment with a balanced total sign. In the high-energy region used below both multiplicity spaces are present.

## 2 · One reference packet for all the gates

Choose a smooth normalized function $f$ with compact support near a unit future timelike vector, strictly inside the cone. With $L$ an energy scale in fixed units set

$$
 f_L(Q)=L^{-2} f(Q/L),\qquad
 \mathcal F f_L(x)=L^2(\mathcal F f)(Lx).
$$

For large enough $L$ all packet components lie above both device thresholds. Write $J_L\xi$ for the packet times the input field and register vector $\xi$, with register labels in the appropriate multiplicity spaces. Let $g_L(Q)$ be a common smooth cutoff between zero and one, equal to one on this packet and supported in a slightly larger compact region above both thresholds. Its upper energy grows proportionally with $L$.

Let $Z(V)$ be the Fourier multiplier of [Device §2](Device.md), with $\alpha_x$ acting only on the target and $V$ now a matrix of gates. Set $C_L=g_L Z(V)g_L$ on the physical device space. It is contractive, respects total sign and commutes with the full four-momentum. The same computation as for the recorded transition gives

```math
 \|(C_L J_L-J_L V)\xi\|
 \le d_L(V,\xi)
 =\left(\int |\mathcal F f(y)|^2
       \|(\alpha_{y/L}(V)-V)\xi\|^2\,d^4y\right)^{1/2}.
```

This tends to zero by strong continuity and dominated convergence. If $`\|(\alpha_z(V)-V)\xi\|\le C_\xi |z|_1`$, the bound is at most $`C_\xi\||y|_1\mathcal F f\|_2/L`$. Such an estimate follows when both $\xi$ and $V\xi$ have finite second moments of all translation generators by adding and subtracting the untranslated vectors.

The failure amplitude is also at most $d_L$. The uncut vector $Z(V)J_L\xi$ has norm one on unit input. The component lost through the output filter has norm

```math
 \|(I-g_L^2)^{1/2} Z(V)J_L\xi\|\le d_L(V,\xi)
```

because the same factor annihilates $J_L V\xi$. This includes any part outside the physical support by zero extension of $g_L$. Complete $C_L$ to the unitary in [Device §4](Device.md) using a fresh flag in matching multiplicity spaces, and label the transmitted output as the ordinary path. Its total vector error against the ideal output with this flag on the ordinary path is at most $`\sqrt2\,d_L(V,\xi)`$. A separate orthogonal path contains the failure. No success conditioning was used.

For the whole experiment use the same incident packet and a fresh finite flag for each gate. Extend gates on unused labels unitarily. Apply the triangle inequality after each step, comparing to the ideal path each time. For $\xi_j=V_j\cdots V_1\xi_0$ the final vector error is at most

$$
 \Delta_L=\sqrt2\sum_{j=1}^n d_L(V_j,\xi_{j-1}).
$$

The total variation error of any final register reading is at most $\min(1,\Delta_L)$ by pure-state trace distance. The same band works for a finite list of inputs by taking a maximum. In the ideal comparison the **same** packet returns, so the actual packet comes back close in trace distance. Its mean energy can change by a finite amount, since the maximum energy grows with $L$. Exact free energy and momentum conservation holds on every step.

The bound includes recorded failures. A conditional average on a rare event still needs the error to be small relative to its probability. It supplies no uniform limit as the range of times, number of records or field energies grow.

## 3 · A clock with no prescribed switching time

Take the completed gates $S_j$ from §2, or the single transition of [Device §4](Device.md). Use $N>n$ clock labels $j=0,\ldots,N-1$ at fixed free four-momentum. Write $W_0=I$, $W_j=S_j\cdots S_1$ through $j=n$ and $W_j=W_n$ thereafter. Define

```math
 V_{\rm hist}=\sum_j |j\rangle\langle j|\otimes W_j,\qquad
 H_c=\gamma(2I-D-D^*),\quad
 D=\sum_{j=0}^{N-2}|j+1\rangle\langle j|.
```

Use the time-independent Hamiltonian

```math
 H_{\rm run}=H_{\rm free}+V_{\rm hist}(H_c\otimes I)V_{\rm hist}^* .
```

On the chosen multiplicities $H_{\rm free}$ acts identically for all clock labels. Unused sectors can run freely. Each forward clock hop contains only the corresponding gate $`W_{j+1}W_j^*`$ and the reverse hop its adjoint. This is the history construction familiar from Hamiltonian computation. See [Childs on computation by quantum walk](https://arxiv.org/abs/0806.1972). Here the clock labels are material degeneracies and the gates conserve the free translation generators. The interaction is positive with norm at most $4\gamma$. It commutes with the free four-momentum and total sign. This defines an autonomous **frame Hamiltonian**. The physical generator of time translation during the run includes the interaction. No Lorentz covariance of this clock Hamiltonian is claimed.

Start the clock at zero and the data in $\Psi$. The exact state at time $t$ is

```math
 \sum_j \langle j|e^{-itH_c}|0\rangle\,|j\rangle
       \otimes e^{-itH_{\rm free}} W_j\Psi .
```

The conditional operation on any finished label $j\ge n$ is the completed sequence, up to free propagation. The measured register projections commute with the free motion. Clock position and register can be read together. The probability of a finished clock is independent of the data. It multiplies any unconditioned success probability if incomplete runs are counted as failures. This Hamiltonian orders the operations in a program. It does not derive their spacetime supports from the motion of independent moving detectors.

The path has eigenvectors $\sqrt{2/(N+1)}\sin(\pi k(j+1)/(N+1))$ and distinct energies $2\gamma(1-\cos(\pi k/(N+1)))$ for $1\le k\le N$ and $\gamma>0$. A long uniform time average removes the cross terms. Each site's mean probability is at most $2/(N+1)$. Hence

$$
 \overline{\Pr(\text{unfinished})}\le\frac{2n}{N+1}.
$$

For a uniform time in $[0,T]$, the upper bound increases by at most $2(N-1)/(Tg)$, where $g$ is the least positive eigenvalue spacing. Indeed the cross exponentials average to modulus at most $2/(Tg)$ and the sum of absolute off-diagonal coefficient products is bounded by $N-1$ by Cauchy–Schwarz and contractivity of the unfinished projection. One may therefore choose finite $L,N,T$ for any fixed positive tolerance. These probabilities describe averaging or an observer accepting the finished flag. They provide no guarantee for every time. Reversibility permits a return to the unfinished region. A durable irreversible archive, preparation of the blank packet and a physical measurement of the flag are open requirements.

## 4 · A charge-sensitive cost of reuse

Here is a separate conditional test useful when the source of an apparent particle is hidden. Account for the apparatus as a battery and a register. Count the register's minimum excitation separately from the battery. Assume the register starts in its neutral ground state, a recorded odd charge costs at least $d\ge0$ above it and no final register state has negative cost. The field starts in vacuum. At successful readout it gains at least $m>0$. All endpoints have additive energies, with exact conservation and readout projections commuting with these energies. These extra conditions must be checked for each implementation. The sign change from **four to three** constituents in [Device](Device.md) does not itself imply a positive $d$.

Let $p$ be total success probability, $q$ the part which leaves an odd register, $x(t)$ the initial battery tail at energies at least $t$ and $y(t)$ the battery tail conditional on success. Suppose $p-q\le b$. This is where a laboratory bound enters. For instance if the neutral-record success column from vacuum is within vector norm $\zeta$ of the local neutral preparation class of R209 with spectral-window bound $b_0$, take $b=\min(1,(\sqrt{b_0}+\zeta)^2)$. A successful target-odd excitation supplied by a charged register need not obey the neutral bound. Which degrees of freedom are included in the field spectral window must stay fixed. In particular the R209 light partner belongs to that measured field. A separate unmeasured partner changes the test.

Spectral inclusion of the outgoing events and conservation give

$$
 p\le x(m),\qquad p-b\le q\le x(m+d),\qquad
 p y(t)\le x(t+m).
$$

These follow even with input coherences when the counted output events commute with total energy. If $|x(t)-y(t)|\le\epsilon$ for all nonnegative $t$, iteration gives

$$
 x(d+(n+1)m)\ \ge\ p^n(p-b)-\epsilon\sum_{j=1}^n p^j.
$$

The same calculation without the charge bound gives $x((n+1)m)\ge p^{n+1}-\epsilon\sum_{j=1}^n p^j$. This is an inequality on two measured distributions for one use. It never assumes independent successful repetitions. If the battery is capped strictly below $d+(n+1)m$, then

$$
 p^{n+1}\le p^n b+\epsilon\sum_{j=1}^n p^j\le b+n\epsilon .
$$

For a concrete comparison take $m=d=1$, a ceiling of $3.5$, $p=1/2$ and $b=0$. With $n=2$ the bound is $\epsilon\ge1/6$. Ignoring the odd record gives only $1/14$ at $n=3$. The numbers are conditional inequalities. They do not assert that an arbitrary measured cost is exactly attainable. [Lean](Budget.lean) verifies the tail iteration and finite consequences, with the spectral event inequalities supplied as hypotheses.

## 5 · The remaining physical question

These are existence and cost results. The clock Hamiltonian contains the gates in its hopping terms. A single gate can encode a very difficult joint field operation. Position in the clock chain is an internal state and the hopping term need not be short range in physical space. The conserving construction chooses the allowed transaction and the initial material packet. A derivation of those gates from independently specified local equations, stable matter and a record readable by another bounded observer would be stronger. One should test the same restrictions on the source, the devices reading the results and the observer who keeps them.
