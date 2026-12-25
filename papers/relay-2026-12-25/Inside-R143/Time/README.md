# How soon can a distant change be read at home?

[R143](../README.md) · [Control tests](time_bound.py) · [Results](time_bound.txt) · [Pulse and dark output](Pulse.py) · [Numbers](Pulse.txt) · [Finite-time check](tail.py) · [Table](tail.txt) · [Lean](TimeCost.lean) · [Reports](TimeCost-log.txt)

A remote change can start affecting a quantum carrier almost immediately. For a laboratory that has to send the carrier out and receive evidence back, the early signal is much smaller than the amplitude of getting there. Distinguishing two possibilities by a small change in an ordinary outcome is also different from waiting for an outcome that one possibility can never produce.

## 1. What the laboratory can do

Consider a finite system with one carrier, its internal states and an ancillary laboratory. Let $B$ be the accessible sites. Distances count hops from $B$ in a fixed common graph. No embedding is needed. Begin with the same state supported in $B$ in both experiments. Set $\hbar=1$. The Hamiltonians differ by a Hermitian operator $D$ supported entirely at distances at least $d\ge1$. It acts trivially on the laboratory factor. Couplings connect only the same or adjacent layers. Across each distance cut the operator norm of the whole off-diagonal block is at most $J$. A bound on individual links alone can be insufficient.

Allow common piecewise continuous bounded Hamiltonians and finitely many common instantaneous boundary gates. In an interaction picture removing laboratory-only evolution, the laboratory can interact with the carrier arbitrarily inside $B$. The exterior Hamiltonian and links across the boundary act as identity on the laboratory factor. Gates are identity on the exterior. The final yes effect $0\le O\le I$ is block diagonal between boundary and exterior. In $B$ it is unrestricted. Outside $B$ it may read only the laboratory, in exactly the same way at every site and internal state. This includes records of past visits. A finite adaptive protocol is covered if it has such a coherent implementation, including its outcome registers. Remote interventions, extra launches and conditioning on rare successes need separate analysis.

Let $p_i$ be the unconditional yes probability in case $i$ at inspection time $T\ge0$. Define

```math
k=2d+1,\qquad A=\|D\| J^{2d}T^k/k!.
```

Then $|p_1-p_0|\le\min(1,2A)$. For equal priors a yes or no decision therefore succeeds with probability at most $\min(1,1/2+A)$. If a yes requires the carrier to be back in $B$ and $p_0=0$, the stronger bound is $p_1\le\min(1,A^2)$.

## 2. The round trip

Interpolate by $H_\lambda=H_0+\lambda D$ for $0\le\lambda\le1$. The cut bounds survive by convexity. Write $U$ for its propagator, $P_j$ for the projection onto distances at least $j$ and $P_B=I-P_1$. Purify the initial state if needed. For unit initial vector $\psi$ put $`a_j(t)=\|P_jU(t,0)\psi\|`$. Propagate the component inside $P_j$ using its own compressed Hamiltonian. Its only source is the preceding layer. Variation of constants and unitarity give, for $j\ge1$,

```math
a_j(t)\le J\int_0^t a_{j-1}(s)\,ds\le (Jt)^j/j!.
```

The second inequality follows inductively from $a_0=1$. Gates preserve the layer cuts. The adjoint evolution obeys the same bounds.

**Return with no false positives.** The difference of propagators between the two models is the integral of $-iU_1(T,s)D U_0(s,0)$. Compress to $B$ on both sides. The incoming factor from $B$ to $P_d$ is bounded by $(Js)^d/d!$. The return factor has bound $(J(T-s))^d/d!$ by adjoint evolution. Their product integrates to $J^{2d}T^k/k!$ by the beta integral. Thus $`\|P_B(U_1-U_0)P_B\|\le A`$. If $O=P_B O P_B$ and $p_0=0$, then $\sqrt O U_0\psi=0$. Hence $`\sqrt{p_1}=\|\sqrt O (U_1-U_0)\psi\|\le A`$.

**A laboratory record even after departure.** Write $W$ for the same propagation with only the links between $B$ and its exterior cut. From a start in $P_d$, the component reaching layer one in the cut evolution by time $t$ after starting at $s$ is at most $(J(t-s))^{d-1}/(d-1)!$ by the inward form of the layer induction. Integrate the missing coupling against that component to get

```math
\|(U(T,s)-W(T,s))P_d\|\le (J(T-s))^d/d!.
```

Put $Q=O-I/2$, so $`\|Q\|\le1/2`$. On exterior inputs $W$ commutes with $Q$, which there reads only the laboratory. Since $Q$ preserves $P_d$, replacing $U$ by $U-W$ in the commutator on this subspace gives

```math
\|(U^\dagger O U-O)P_d\|=\|[Q,U]P_d\|\le (J(T-s))^d/d!.
```

