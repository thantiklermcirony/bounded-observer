# How much phase information can one qubit retain?

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Conditional results for review**

[Phase experiment](Marker.md) · [Resonant record](One.md) · [Calculations](screen.py) · [Output](screen.txt)

A single retained qubit can match three independent partners in the phase experiment if the preparation is allowed to break time-translation symmetry. Under joint stationarity no choice of its energy gap improves on one resonant partner. Both results allow the receiver arbitrary joint access to all outgoing carriers and the retained record.

## 1. What is held fixed

Use [Marker](Marker.md) with $n\ge1$ useful later carriers, each with gap $\Delta>0$. Their joint marginal is exactly the product of $\tau=\mathrm{diag}(1-p,p)$, $0\le p\le1/2$. The odd intervening inputs are independent and unmarked. The unknown signal and the initial device memory are each independent of the tape and its side record. Only the record $R$ of dimension $D$ and the outgoing carriers are available for recovery. The system used to purify the preparation stays inaccessible.

Write $\Omega$ for the initial tape and record state. For a tape word $x$ of excitation number $j$ its probability is $w_j=p^j(1-p)^{n-j}$. Put $g_j=\binom nj$, $q=p/(1-p)$ and let $P_e,P_o$ project on even and odd tape parity. From Marker,

```math
 F=\tfrac12+\|P_e\Omega P_o\|_1
 \le\tfrac12+\sqrt{\pi_e\pi_o},\qquad
 \pi_{e,o}=\tfrac12(1\pm(1-2p)^n).
```

Here $F$ is the optimal entanglement fidelity. At $p=0$ the tape is pure, has no correlations with the record, and $F=1/2$. Take $p>0$ below.

An exact purification has the form

```math
 |\Psi\rangle=\sum_x\sqrt{w_{|x|}}\,|x\rangle |u_x\rangle_{RE}
```

where the $u_x$ are orthonormal because the tape marginal is diagonal. Let $\Psi_e,\Psi_o$ be the normalized parity components. **The upper bound is attained exactly when their reduced states on $E$ agree.** Indeed trace-norm duality gives

```math
 \frac{\|P_e\Omega P_o\|_1}{\sqrt{\pi_e\pi_o}}=
 \max_U|\langle\Psi_o|(U\otimes I_E)|\Psi_e\rangle|
```

over unitaries on tape and record. Equality requires the two vectors to coincide up to an accessible unitary and phase. Conversely when their environment marginals coincide, use a common eigenbasis on $E$ in the two Schmidt expansions. The corresponding orthonormal families on the accessible side can be mapped to each other by a unitary. This proves the criterion.

## 2. A stationary qubit with any gap

Require $[\Omega,H_T+H_R]=0$, with identities implicit and $H_T$ the tape excitation energy. A cross term between different tape parities needs a record gap equal to $l\Delta$ for a positive odd integer $l\le n$. Otherwise $F=1/2$. For a qubit with such a gap,
$$
 F\le \tfrac12+\frac{q^{l/2}}{1+q^l}\le\tfrac12+\sqrt{p(1-p)}.
$$

To see this, the two diagonal blocks on tape level $j$ add to $w_j I$. Diagonalize them together. Each off-diagonal block connects level $j$ with excited record to level $j+l$ with ground record. Positivity and the matching bound of [One section 1](One.md) bound its trace norm by pairing decreasing eigenvalues and summing the square roots of their products. Each vertex has at most one predecessor and one successor. On each resulting path the available weight steps down by a factor $q^l$. If $u,v$ are the sums of available weights at alternate positions starting with $u$, then $v\le q^l u$. Cauchy–Schwarz bounds the path contribution by $\sqrt{uv}$ since the incident allocations sum to at most the available weight. This is at most $(u+v)q^{l/2}/(1+q^l)$. Sum the paths and use monotonicity of $\sqrt y/(1+y)$ on $[0,1]$. A single resonant quantum partner attains the overall optimum. The first inequality need not be tight at an arbitrary gap.

## 3. A stationary record with many energy levels

Let $d_r$ be the multiplicity of record energy $r$. Define

```math
 K=\sum_{\substack{r-s=l\Delta\\l\text{ positive odd},\ l\le n}}
 d_r d_s q^l\,\Pr\{\mathrm{Bin}(n,p)\le n-l\}.
```

