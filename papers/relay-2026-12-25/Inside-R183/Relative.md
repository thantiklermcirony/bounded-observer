# A clock with no changing local readings

**Daniel John Murray · Bounded Observer · R183 · Working theorem**

[Guide](README.md) · [Approaching the limit](Product.md) · [Entanglement away from the minimum](Coherence.md) · [Finite test](Witness.md) · [Checks](Checks.md)

What happens to the energy bound for a delayed reversal when the reference must also be physical? If the pulse conserves the same energy that generates the common passage of time, **delaying everything together cannot give an order signal at all**. A relative delay remains meaningful. Including both systems doubles the minimum energy. At equality the clock can be a correlation between two systems whose separate states do not change.

This is an exact result for the assumptions below. The delay is a controllable relative phase shift. Its mechanism and the register still need a physical implementation.

## 1. One conservation law, two ways of delaying

Let systems $A,R$ have self-adjoint Hamiltonians $H_A,H_R$, bounded below. Subtract each lower spectral bound. Use tensor identities implicitly, so $H=H_A+H_R\ge0$. Write
$$
 W=e^{-i\tau H_A/\hbar},\qquad F=e^{-i\tau H_R/\hbar},\qquad U=WF
$$
for $\tau>0$. A fixed unitary pulse $S$ commutes with the spectral projections of $H$. There is no assumption of separate energy conservation. The initial density operator $\rho$ is common to both histories. Compare $W^j S$ with $SW^j$ coherently at a phase reference for which the zero-wait output is constructive. The other output has probability

```math
 P_j=\tfrac14\|(W^j S-SW^j)\sqrt\rho\|_{\rm HS}^2 .                     \tag{1}
```

Replacing $W$ by $U$ gives zero for every input and every wait. But $W=UF^{-1}$ and $U$ commutes with $S$. Hence
$$
 W^jS-SW^j=U^j(F^{-j}S-SF^{-j}).
$$
**The same measured numbers** come from shifting $A$ forward relative to $R$ or shifting $R$ back relative to $A$. The second description is an algebraic identity. An experiment need not reverse the reference.

Two global schedules with identical total common time and different placements of the same pulse cannot implement (1) by placement alone. The logical delay requires a difference in accumulated local phases. Both $S$ and $W$ conserve total energy, so (1) can be posed using only energy-preserving operations.

## 2. A sharp price for the initial state

Fix an integer $d\ge2$. Assume $P_j=0$ for $`1\le j<d`$ and $P_d=1$. Put $n=d+1$, $\delta=2\pi\hbar/(n\tau)$. Then
$$
 \boxed{\mathrm{tr}(\rho H)\ \ge\ d\delta
       =\frac{2\pi\hbar}{\tau}\frac{d}{d+1}.}                        \tag{2}
$$

This bound is on **initial total energy above the separate floors**, stronger than a bound requiring a measurement of the apparatus after an unspecified pulse. We first give the proof in a form independent of the previous paper.

Write $X=\sqrt\rho$ and $Z_j=(W^j X,W^j SX)/\sqrt2$ in a doubled Hilbert–Schmidt space. The self-adjoint involution $(a,b)\mapsto(S^\dagger b,Sa)$ has negative projection probability $P_j$ on $Z_j$. Thus $Z_d$ is orthogonal to every preceding vector through $Z_0$. Translating both indices preserves all pairings. This forces the first $d$ nonconstant Fourier moments of the occupied $W$ phases to vanish for the state
$$
 \sigma=(\rho+S\rho S^\dagger)/2 .
$$
Using the identity in §1 gives the same zeros for $F^{-1}$ and hence for $F$ by conjugation. Thus **both** marginal energy distributions of $\sigma$ satisfy

```math
 \int e^{-ij\tau E/\hbar}\,d\nu(E)=0,\qquad 1\le j\le d.
```