Differentiate the final probability in $\lambda$ by differentiating the propagator. This gives the integral in $s$ of the expectation of $i[D,U(T,s)^\dagger O U(T,s)]$ in $U(s,0)\psi$. Common pulses contribute no derivative. Subtract $O$ inside the commutator since $[D,O]=0$. In each of its two terms, $D$ acts on an outward component of norm at most $(Js)^d/d!$, and its output lies in $P_d$, where the preceding inward estimate applies. The same beta integral and integration over $\lambda$ give $2A$.

[TimeCost](TimeCost.lean) verifies the scalar induction from the cut inequality, the integral identity and the final derivative estimate from the stated integrand bound. The operator argument, the squared bound and the examples are written derivations. The [200 synthetic checks](time_bound.txt) use four control steps and a two-state laboratory. Maximum probability difference for each final pair equals half the sum of trace norms of the two block differences, retaining the joint state inside and tracing out the carrier outside.

## 3. Why both powers are sharp

Use two arms of $d$ unit links, with one link joining the two boundary origins and one joining the two far tips. Site energies vanish. All links preserve a marker bit except the far link, which uses identity in one case and a flip $X$ in the other. Reverse links use adjoints. Here $J=1$ and $`\|D\|=2`$.

**A dark output.** Launch at the left origin with marker zero and ask whether the carrier is at the right origin with marker one. Identity can never give yes. For the flip, the unique shortest contributing walk goes along both arms through the far link. Its amplitude starts with $(-iT)^k/k!$. Hence the probability has leading term $(T^k/k!)^2$. This realizes the squared power.

**A single pulse.** Launch an equal positive superposition of the two origins with marker in the negative eigenstate of $X$. Symmetry reduces the system to a chain of $d$ links with diagonal 1 at the starting end and $+1$ or $-1$ at the far end. Apply phase $i$ on both origins at $T/2$. Ask only whether the carrier is back in $B$.

The shortest distinguishing return travels out, spends one step at the tip and travels back. Its weight difference is two. Of the ordered $k$ event times, a fraction $a=1-2^{1-k}$ straddle the pulse. The two excluded simplices put all events before or all after it. In the straddling part the carrier misses the pulse. The amplitude difference therefore begins with

$$
2(-i)^k T^k [a+i(1-a)]/k!.
$$

The common zeroth-order amplitude is $i$. The absolute probability difference divided by $2A$ tends to $a$ as $T$ decreases. Since $a$ approaches one with increasing $d$, no smaller uniform prefactor works for these controls. Choose $d$ first and then $T$. This experiment uses a phase eigenchannel and an ideal timed operation. [Pulse.py](Pulse.py) checks both examples at 100 decimal digits. The pulse experiment does not establish autonomous timing.

## 4. A failed approximation and its repair

Launch at the left origin with marker zero again. Project onto the left origin plus $i$ times the right, normalized, with marker zero. This requires coherent boundary access. Let $b$ be left amplitude minus $i$ times right amplitude with unchanged marker. It is real by bipartiteness. The probability is $b^2/2$. Write $\Delta b$ for identity minus flip, $f$ for their average and $\sigma=(-1)^{d+1}$. The probability difference is $f\Delta b$.

The leading approximation missed a five percent tolerance even at $d=1,T=0.12$. The ratio to $\sigma T^k/k!$ was about **0.91478**. At the next order two complete circuits return to the left, and the common direct link contributes to the right. Counting walks with an odd number of crossings of the far link gives

```math
\Delta b=\sigma T^k/k!\,[1+2T/(k+1)+O(T^2)],\qquad f=1-T+O(T^2).
```

Thus the ratio starts with $1-dT/(d+1)$. For $`0<T<1`$ set $y=T/(k+1)$, $C=\exp(T^2/(k+1))$, $E=\exp(2T)-1-2T$ and $F=(1+2y)(C-1)+2Cy^2/(1-y)$. The signed ratio differs from $(1-T)(1+2y)$ by at most

$$
E(1+2y)+(1-T+E)F .
$$

Indeed, the two choices per step give $|f-(1-T)|\le E$. Unwrap the cycle onto a line. For displacement $m$ in one direction, summing absolute terms gives $\sum_{j\ge0} T^{m+2j}/(j!(m+j)!)\le T^m\exp(T^2/(m+1))/m!$ by counting opposite steps. For the first three lifted endpoints of lengths $k,k+1,k+1$, subtract the shortest terms. Bound all remaining absolute displacements from $k+2$ on by two directions each and a geometric series of ratio $y$. This gives $F$ for the normalized amplitude error. Multiply the two estimates to obtain the stated interval. The [16 examples](tail.txt) check this calculation. The approximation remains a small-time result.