The sum runs over actual pairs of record energies. Then

```math
 \boxed{F\le\tfrac12+\sqrt{v(1-v)},\qquad
 v=\min\{K,1/2\},\qquad K\le\lfloor D^2/4\rfloor q.} \tag{1}
```

One may also take the smaller of this and the general parity bound. Equation (1) is useful for small excited-state populations. It allows degeneracies, unequal gaps and correlations extending through the entire tape.

**Proof.** Purify $\Omega$ separately in each total-energy shell by giving distinct shells orthogonal environment spaces $E_h$. This is possible by diagonalizing each positive block. In the expansion of section 1, a tape word of weight $j$ and record energy $r$ then has its purification component in $R_r\otimes E_h$ for $h=j\Delta+r$. Let $X_{h,j}$ be the sum, over words of weight $j$, of the environment marginals of those components of $u_x$, before multiplying by $w_j$. A missing level gives zero. Then

```math
 0\le X_{h,j}\le d_r I,\qquad
 \mathrm{rank}\,X_{h,j}\le d_r g_j.
```

Indeed the sum of the projectors onto the orthonormal $u_x$ of that weight is bounded by identity. Compress to $R_r\otimes E_h$ and trace over $R_r$ to obtain the first estimate. Each component has Schmidt rank at most $d_r$, giving the second.

Within $E_h$ take the increasing spans of the ranges of $X_{h,0},\ldots,X_{h,j}$. At each $j$ add an orthonormal basis for the new directions, at most $d_r g_j$ vectors. For each vector $e$ first added at $j$, the conditional unnormalized tape and record vector $\langle e|\Psi\rangle$ has no terms of weight below $j$. Call the parity of $j$ primary for that vector. The weight of its other parity is at most

```math
 \sum_{\substack{l>0\ {\rm odd}\\j+l\le n}} w_{j+l} d_{r-l\Delta}.
```

This follows by evaluating the diagonal entries of the higher $X$ blocks at $e$. Multiplying by the number of new directions and summing gives total other-parity weight $v'\le K$ since $w_{j+l}=q^l w_j$ and $\sum_{j=0}^{n-l}g_j w_j$ is the stated binomial probability.

Tracing out $E$ sums the outer products of the conditional vectors. By the triangle inequality each contributes at most the product of the norms of its two parity parts to the cross norm. Cauchy–Schwarz bounds the sum by $\sqrt{v'(1-v')}$. Interchanging which parity is primary from one vector to the next preserves this argument. The claim follows. To bound $K$, group record energies by equality modulo $\Delta$. Within each group, even and odd integer offsets from one chosen level define two classes. Every term in $K$ connects opposite classes. Their pooled multiplicities sum to $D$, so at most $\lfloor D^2/4\rfloor$ pairs, counting multiplicity, can contribute. Every weight is at most $q$.

**The leading low-temperature coefficient is attainable.** Take $D=a+b$ with positive $a,b$ as equal as possible. Use adjacent record levels of multiplicities $a$ on top and $b$ below. Assume $n\ge ab$. Pick $ab$ different one-excitation words $x_{ij}$ and prepare the following part of a purification,
$$
 \sqrt{w_0/a}\sum_{i=1}^a |0^n\rangle |{\rm high},i\rangle |i\rangle_E
 +\sqrt{w_1}\sum_{i=1}^a\sum_{j=1}^b
       |x_{ij}\rangle |{\rm low},j\rangle |i\rangle_E .
$$
Give every remaining tape word its required amplitude, one definite record energy state and its own orthogonal environment label. Tracing out the environment leaves only coherences within fixed total energy. The normalized purification columns are orthogonal. Each of the first $a$ environment labels contributes a cross block of singular value $\sqrt{b w_0 w_1/a}$ on disjoint rows and columns. Hence $`F-1/2=\sqrt{ab\,w_0w_1}`$. For fixed $n$ the ratio to $\sqrt{\lfloor D^2/4\rfloor q}$ tends to one as $p$ decreases to zero.

## 4. A single unrestricted qubit attains the three-partner ceiling

Drop stationarity. Give the receiver one record qubit $R$ for three useful carriers. The following **pure encoding into $R$ and a discarded environment** attains
$$
 \boxed{F=\tfrac12+\sqrt{\pi_e\pi_o}=\tfrac12(1+\sqrt{1-(1-2p)^6}).}
