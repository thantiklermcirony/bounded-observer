# Preparing the reference and paying for the previous record

**Bounded Observer R569 · Conditional written proof for independent review**  
[Slow return](Decay.md) · [Paired comparison](Mirror.md) · [Message protocol](Stream.md) · [Numerical checks](blank.py) · [Output](blank.txt)

The matched state of [R568](../Draft-R568/Reference.md) can itself be a target of a controlled experiment. The construction below works without measuring any of the five matrices. It places a precise limit on the idea of resetting the observer from inside.

## 1. Resources and result

Use the original determinant-weighted ensemble of [R566](../Draft-R566/Fluctuations.md) on the baseline path $\beta=q^{96}$ and set $D=\sqrt{\beta/q}$. Assume the concentration and comparison estimates used in [Decay §§4–5](Decay.md). The reader has a $q$-level home register $S$ and a conjugate register $R$. The input on the pair is arbitrary, even entangled with another system. Allowed actions are reversible door words on $S$, paired words on $SR$, and coherent routing, reflections and computation on clean controls. The gates are stable throughout. The reader need not have an address for any individual basis state of $S$.

**Preparation theorem.** With probability tending to one over the doors there is a uniform-in-input protocol, independent of the realized tuple, preparing

$$
 \Omega=q^{-1/2}\sum_x |x,\bar x\rangle
$$

to vanishing vector error, with the entire old quantum state transferred by an isometry into the controls. The vector comparison includes a purification. A deterministic version uses $O(\log q)$ clean qubits and $O(q D\log q)$ door calls. A version with a public randomly sampled table uses $2\log_2 q+O(\log\log q)$ clean qubits carrying the previous state, with high probability over the table as well. Additional scratch for the reflection can be logarithmic in $\log q$ and returned clean to vanishing error. Classical programs, route counters and control gates are separate costs. Constants require a lower bound for the expansion established below.

This gives the leading minimum for the **output space carrying the old state**. Starting with the maximally mixed pair and a pure control of dimension $r$, any unitary followed by ignoring that control gives probability at most $r/q^2$ for the matched projector. Indeed the joint state's largest eigenvalue is $1/q^2$ and the success projector has rank $r$. Count every discarded environment as part of the control. No closed unitary on the pair alone can perform the reset. If only simultaneous paired words are allowed even with controls, the projection onto $\Omega$ commutes with every operation and its weight is invariant. One-sided routing is essential in this hardware model.

## 2. A constant gap from long routes

Write $V_i=U_i U_5^\dagger$ and $F_j=D\nabla_j S_{\rm ring}$ for the five left-frame ring scores. The joint estimate of Decay, before paying for each score in elementary calls, says that with high probability

```math
 \|F_j\|_{\rm op}\le K,\qquad
 c\|T-\tau_q(T)I\|_F^2
 \le\sum_{i=1}^4\|[V_i,T]\|_F^2+\sum_{j=1}^5\|[F_j,T]\|_F^2
```

for **every** complex $T$. Here $\tau_q=\mathrm{tr}/q$. Fix $`0<u<\pi/(2K)`$. In a score eigenbasis,

```math
 \|[e^{iuF_j},T]\|_F\ge(2u/\pi)\|[F_j,T]\|_F .
```

Replace the five exponentials by the actual closed words of [Pulse §§2,5](../Draft-R567/Pulse.md), with the single unrestricted tangent insertion described in [Orbit §3](Orbit.md). Each uses $O(D)$ calls. Its $o(1)$ operator error costs $`o(1)\|T-\tau_q(T)I\|_F`$ in the commutator. The inequality therefore survives with a smaller positive constant. This substitution is made once, in the gap proof. Use these exact compiled unitaries and their exact inverses in all later repetitions.

Call the four trips and five compiled pulses $B_1,\ldots,B_9$. Define a lazy reversible channel

```math
 \mathcal E=\tfrac12\,\mathrm{id}+
 \tfrac1{36}\sum_{j=1}^9(\mathrm{Ad}_{B_j}+\mathrm{Ad}_{B_j^\dagger}).
```

