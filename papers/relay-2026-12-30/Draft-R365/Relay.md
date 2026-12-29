# How much of a fresh bit can pass through a hidden relay?

**R365 · Written derivation and finite matrix checks · No laboratory measurements**

A writer $R$ and reader $L$ interact only through a system $C$. It can carry a clock, a memory or both. For a fair bit that starts entirely outside $CL$, the sharp success probability with separate action budgets $a,b$ on the two links is

$$
\boxed{P_{\max}(a,b)=\frac{1+s(a)s(b)}{2},
\qquad s(u)=\sin\big(\min(2u,\pi/2)\big).}
$$

With a total budget $q$ the best bias $2P-1$ is $\sin^2(\min(q,\pi/2))$. The input and output interactions may overlap in any order. A fixed schedule chosen before the bit is generated attains the bound. **A single time-independent Hamiltonian has a stricter limit.** At $q=\pi/2$ its best success is about 0.901425. Section 5 preserves the preliminary bound. The [exact proof](ConstantRelay.md) closes the gap.

## 1. Precisely what is being priced

Use a fixed tensor product $R\otimes C\otimes L$ of arbitrary finite dimensions. Include all hidden memories and helpers in these factors. There is no dimension bound common to all implementations. The two conditional density operators at time zero must satisfy

$$
p(0)=p(1)=1/2,\qquad \rho^0_{CL}=\rho^1_{CL}.
$$

They can be entangled. The same conditions must hold conditional on any prior record used to select the test. They suffice even if the bit is initially encoded in correlations.

One implementation reads a dedicated writer qubit in its computational basis, applies the Hadamard on that qubit alone, and reads it again in the same basis. After the first rank-one reading the qubit factors from everything else, conditional on the first result. The second outcome is fair in either branch and leaves the rest unchanged. Thus the second bit is independent of $CL$ even given the first result. Timing, coarse readings with extra internal dynamics, and records carried to another system must be checked separately. The answer key stays with the writer until scoring.

Over the transmission interval one fixed protocol applies in both branches. Its generator in units of $\hbar$ has the form

$$
H(t)=H_R(t)+H_C(t)+H_L(t)+J_{RC}(t)+J_{CL}(t).
$$

Identities on untouched factors are implicit. Take integrable Hermitian generators. The charges over $[0,T]$ are

```math
a=\int_0^T\|J_{RC}(t)\|_{\rm op}\,dt,\qquad
b=\int_0^T\|J_{CL}(t)\|_{\rm op}\,dt.
```

Local generators are free. Bounds hold for every decomposition of this form, so local terms can first be subtracted from the links. The price is the **sum** of separate link actions. A norm of the total Hamiltonian or a cost that counts simultaneous contacts only once defines a different problem. A bit-controlled choice must operate locally through the actual writer register and the charged links. No external controller can change the downstream Hamiltonian on learning the answer. There is no direct $RL$ term, joint three-body term, postselection, free classical route or uncharged transport of a subsystem across a cut.

The reader uses a binary decision on $L$, including any memory assigned there. Set $\Delta=(\rho^0-\rho^1)/2$ and $`\Delta_S=\mathrm{Tr}_{\bar S}\Delta`$. The best success is $`(1+\|\Delta_L\|_1)/2`$. Indeed, a binary measurement has difference observable $-I\le O\le I$, giving success $`(1+\mathrm{Tr}\,O\Delta_L)/2`$. The sign of $\Delta_L$ attains the trace norm by assigning a sign also on its kernel.

## 2. A speed bound for a distinguishability

For a Hermitian matrix $D$ let $`m=\|D\|_1`$. If $O$ is a Hermitian contraction and $J$ is Hermitian, then

```math
|\mathrm{Tr}\, O(-i[J,D])|
\le 2\|J\|_{\rm op}\sqrt{m^2-(\mathrm{Tr}\,OD)^2}.
\tag{1}
```

To see this, diagonalize $D$ with eigenvalues $\lambda_i$ and write $o_i=\langle i|O|i\rangle$. In the diagonal element of the commutator with $O$, subtract $o_i I$ from $O$. The vector $(O-o_i I)|i\rangle$ has norm at most $\sqrt{1-o_i^2}$. Cauchy–Schwarz then bounds the absolute sum by $`2\|J\|_{\rm op}\sum_i|\lambda_i|\sqrt{1-o_i^2}`$. The vectors $(\lambda_i o_i,|\lambda_i|\sqrt{1-o_i^2})$ have lengths $|\lambda_i|$. Applying the triangle inequality to their sum proves (1).

Put $`x(t)=\|\Delta_{CL}(t)\|_1`$, $`y(t)=\|\Delta_L(t)\|_1`$, $`u=\|J_{RC}\|_{\rm op}`$ and $`v=\|J_{CL}\|_{\rm op}`$. Both distinguishabilities start at zero and $0\le y\le x\le1$ by the measurement formula. They are absolutely continuous. Almost everywhere,