Here is the energy step, a version of the speed bounds for [distinct quantum states](https://arxiv.org/abs/quant-ph/9710043). Reduce $\tau E/\hbar$ modulo $2\pi$ into $[0,2\pi)$, lowering its mean or leaving it unchanged. Interpolate the function $x$ on the phases $2\pi j/n$ for $`0\le j<n`$ by a real trigonometric polynomial $T$ of degree at most $d$, matching its derivative at all nodes except zero. These $2d+1$ conditions determine $T$, since a nonzero homogeneous solution would have more than $2d$ roots counting multiplicity. The derivative of $x-T(x)$ has its $d$ specified zeros and a zero in each of the $d$ intervening gaps. Its mean is 1, so it cannot vanish identically. Those $2d$ roots exhaust its degree bound and are simple. The difference has no extra zeros by Rolle's theorem. At the positive nodes it touches zero without crossing, and at $2\pi$ it is positive. Thus $T(x)\le x$.

The moment zeros force the mean of $T$ to equal its mean on the uniform grid, $\pi d/n$. Each marginal energy mean is therefore at least $d\delta/2$. Add the inequalities and use conservation of $H$ by $S$. Equality requires the energies in each marginal to lie at $0,\delta,\ldots,d\delta$, with uniform probabilities by the finite Fourier transform. No unobserved higher multiple of the period can contribute at equality.

## 3. Why every minimizing state carries its time relationally

Exact probabilities at zero or one apply vector by vector on the support of $\rho$. For each early index the operator $W^j S-SW^j$ annihilates that support. At the final index $W^d S+SW^d$ annihilates it, by the parallelogram identity. All these operators commute with the total energy projections. Thus **any nonzero energy slice of any vector in the support**, normalized separately, still gives the same perfect pattern. Each such slice satisfies (2). In particular the support has no component below $d\delta$. A state attaining equality lies entirely at total energy $d\delta$. This also excludes equality without an eigenspace at that energy.

Let $\psi$ be any unit vector in the support of a minimizing state. It too attains (2). Its components can only have local energies
$$
 (j\delta,(d-j)\delta),\qquad j=0,\ldots,d,
$$
since the marginal grid requirement on its equal mixture with $S\psi$ holds separately as a support condition on both vectors. For $`1\le k<d`$ the early relation gives $\langle\psi,W^k\psi\rangle=\langle S\psi,W^k S\psi\rangle$. Their sum is zero by the moment argument, so each vanishes. Index $d=n-1$ follows by conjugating the first moment since the phases are on the grid. This uses $d\ge2$. Thus **each** vector has equal probability $1/n$ on all $n$ complementary energy pairs.

Polarizing the moment zeros on the initial support shows that the spaces $`W^j\mathrm{supp}\,\rho`$ are pairwise orthogonal for $`0\le j<n`$, and $W^n$ returns this support pointwise. Nevertheless the single-system states are constant under these steps. Indeed tracing out $R$ removes coherences between different $A$ energies, because they are paired with orthogonal $R$ energies. A common energy within a degenerate block acquires just a scalar phase. The $R$ marginal cannot change under any $A$-only unitary. The joint stages can be distinguished by projections within a single total-energy eigenspace, so a readout can commute with total energy.

For each pure $\psi$ the reduced state is block diagonal with $n$ blocks of weight $1/n$. Its entropy in bits is at least $\log_2 n$, with equality if each occupied block is pure. For a mixed minimizing state almost every vector in any pure-state ensemble lies in its support, so this bound applies to the infimum of average pure entanglement over such ensembles. In the nondegenerate case, every pure vector is maximally entangled across these $n$ energy levels. There can be only one support dimension in that case, since any two independent vectors have a nonzero combination vanishing at one level. The energy basis and allowed tensor split are part of the premises.

## 4. A realization with no absolute-time signal

Take two $n$-level systems with the displayed grids and prepare
$$
 \psi=\frac1{\sqrt n}\sum_{j=0}^d |j,d-j\rangle,\qquad
 S=I-2|W^d\psi\rangle\langle W^d\psi|.
$$
The orbit $W^k\psi$ is an orthonormal Fourier basis of the central energy space for $`0\le k<n`$. The pulse commutes with $H$ since the reflected direction has definite total energy. It fixes all earlier stages and reverses the last. This proves attainability of (2) with pure entanglement $\log_2 n$ bits. The same formula gives a measurement by assigning a pointer to the mutually orthogonal stages using a degenerate register. Implementing that controlled readout by a specific local force is a further task.

This is a relative phase experiment. The state is stationary under common physical time. The pulse is a joint reflection, which we have allowed as a control. The clock does not start advancing simply because an outside observer waits. With equal local rates and no relative phase operation, every output in (1) is zero. A relative rate difference, a different path or a controlled phase gate would have to be justified in a physical realization.

## 5. Can the clock have been prepared independently?

Here is a short way to see the obstacle. For a pure product input let $a,r$ be the lower edges of its occupied local energy distributions. For each $\epsilon>0$ there is positive probability in the total interval $[a+r,a+r+\epsilon)$, by the product law and the definition of the two edges. The normalized projection onto that interval would still give the perfect pattern by §3. Its $A$ energies are confined to $[a,a+\epsilon)$, even though the pulse may redistribute energy.

For that projected input, the first moment vanishes by the doubled-space argument and the first early relation, independently of whether (2) is saturated. Yet if $\tau\epsilon/\hbar<\pi$ the phases are in an open semicircle. Rotating its midpoint to 1 makes their mean have strictly positive real part. This is a contradiction.

[Product](Product.md) strengthens the exclusion to the trace-norm closure of classically mixed product states. It also constructs finite independent preparations that get arbitrarily close. Thus high visibility by itself is inconclusive at any fixed nonzero tolerance. The [finite test](Witness.md) adds a measurement of the initial energy distribution and specifies a failure rate below which the separable model can be rejected statistically.

## 6. Relation to earlier work

Internal time in a stationary quantum state has an established history. [Page and Wootters (1983)](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.27.2885) described dynamics conditioned on internal readings. [Moreva and collaborators](https://arxiv.org/abs/1310.4691) illustrated that idea using entangled photon polarizations. The mean-energy argument in §2 belongs to the family of speed limits studied by [Margolus and Levitin](https://arxiv.org/abs/quant-ph/9710043).

The question here runs in the opposite direction from designing a clock state. Given a particular order signal, what does energy conservation force about the preparation? The earlier experiments do not establish this pattern, its energy bound or the proposed test. No claim of priority depends on these comparisons.

## 7. How to read the diagram and the record

Let $\omega=e^{-2\pi i/n}$ and write $|x\rangle_{\rm ph}=n^{-1/2}\sum_a\omega^{xa}|a\rangle$ for a local phase basis. On the state $W^j\psi$ of §4 the amplitude at labels $(x,y)$ is
$$
 n^{-3/2}\omega^{-yd}\sum_{a=0}^d\omega^{(j-x+y)a}.
$$
The joint probability is $1/n$ if $x-y=j$ modulo $n$, and zero otherwise. A common shift changes only the overall phase. Erasing the coherences between the complementary energy pairs gives a uniform mixture on the central eigenspace, with all local phase pairs equally likely. For this mixture, comparing the two orders gives $2/n$ for each nonzero delay modulo $n$ and zero for a full period. Indeed the squared Hilbert–Schmidt norm of the difference of the two rank-one projectors onto the original and shifted reflected vectors is two when those vectors are orthogonal. The factor $1/n$ comes from the mixture. [Try these controls](index.html).

The local phase basis is a description of the plot. A device obeying the conservation law need not perform two absolute phase measurements. On the central subspace the grouped effect for difference $j$ is the projection $Q_j=|W^j\psi\rangle\langle W^j\psi|$, since it gives deterministic and distinct answers on that orthonormal basis.

To store this difference, give a register $n$ degenerate states and let $L$ be their cyclic shift. With $Q=\sum_j Q_j$ the joint unitary
$$
 V=(I-Q)\otimes I+\sum_{j=0}^{n-1}Q_j\otimes L^j
$$
commutes with the total energy. The mutually orthogonal blocks make it unitary. Starting in register state zero it copies $j$ on the indicated orbit without changing the pair. Conversely any unitary that writes these $n$ distinct values as perfectly readable register states needs register dimension at least $n$. This counts a record of the full stage. The binary order output alone needs only a two-outcome readout.

For the binary test a degenerate control qubit can start in $|+\rangle$. Apply $W^j S$ on branch zero and $SW^j$ on branch one and read in the plus/minus basis. All blocks preserve the energy. The minus component is precisely half the difference of the two histories, giving (1). Neither construction specifies how a device schedules its own gates or resets its register.