Its matrix on Hilbert–Schmidt space has spectrum in $[0,1]$. The energy of $T$ is $`\sum_j\|[B_j,T]\|_F^2/36`$. Thus for $\Pi(T)=\tau_q(T)I$ there is a fixed $\rho<1$ with $`\|\mathcal E-\Pi\|_{2\to2}\le\rho`$. In quantum information language these compiled routes form a bounded-degree **quantum expander**. The elementary hidden returns alone have gap of order $D^{-2}$. Pricing the compiled calls is crucial. General context on expanders is in [Hastings](https://arxiv.org/abs/0706.0556).

There is also a scale obstruction. For a unit traceless slow eigenmatrix of the elementary return, each $V_i$ and inverse has commutator norm $O(D^{-1})$ by the Dirichlet identity. A word of length $l$ in those trips has commutator norm $O(l/D)$. Any mixture of such conjugations supported on $l=o(D)$ has norm $1-o(1)$ or greater on the traceless subspace, by testing this vector. It cannot have a fixed contraction there. The order $D$ is sharp for this particular compilation task.

## 3. A route frame

Set $P=|\Omega\rangle\langle\Omega|$. A random word $W$ of $k$ independent channel letters has

```math
 H=\mathbb E_W (W^\dagger\otimes I)P(W\otimes I)
  =(\mathcal E^k\otimes\mathrm{id})(P),\qquad
 \|H-I/q^2\|_{\rm op}\le \rho^k .
```

The last inequality follows in Frobenius norm by tensoring with the identity operator on Hilbert–Schmidt space, and $`\|P\|_F=1`$. Choose $k=O(\log q)$ so $\rho^k\le q^{-6}$. The distribution is exact using 36 equally likely labels per letter. It has a coherent controller of $O(\log q)$ qubits.

Alternatively sample a table of $N=\lceil q^2(\log q)^4\rceil$ independent such words. With probability tending to one its uniform average $H_N$ obeys

```math
 \|q^2 H_N-I\|_{\rm op}=O(1/\log q).
```

Indeed each term is an independent positive rank-one projection bounded by identity. The two [matrix Chernoff inequalities of Tropp](https://arxiv.org/abs/1004.4389) at relative error $1/\log q$ bound the two tails together by $2q^2\exp(-c'N/(q^2\log^2 q))$. Only a label of $\lceil\log_2 N\rceil$ qubits need be in coherent superposition. This version assumes access to the precomputed classical table through reversible selection. It need not be fast in classical gates. Each controlled letter can always be selected by a fixed list of conditional calls, with controls computed reversibly from the label. Controlled identity waits and padding are assumed.

## 4. The reversible transfer

Let $p_w$ be either route distribution. From a clean label, a unitary $A$ prepares $\sum_w\sqrt{p_w}|w\rangle(W_w\otimes I)|\psi\rangle$. The good subspace has pair $\Omega$ and arbitrary label. Its block from the clean input, identifying the good subspace with the labels, is

$$
 B|\psi\rangle=\sum_w \sqrt{p_w}|w\rangle
     \langle\Omega|(W_w\otimes I)|\psi\rangle,\qquad
 B^\dagger B=H\quad\text{or}\quad H_N .
$$

Every singular value is $(1+o(1))/q$. Write $B=J|B|$ with $J$ isometric. Reflect about the image of the clean input subspace using $A(2P_{\rm clean}-I)A^\dagger$. Alternate with a sign on the good subspace. For each right singular vector, the prepared state makes angle $\arcsin s$ with the bad subspace toward its good left singular vector. Two reflections rotate this two-dimensional plane by $2\arcsin s$ toward good. Distinct such planes are orthogonal by diagonalization of $B^\dagger B$ and normalization of the prepared states. This is the elementary [amplitude amplification](https://arxiv.org/abs/quant-ph/0005055) form of [singular value transformation](https://arxiv.org/abs/1806.01838).

Choose the number of pairs of reflections nearest $\pi q/4-1/2$. Then $(2j+1)\arcsin s=\pi/2+o(1)$ uniformly. Hence the whole circuit on the clean input is within $o(1)$ in operator norm of $|\psi\rangle\mapsto J|\psi\rangle\otimes\Omega$. This norm estimate survives an arbitrary passive extension. The label encodes the old pair. Applying the inverse with the same doors can restore it. Discarding the label would discard the old information.

**Implementing the sign.** [Mirror](Mirror.md) gives one option using elementary paired returns. A second option uses the compiled channel of §2 and makes the scratch size transparent. Coherently select its paired letters $W\otimes\bar W$ and unprepare the constant-size selector. The clean-to-clean block is the matrix of $\mathcal E$ under vectorization. To obtain its $`l`$th power, use a clean flag and $l$ initially unused failure sectors, each of constant dimension. At step $j$ act only on the clean and $`j`$th failure sectors with this same unitary. Earlier failures remain there. The clean block is exactly $\mathcal E^l$. These sectors are a direct sum and require only $O(\log(l+1))$ qubits. Both conjugate and one-sided routes have been assumed available.

Reverse this computation after flipping the sign on the clean sector. On initialized scratch it acts exactly as minus identity on $\Omega$ and differs from identity on its orthogonal complement by at most $2\rho^l$ in vector norm, including scratch leakage. Choose $l=O(\log q)$ large enough for $2\rho^l\le q^{-4}$. Reuse the scratch. Telescoping against the ideal clean-scratch trajectory bounds the total extra error by $O(q^{-3})$. Thus the protocol costs $O(qD\log q)$ physical door calls in this convention.

## 5. What the same channel does to a record

A random choice left unrecorded on just one member of a matched pair produces $H$ as a state. At the above length this is within trace norm $q\rho^k$ of $I/q^2$. A coherent choice makes the **same sum** the success operator in a reversible transfer. These are two experimental uses of the same words. They differ in access to the path label. If every path record is lost, access to the two original registers alone cannot reverse the corresponding loss for all inputs.

For a measured comparison at any finite $q$, the success probability of a one-pass test on input $\psi$ is $\langle\psi|H|\psi\rangle$. The exact ideal success after $j$ amplification pairs lies between the smallest and largest of $\sin^2((2j+1)\arcsin\sqrt{\lambda_i(H)})$. These predictions can be checked from the channel independently of the controller. [The script](blank.py) tests a full controller, the clean reflection, a reference entangled to the input, the failure sectors and the numerical spectral estimate. The examples are small constructed matrices. No equilibrium sampling, empirical verification or physical origin for a supply of clean controls is implied.
