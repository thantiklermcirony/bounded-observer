# What would an early answer cost?

**Daniel John Murray · R145 · Written derivation [D]**

[Study](../README.md) · [A failed route](../Failure/Counterexample.md) · [Lean](ReturnBudget.lean) · [Reports](ReturnBudget-log.txt) · [Checks](check.py)

Imagine two settings of a distant switch. Until a laboratory acts, both settings produce exactly the same evolving state. How soon can the laboratory learn which setting is present? A highly organised initial state might give it an advantage. The following bound prices such structure in nats. Section 4 removes resources that none of the specified operations can use.

## 1. Statement

Use a finite tensor product of layers numbered from zero. The laboratory, including its clock, controller and pointer, occupies layer zero. Each idle Hamiltonian $H_i(t)$ is a sum of within-layer terms and interactions between consecutive layers. Each complete crossing term has operator norm at most $J$. Terms may be piecewise continuous. Take $\hbar=1$. The difference $D(t)=H_1(t)-H_0(t)$ is supported entirely at layers $d$ and beyond. Write $`\delta=\sup_t\|D(t)\|`$, after subtracting irrelevant scalar phases if desired.

Start with a common density matrix $\sigma$. Let $V(t)$ propagate idle model zero. Require

$$
[\sigma,D_s]=0,\qquad D_s=V(s)^\dagger D(s)V(s)
$$

throughout the interval, ignoring isolated changes at discontinuities. Equivalently the two idle density matrices agree at every time, by the evolution equations. Initial commutation alone can fail, as the [earlier example](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/relay-2026-12-25/Inside-R144/Background) shows. A stationary or product state is unnecessary.

The actual experiment may start with a lab unitary $L$ and use a common lab Hamiltonian change and finitely many common lab pulses. It ends with a local effect $0\le E\le I$. Count all trials. The contrast $c$ is the absolute difference of the two yes probabilities. The result includes controllers realised by these unitary resources. It excludes free resets and conditioning away failures.

Choose any subset of the first $d$ cuts to count. Write $m$ for its size. For the simplest version count them all and use $K=\log N-S(\sigma)$, with $N$ the total dimension and $S$ the von Neumann entropy. Section 4 permits a smaller cost. For every $z>0$ set

$$
b=2\delta T\exp(-2mz+4JT\sinh z).
$$

**Return bound.** If $`0<b<1`$ then

$$
c\log(1/b)\le K+\log 2.
$$

When $c>b$ a stronger inequality is $D_{\rm bin}(c\Vert b)\le K$, with natural logarithms. At zero time or zero perturbation the contrast vanishes. When $b\ge1$ use only $c\le1$.

For $`0<2JT<m`$, put $x=2JT/m$. Optimisation gives $z=\mathrm{arcosh}(1/x)$ and

```math
\log(1/b)=2m\{\mathrm{arcosh}(1/x)-\sqrt{1-x^2}\}-\log(2\delta T).
```

The braces are positive since the first term is $z$ and the second is $\tanh z$. If $m=d-o(d)$, $\delta/J$ stays bounded and $K=o(d)$, at any fixed fraction below $d/(2J)$ the contrast tends to zero. A fixed early contrast would require structure growing at least linearly in distance. This is a necessary condition. It gives no recipe for buying an early return with a large budget. The [clock construction](../Clock/README.md) approaches the leading scale with an internal output.

## 2. Price the input separately from propagation

We prove the more general version $K=D(\rho\Vert\omega)$ for any silent input $\rho$ with the same measured contrast and faithful comparison state $\omega$ satisfying the following commutations.

* $\omega$ commutes with both total idle Hamiltonians at every time, with $L$, all lab controls and the final effect.
* $\omega$ commutes with the complete crossing interaction on each counted cut for both models. No such condition is required on the other cuts.

Take $\rho=\sigma$ and $\omega=I/N$ for the first version. In general $\rho$ and $\omega$ need not commute.