$$
|\dot x|\le2u\sqrt{1-x^2},\qquad
|\dot y|\le2v\sqrt{x^2-y^2}.
\tag{2}
$$

At any differentiability time freeze a maximizing sign observable on the measured region. Its expectation touches the norm from below, so their derivatives agree there, including at differentiable times with a kernel. In the derivative of $x$, a term internal to $CL$ contributes zero because the sign commutes with $\Delta_{CL}$. A term on $R$ drops out of the trace. Use (1) on the full $\Delta$ with the lifted sign and $m\le1$. In the derivative of $y$ all $RC$ terms drop out and the local $L$ term contributes zero. Use (1) on **$\Delta_{CL}$** with the sign on $L$ lifted to $CL$, so $m=x$. This second use is what makes the link costs compound.

For later use, if $0\le d\le X$ on $[t_0,t_1]$ for a constant $X>0$ and $\dot d\le2w\sqrt{X^2-d^2}$, then

```math
d(t_1)\le X\sin\left(\min\left\{\frac{\pi}{2},
\arcsin\frac{d(t_0)}{X}+2\int_{t_0}^{t_1} w(t)\,dt\right\}\right).
\tag{3}
```

Integrate the derivative of $\arcsin(d/(X+\epsilon))$ and let $\epsilon$ decrease to zero. This handles the boundary $d=X$. If $X=0$ the conclusion is simply $d=0$.

## 3. Exact solution for arbitrary interleaving

The first inequality in (2) gives $x(t)\le s(\int_0^t u)\le s(a)$. Now use $X=s(a)$ in (3) for $y$. This proves $y(T)\le s(a)s(b)$ without any ordering, purity, or independence assumption beyond the initial marginal condition. If $a+b\le q\le\pi/2$, concavity of $s$ and the arithmetic–geometric mean give $s(a)s(b)\le s(q/2)^2$. For larger budgets the upper bound is one.

For equality use three qubits starting in $|z00\rangle$, $z=0,1$, with tensor order $R,C,L$. Use the Pauli matrices $X,Y,Z$ and cap the budgets at $\pi/4$ apiece. In two consecutive unit intervals use

$$
a Z_R Y_C,\qquad b X_C Y_L.
$$

The first produces $`\cos a\,|0\rangle+(-1)^z\sin a\,|1\rangle`$ at $C$. Its $X_C$ expectation is $(-1)^z\sin(2a)$. The second makes the $X_L$ expectation $(-1)^z\sin(2a)\sin(2b)$. Reading $X_L$ attains the bound. Choosing equal budgets attains the total optimum. Both generators are independent of the realized bit. Availability of externally timed control is an explicit resource in this construction.

This is an optimum over the permitted implementations. A particular prescribed initial state, a fixed smaller device, or a mandatory clock reset can have a lower success rate. For a required $P\ge1/2$ the total action must be at least $\arcsin\sqrt{2P-1}$. For small $q$ the maximal advantage $P-1/2$ starts as $q^2/2$.

## 4. More than one relay

For $n$ links on a chain, label the sites $0,\ldots,n$ with the challenge at 0. Require equal initial marginals on the entire suffix $1,\ldots,n$. Let $d_i$ be distinguishability on the suffix starting at site $i$. Then $d_0\le1$ and the same trace argument gives $|\dot d_i|\le2u_i\sqrt{d_{i-1}^2-d_i^2}$, where $u_i$ is the norm of the link entering site $i$. Iterating (3),

$$
2P-1\le\prod_{i=1}^n s(a_i)\le s(q/n)^n,\qquad q=\sum_i a_i.
$$

The second bound again uses concavity and the arithmetic–geometric mean. Both are attained by ordered qubit couplings. Use $Z_0Y_1$ on the first link and $X_{i-1}Y_i$ subsequently, starting the receiving sites in $|0\rangle$. This yields a perfect-bit cost of $n\pi/4$ in this control model.

## 5. A stronger obstruction for a constant Hamiltonian

Now impose **one constant generator**, including all local terms, with a fixed partition and one uninterrupted interval. Rescale its duration to one, write $`A=\|J_{RC}\|_{\rm op}`$, $`B=\|J_{CL}\|_{\rm op}`$ and $q=A+B$. A constant decomposition suffices even if one tried to vary only the accounting of local terms in time. Averaging the decomposition preserves the Hamiltonian and cannot increase either integrated charge.

For perfect transfer the minimum cost, interpreted as an infimum, satisfies

$$
\boxed{\pi-\arcsin(2\sqrt2-2)\ \le q_{\rm perfect}^{\rm constant}
\ \le \pi/\sqrt2.}
\tag{4}
$$

The numerical interval is approximately $[2.165299,2.221441]$. The [stronger argument](ConstantRelay.md) proves equality at the upper endpoint.

### Reciprocity of the optimized bias

Freeze the physical Hamiltonian. Allow arbitrary finite **local spectator** spaces at either end with identity evolution. Let $g(t)$ be the supremum of $`\|\Delta_L(t)\|_1`$ over such spectators and all admissible initial state pairs. This enlargement gives an upper bound for any particular challenge. For $U=e^{-itH}$,