$$
Only the joint state with the discarded environment is pure. For $p>0$ the tape has rank eight, so a pure state of the tape and one record qubit alone would be impossible.

Use two environment qubits $A,B$ and an orthonormal Bell basis $b_0,\ldots,b_3$ of $R,A$. In the table $b_i|j\rangle$ denotes $b_i\otimes|j\rangle_B$. Let $x_i$ be the three one-excitation words, and $\bar x_i$ their bitwise complements. Define signs $s_1=1,s_2=-1$. Write $y=q^2$ and take $\theta\in[0,\pi/2]$ with
$$
 \sin^2\theta=\frac{4y}{1+6y+y^2}.
$$
The following columns $u_x$ are orthonormal by two ordinary rotations. Use the amplitudes of section 1.

| Tape word | Prepared column in $R,A,B$ |
| --- | --- |
| $000$ | $b_0|0\rangle$ |
| $111$ | $b_0|1\rangle$ |
| $x_i$ for $i=1,2$ | $`b_i(\cos\theta\,|0\rangle+s_i\sin\theta\,|1\rangle)`$ |
| $\bar x_i$ for $i=1,2$ | $`b_i(-s_i\sin\theta\,|0\rangle+\cos\theta\,|1\rangle)`$ |
| $x_3$ | $b_3|0\rangle$ |
| $\bar x_3$ | $b_3|1\rangle$ |

**Verification.** For each normalized parity component, tracing out the tape drops the cross terms between different words. Tracing out $R$ leaves $I_A/2$ from each Bell state. The two opposite signs cancel the off-diagonal terms on $B$ within each parity separately. On even parity the normalized probabilities of the vacuum and each double excitation are $1/(1+3y)$ and $y/(1+3y)$. On odd parity each single excitation has probability $1/(3+y)$ and the triple has $y/(3+y)$. The probabilities of flag zero on $B$ are therefore
$$
 \frac{1+2y\sin^2\theta}{1+3y}
 =\frac{3-2\sin^2\theta}{3+y}
 =\frac{1+3y}{1+6y+y^2}.
$$
The two environment marginals coincide exactly. Section 1 proves optimality. No information from $A,B$ is available for decoding. The four-dimensional discarded environment is also minimal for a pure preparation since $8\le\dim R\dim E$.

At $p=0.1$ the best stationary qubit gives $0.8$. This unrestricted preparation gives about $0.9295$. For $`0<p<1/2`$ it strictly exceeds the stationary bound for **every** qubit energy spectrum. Generating and reading such coherence can require an external phase reference. The equality concerns this phase decision problem alone. It does not preserve the full joint state of three independent partners.

## 5. A limitation even with an external phase reference

For general $D,n$, the vacuum purification column $u_{0^n}$ has support on an environment subspace of dimension at most $D$. Call its projector $Q$. The normalized even environment state places probability at least $u=w_0/\pi_e$ in $Q$. The odd environment probability in $Q$ is at most $v=\min(1,(D^2-1)w_1/\pi_o)$. Indeed the projector $I_R\otimes Q$ has rank at most $D^2$, one full unit is occupied by the vacuum column, and every odd word has weight at most $w_1$. Use orthonormality of the purification columns again.

Whenever $u>v$, projecting the two vectors in the overlap formula of section 1 onto $Q$ and its complement gives
$$
 F\le\tfrac12+\sqrt{\pi_e\pi_o}
   \left(\sqrt{uv}+\sqrt{(1-u)(1-v)}\right)
 <\tfrac12+\sqrt{\pi_e\pi_o}.
$$
The bound follows by Cauchy–Schwarz on each part since the accessible unitary commutes with $Q$. The displayed factor is the cosine of the difference between the two angles $\arccos\sqrt u$ and $\arccos\sqrt v$ and decreases as they separate.

Thus reaching the full ceiling requires $\pi_o/\pi_e\le(D^2-1)q$. For a single record qubit and four useful carriers this condition fails when $14q^2+3q^4<1$. In particular, at $p=0.1$ three partners can be matched exactly and four cannot. The necessary condition alone does not settle the remaining parameter range.

The [checks](screen.py) use synthetic density matrices, direct trace norms and rational arithmetic. No physical preparation or decoding trial is reported.