Use the inner product $`\mathrm{Tr}\,\omega F^\dagger G`$ with norm $`\|\cdot\|_\omega`$. Split operator space into the successive orthogonal differences of the nested prefix spaces supported through layer $j$, starting with the full lab algebra. Let $P$ be projection onto the space orthogonal to the prefix ending at $d-1$. All these projections use this particular inner product.

The commutator with a total Hamiltonian commuting with $\omega$ is self-adjoint. Locality increases a prefix by at most one layer. Self-adjointness forces the same restriction downward. Only the crossing interaction can increase the prefix. On counted cuts both left and right multiplication by that interaction have norm at most $J$, using commutation for right multiplication. Thus the raising block has norm at most $2J$. Lab-only left multiplication preserves each block since it and its adjoint preserve all prefixes.

Multiply block $j$ by $e^{z n_j}$ where $n_j$ counts chosen cuts before it. Only counted raising and lowering blocks change. The sum of counted raising blocks has norm at most $2J$ because their domains and ranges respectively are orthogonal. The Hermitian part of the transformed evolution generator therefore has norm at most $4J\sinh z$. Integrating the squared-norm derivative, and observing that lab pulses preserve the tilted norm, gives the estimates below. This is the support filtration of [R144](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/relay-2026-12-25/Inside-R144/Echo). For related methods see [Chen, Lucas and Yin, section 8.3.2](https://arxiv.org/abs/2303.07386).

Let $U_i(t,s)$ be the actual propagator after the initial pulse. Put

$$
A(s)=U_0(s,0)L V(s)^\dagger,\qquad
B(s)=U_1(T,s)^\dagger(E-I/2)U_1(T,s),\qquad Y=P B(s).
$$

The equation for $A$ uses the idle commutator plus the actual change on the left. Initially $A=L$. The backward observable starts with norm at most $1/2$. Therefore

```math
\|P A\|_\omega\le e^{-mz+4Js\sinh z},\qquad
\|Y\|_\omega\le \tfrac12 e^{-mz+4J(T-s)\sinh z}.
```

The omitted prefixes commute with $D$. Also $`\|[D,A]\|_\omega\le2\delta\|PA\|_\omega`$ because $[D,\omega]=0$.

## 3. The part visible on a silent background

Let $C$ be the difference of the two final effects transported back to the initial instant, including $L$, in the order zero minus one. It is Hermitian with norm at most one. Let $\mathcal M$ be the commutant of all $D_s$ and $C_0$ the trace-preserving conditional expectation of $C$ onto $\mathcal M$. In finite dimensions this projection can be obtained by averaging conjugations by the unitaries of the commutant of $\mathcal M$. It preserves positivity and identity, is self-adjoint for the trace pairing, and allows factors from $\mathcal M$ to pass through it. In particular

```math
\mathrm{Tr}\,\rho C_0=\mathrm{Tr}\,\rho C,\quad
-I\le C_0\le I,\quad [C_0,\omega]=0 .
```

Here $\rho,\omega\in\mathcal M$ and $[C,\omega]=0$. Let $W$ be the spectral sign of $C_0$ with zero on its kernel. Then $W\in\mathcal M$, $`\|W\|\le1`$ and $[W,\omega]=0$. We need to bound $`q=\mathrm{Tr}\,\omega |C_0|=\mathrm{Tr}\,\omega W C`$. It suffices to propagate the signed test matrix $\omega W$.

Differentiate the pairing between the actual forward state of model zero and the backward observable of model one. The common controls cancel. Up to a factor of modulus one the integrated trace uses

```math
\mathrm{Tr}\,\omega W_s A^\dagger [Y,D] A,\qquad W_s=V(s) W V(s)^\dagger.
```

We used $[B-Y,D]=0$. Because $[\omega W_s,D]=0$ we can subtract $[A^\dagger Y A,D]$ inside this pairing. The remainder is exactly

$$
A^\dagger Y [D,A]+[D,A^\dagger]Y A.
$$

This cancellation is [checked in Lean](ReturnBudget.lean). In the first trace cyclically move $[D,A]$ to the front and past $\omega$. In the second move $A$ to the front and past $\omega$. All factors except possibly $Y$ commute with $\omega$. Cauchy–Schwarz thus bounds each trace by $`\|Y\|_\omega\|[D,A]\|_\omega`$, using unitarity of $A$, the contraction $W_s$ and equality of weighted adjoint norms for operators commuting with the weight. This argument never assumes $Y$ is Hermitian. Integrate the product of the two estimates to get $q\le b$.

Finally $|C_0|$ is an effect. Its probability on $\rho$ is $p\ge c$. Apply [data processing for quantum relative entropy](https://arxiv.org/abs/2208.12194) to this two-outcome measurement. For $`0<q<1`$,

$$
K\ge D_{\rm bin}(p\Vert q)\ge p\log(1/q)-\log 2.
$$

The last inequality drops a nonnegative term and bounds the binary entropy. If $q=0$ faithfulness gives $C_0=0$. When $c>b$, binary relative entropy is increasing in its first argument and decreasing in its second throughout the relevant region, yielding the stronger form. The [Lean file](ReturnBudget.lean) proves the final scalar price given the probability and data processing premises. The operator estimates remain written derivations.

## 4. Let the available operations specify what counts

Generate a unital star algebra $\mathcal A$ from the two total idle Hamiltonians at all times, the counted crossing terms, the controls, $L$ and $E$. It contains $D_s$ and $C$. Let $\mathcal Z$ be its centre. Write $\mathbb E$ for trace-preserving conditional expectation with the indicated range. Set

$$
\rho=\mathbb E_{\mathcal A}\sigma,\qquad
\omega_0=\mathbb E_{\mathcal Z}\sigma,\qquad
K=S(\omega_0)-S(\rho).
$$

The compressed input is still silent since $D_s\in\mathcal A$ and expectation passes factors in the algebra. It gives exactly the same measured probabilities. The central state commutes with every required operation. For nonfaithful $\omega_0$ use $(1-\epsilon)\omega_0+\epsilon I/N$ in the proof and then take the limit. A zero-weight central block has zero weight in $\rho$. Pairing $\log\omega_0$ with $\rho$ on the remaining support gives the same trace as pairing it with $\omega_0$. Hence $D(\rho\Vert\omega_0)=K$.

Decompose $\mathcal A$ as a direct sum of full matrix algebras of sizes $n_j$, each acting trivially on its multiplicity space. If sector $j$ has mass $\pi_j$ and reduced density $\rho_j$ on its matrix factor, then

$$
K=\sum_{\pi_j>0}\pi_j(\log n_j-S(\rho_j)).
$$

Purely classical preferences between these sectors and the organisation of unused multiplicity spaces cost nothing in this bound. A central label alone cannot produce a switch contrast here. The bound charges departures from the uniform state **within** each active sector. This is a measure of distinguishability relative to the specified operations. Without further assumptions it is neither heat nor a minimum work bill. Different choices of counted cuts can change both $m$ and the algebra.

For example, replace each spin by two qubits and use only the two states of single occupancy as the logical spin. Extend logical Pauli operators by zero on other occupancies and preserve all site occupancies. A state uniform on the selected sector has an extensive deficit relative to the full tensor trace. That deficit alone costs zero in section 4. A pure lab ancilla can supply a single logical polarisation while the bulk remains uniform in the sector. A clock and pointer can be included.

An independently calibrated low-cost silent preparation and a repeatable contrast above the finite bound would contradict at least one model ingredient or the derivation. Application requires the coupling limits, the cut structure, the allowable initial states, the complete controls and an account of unattended sources. Local quiet alone cannot establish global silence. The [counterexample](../Failure/Counterexample.md) explains why substituting the actual stationary density for the comparison weight fails.