```math
g(t)=\tfrac12\sup_{V_R,O_L}\|[V_R,U^\dagger O_LU]\|_{\rm op},
\tag{5}
```

where identities on the spectator spaces are implicit in $U$. The supremum includes spectator sizes, writer unitaries $V_R$ and reader Hermitian unitaries $O_L$. It suffices to take $V_R$ Hermitian as well.

Indeed, purify both states using extra space at $R$. They have the same $CL$ marginal including the reader's spectators. Expand the purifications against a common eigenbasis of this marginal. The associated orthonormal sets of writer vectors are related by a writer unitary $V_R$. A further writer flag makes it an involution via the block matrix with off-diagonal blocks $V_R^\dagger,V_R$ and zero diagonal, placing the two purifications in different flag states. Their difference in the final expectation of $O_L$ is bounded by $`\|U^\dagger O_LU-V_R^\dagger U^\dagger O_LUV_R\|_{\rm op}`$ with this enlarged $V_R$. Conversely an extremal eigenvector of this Hermitian difference and its writer transform have identical $CL$ marginals and realize the absolute difference. This proves (5), including the factor $1/2$.

Conjugating the commutator in (5) by $U$ and exchanging the two Hermitian unitaries proves equality with the reverse optimized bias from $L$ to $R$ using $U^\dagger$. This is a mathematical comparison. The actual device need not run backwards. The reverse problem uses $-H$ and interchanges $A,B$ for **all** durations $t$. That last property is why we impose constancy.

### A common differential bound

The function $g$ is Lipschitz since each forward curve has speed at most $2B$. For every $t$ and $h>0$, apply (3) to each forward curve on $[t,t+h]$ with $X=s(A(t+h))$ and initial value bounded by $g(t)$. Taking the supremum gives the same upper bound for $g(t+h)$. Taking the right derivative where it exists gives

$$
g'\le2B\sqrt{s(At)^2-g^2}.
$$

For clarity, the increase on an interval with fixed cap $X$ is bounded above by $2Bh\sqrt{X^2-g(t)^2}$ by concavity of the sine up to $\pi/2$ with a constant continuation. Thus no derivative of an optimizing state or attained supremum is needed. Reverse the roles to obtain $g'\le2A\sqrt{s(Bt)^2-g^2}$ at the same times.

Take the geometric mean of the two nonnegative upper bounds. For $p,r\ge g\ge0$ we have $(p^2-g^2)(r^2-g^2)\le(pr-g^2)^2$. Also $s(At)s(Bt)\le s(qt/2)^2$ and $2\sqrt{AB}\le q$. Hence

$$
g'\le q\sqrt{s(qt/2)^2-g^2}.
$$

If $q=0$ no signal is possible. Otherwise write $z(w)=g(w/q)$ with $w=qt$. Up to $w=\pi/2$ we have $z'\le\sqrt{\sin^2 w-z^2}$. The two-vector $(z,\sqrt{\sin^2w-z^2})$ has length $\sin w$. Its dot product with $(\sin(w/2),\cos(w/2))$ gives

$$
z'+\tan(w/2)z\le 2\sin(w/2).
$$

Multiplying by $\sec^2(w/2)$ and integrating from zero gives

$$
z(w)\le4\cos(w/2)(1-\cos(w/2)),\qquad 0\le w\le\pi/2.
$$

At $\pi/2$ this is $2\sqrt2-2$. Beyond that point $z'\le\sqrt{1-z^2}$, so (3) bounds $z(w)$ by the sine of $\arcsin(2\sqrt2-2)+w-\pi/2$ capped at angle $\pi/2$. This proves the lower bound in (4) uniformly over all allowed dimensions, initial correlations and local strengths.

For the upper bound use the same three qubits with $H=(q/2)(Z_RY_C+X_CY_L)$. The two Pauli products anticommute and square to identity, so $H^2=q^2 I/2$. The final $X_L$ expectation is $(-1)^z\sin^2(q/\sqrt2)$ for input $|z00\rangle$. At $q=\pi/\sqrt2$ this is perfect. This example is an achievable value at intermediate cost, proved optimal in the companion.

## 6. What would invalidate the comparison?

* Equality of the initial $C$ and $L$ marginals separately is insufficient. A bit encoded as their classical parity is hidden in the pair. A downstream interaction alone can then reveal it with zero writer action.
* A clock started in a bit-dependent state, a bit-dependent sampling time or a free classical answer channel changes the premises. A shared clock independent of the challenge is allowed.
* A postselected successful subset can outperform the unconditional bound. Keep failed trials and define the decision rule before seeing the answer. Finite observed counts require their own statistical test.
* The formulas price propagation conditional on a specified decomposition. They do not by themselves identify a physical partition, establish the source of an observed association, or determine an energy without a duration and charge convention.

[Matrix checks](relay.py) · [Recorded output](relay.txt). The checks exercise equality cases, the parity loophole, coherent interleavings and the constant example. They illustrate the proof and do not supply physical data.
