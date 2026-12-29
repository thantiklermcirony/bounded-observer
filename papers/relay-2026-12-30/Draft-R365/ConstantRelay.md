# A fresh bit through one constant relay, exactly

**R365 · Written proof · Arbitrary finite dimensions · No laboratory data**

This resolves the remaining constant-generator interval in [the relay calculation](Relay.md), Section 5. The optimal bias for a single uninterrupted interval with one time-independent Hamiltonian is

```math
\boxed{\quad 2P_{\max}-1=\sin^2\!\left(\min\!\left\{\frac{q}{\sqrt2},\frac{\pi}{2}\right\}\right),
\qquad q_{\rm perfect}=\frac{\pi}{\sqrt2}.\quad}
```

Here $q$ is an **upper budget** on the sum of two link actions. At the timed-control threshold $q=\pi/2$ the exact constant success is $0.901424967$ to nine decimal places. For perfect transfer a constant generator costs $\sqrt2$ times the timed-control optimum. A qubit at each of the three sites suffices for equality.

The key is to measure **how well the two possible states can still be made to coincide by acting on the writer alone**. This overlap and the bias already visible at the reader compete for the same remaining amplitude. Two separate speed estimates can miss that competition.

## 1. Scope and a slightly stronger claim

Use a fixed finite tensor product $R\otimes C\otimes L$. All hidden memory, clock levels and preshared entanglement are included. A fair bit selects two input states with identical joint $CL$ marginal. The reader makes any binary decision on $L$ after time $T$. The same generator acts on both inputs,

$$
H=H_R+H_C+H_L+J_{RC}+J_{CL}.
$$

All terms are Hermitian, in units of $\hbar$, extended by identities. The local terms are free. No direct $RL$ contact, three-site term, intermediate external communication, postselection, bit-dependent read time or transported factor is allowed. The joint marginal condition is required even after conditioning on any prior record used in the test. The cost excludes bit generation and final scoring. See [Relay.md](Relay.md) for a writer-qubit challenge that meets these conditions.

For the proof take **pointwise ceilings**

```math
2\|J_{RC}(t)\|_{\rm op}\le a,\qquad
2\|J_{CL}(t)\|_{\rm op}\le b,\qquad Q=(a+b)T/2 .
```

Here $a,b$ are twice the rates, unlike the integrated budgets in Relay.md. We prove the upper bound with $Q$ even for bounded, piecewise continuous controls under these two ceilings. For a constant Hamiltonian and fixed decomposition take the actual constant rates, giving $Q=q$. If one varied only the decomposition of that constant Hamiltonian, averaging the decomposition over time gives a constant one with no higher integrated charges. Infima are handled by continuity. This result cannot substitute the actual integrated cost for $Q$ when the two contacts are scheduled independently.

## 2. Two coordinates share one remaining speed

Purify the input pair with extra spectator space at $R$. Write the evolved unit vectors as $\psi_0,\psi_1$. For a region $S$ define

$$
f_S=\max_{V_S\ {\rm unitary}}|\langle\psi_0|V_S|\psi_1\rangle|.
$$

The maximum is the same over all contractions on $S$. Indeed, writing the overlap as a trace against the reduction of $|\psi_1\rangle\langle\psi_0|$ to $S$, a singular value decomposition bounds the result by the sum of singular values and a unitary attains it. Choose the maximizing phase to give a nonnegative real overlap.

Define $f=f_R$, $h=f_{RC}$ and $\Delta=(|\psi_0\rangle\langle\psi_0|-|\psi_1\rangle\langle\psi_1|)/2$. Let $`x=\|\Delta_{CL}\|_1`$ and $`y=\|\Delta_L\|_1`$. The best reader bias is $y$ since the sign of $\Delta_L$ maximizes its trace against a Hermitian contraction. Initially $f=1$ and $y=0$. To see the first assertion, expand both purifications against the same eigenbasis of their common $CL$ marginal. The two resulting orthonormal sets at the writer are related by a writer unitary.

For pure states of overlap $r$, half their projector difference has trace norm $\sqrt{1-|r|^2}$ by diagonalization in their span. A partial trace cannot increase this norm because each test observable lifts to a contraction. Applying the maximizing unitary on the traced-out region therefore gives

$$
x^2+f^2\le1,\qquad y^2+h^2\le1,\qquad f\le h.
$$

Put $d=\sqrt{1-f^2-y^2}$. We claim that almost everywhere

$$
\boxed{\quad |\dot f|\le a d,\qquad |\dot y|\le b d.\quad}
\tag{1}
$$

All these optimized overlaps and biases are Lipschitz on the interval, since the underlying states are Lipschitz and the optimizations are over contractions. At any differentiability time, freezing a maximizing observable or a maximizing real overlap gives the same derivative as the optimum. The frozen function touches it from below.

For $f$, freeze a maximizing writer unitary $V$. Its overlap derivative is $`\mathrm{Re}\,\langle\psi_0|i[H,V]|\psi_1\rangle`$. The $CL$ terms commute with $V$, and the writer-local contribution vanishes by stationarity under writer-unitary conjugation of $V$. Write $`K=J_{RC}/\|J_{RC}\|_{\rm op}`$ when the link is nonzero. For every real $\theta$,

```math
(\cos\theta\, I+i\sin\theta\, K)V,\qquad
V(\cos\theta\, I+i\sin\theta\, K)
```

are $RC$ contractions since $K$ is a Hermitian contraction. For the first, its real overlap is $f\cos\theta+w\sin\theta$ where $`w=\mathrm{Re}\,\langle\psi_0|iKV|\psi_1\rangle`$. Maximizing over $\theta$ gives $f^2+w^2\le h^2$. The same holds with $VK$ instead of $KV$. Taking the difference bounds $|\dot f|$ by $`2\|J_{RC}\|_{\rm op}\sqrt{h^2-f^2}\le a d`$.

For $y$, freeze the Hermitian unitary $O=\mathrm{sign}(\Delta_L)$, assigning either sign on its kernel. Only $J_{CL}$ contributes, since $RC$ terms commute with $O$ and the reader-local term has zero expectation in the commutator. With $`K'=J_{CL}/\|J_{CL}\|_{\rm op}`$, the Hermitian contraction $D=i[K',O]/2$ anticommutes with $O$ because $O^2=I$. Thus $O\cos\theta+D\sin\theta$ is a $CL$ contraction. Maximizing its trace against $\Delta_{CL}$ gives $`y^2+(\mathrm{Tr}\,D\Delta_{CL})^2\le x^2`$. Consequently $`|\dot y|\le 2\|J_{CL}\|_{\rm op}\sqrt{x^2-y^2}\le b d`$. A zero link gives the corresponding zero derivative directly. This proves (1).

## 3. Put the larger rate first

It suffices to prove an upper bound for $a\ge b$. Here is why the reduction is legitimate even if the physical trial always writes on the right.

Let $U$ be the full propagator. Using the initial purifications above, add a writer flag so that a Hermitian unitary $V$ on the enlarged writer takes one input to the other. If $W$ was the writer unitary relating the purifications, use the block matrix with off-diagonal blocks $W^\dagger,W$ and zero diagonal, and give the inputs different flag values. The added flag is never coupled. For the final sign observable $O$ on $L$,

```math
y(T)\le \tfrac12\|[V,U^\dagger O U]\|_{\rm op}
=\tfrac12\|U V U^\dagger-O U V U^\dagger O\|_{\rm op}.
```

The right side is achievable as a decision bias for the reverse propagator $U^\dagger$. Choose an eigenvector attaining the absolute norm of that Hermitian difference and use it and its $O$ transform as inputs. They have identical $RC$ marginals. Reading $V$ after the reverse evolution, with decision signs exchanged if necessary, achieves the stated bias. The reverse uses $-H(T-t)$ and swaps the two ceilings relative to its writer. This upper-bound comparison requires no reversal hardware in the original experiment.

## 4. The optimal path until the writer overlap reaches zero

Suppose $a\ge b>0$ and set $\omega=\sqrt{a^2+b^2}$. A zero rate would give zero bias. Consider

$$
F=1-\frac{a^2}{\omega^2}(1-\cos\omega t),\qquad
Y=\frac{ab}{\omega^2}(1-\cos\omega t),\qquad
D=\frac{a}{\omega}\sin\omega t.
$$

These satisfy $F^2+Y^2+D^2=1$, $F'=-aD$, $Y'=bD$ and $D'=aF-bY$. Write $t_0=\arccos(-b^2/a^2)/\omega$. Through $t_0$, $F\ge0$ and $D\ge0$, with $F(t_0)=0$, $Y(t_0)=b/a$.

**Claim.** Every path satisfying (1) from $(f,y)=(1,0)$ obeys $y(t)\le Y(t)$ up to $t_0$. In particular there is no gain from initially slowing the reader in order to free amplitude for the writer.

Fix any target time $`\tau<t_0`$, $\tau>0$. For $`0<t\le\tau`$ define $c=bD(\tau)$ and weights

```math
p(t)=c\int_t^\tau\frac{F(s)}{D(s)^2}\,ds,\qquad
r(t)=1-c\int_t^\tau\frac{Y(s)}{D(s)^2}\,ds.
```

Both are nonnegative. For $p$ this is immediate. For $r$ use $Y/D^2=b/[a(1+\cos\omega t)]$ to get

$$
r(t)\ge r(0)=1-\frac{b^2}{\omega^2}(1-\cos\omega\tau)\ge0.
$$

Integrating $D'=aF-bY$ gives $ap+br=c/D$. The unit vectors $(f,y,d)$ and $(F,Y,D)$ have inner product at most one, hence

$$
d-D\le-\frac{F(f-F)+Y(y-Y)}{D}.
$$

For $E=-p(f-F)+r(y-Y)$, use (1), the signs of the weights and their derivatives to obtain

$$
E'\le \frac{c}{D^2}[F(f-F)+Y(y-Y)]+(ap+br)(d-D)\le0.
$$

The singular multiplier at the origin creates no boundary term. From $|\dot f|\le a\sqrt{1-f^2}$ we get $f(t)\ge\cos(at)$ for small $t$, by integrating the derivative of $\arccos(f/(1+\epsilon))$ and taking $\epsilon$ to zero. Thus $f-F=O(t^2)$ while $p=O(1/t)$, $r$ is bounded and $y-Y\to0$. Therefore $E(0+)=0$, and $E(\tau)=y(\tau)-Y(\tau)\le0$. Continuity includes $t_0$.

## 5. Why equal rates win

Put $k=(a+b)/(2\sqrt2)$ and $B(t)=\sin^2(kt)$. It suffices to consider $kt\le\pi/2$. Through $t_0$ we have

```math
Y(t)=\frac{ab\,t^2}{2}\mathrm{sinc}^2(\omega t/2)
\le k^2t^2\mathrm{sinc}^2(kt)=B(t),
```

where $\mathrm{sinc}(z)=\sin(z)/z$ with value one at zero. This uses $ab/2\le k^2$, $\omega/2\ge k$ and the decrease of sinc on $[0,\pi/2]$.

If $t_0$ occurs before $kt=\pi/2$, set $\lambda=b/a$. By (1), $\arcsin y(t)\le\arcsin\lambda+b(t-t_0)$ for $t\ge t_0$. The inequality follows by regularizing the arcsine as above. But $B(t_0)\ge\lambda$ and

$$
\frac{d}{dt}\arcsin B(t)=2k\sqrt{\frac{B(t)}{1+B(t)}}
\ \ge\ 2k\sqrt{\frac{\lambda}{1+\lambda}}
=a\sqrt{\frac{\lambda(1+\lambda)}2}\ \ge\ b
$$

between $t_0$ and $kt=\pi/2$. So $y(t)\le B(t)$ also on this final interval. Beyond it one is already the trivial upper bound. This proves the claimed ceiling in terms of $Q$ for all rates and both orientations.

## 6. Equality with no moving controls

Use three qubits in $|z00\rangle$ for bit $z$. Set $`q_*=\min(q,\pi/\sqrt2)`$ and

```math
H=\frac{q_*}{2T}(Z_R Y_C+X_C Y_L)
```

for $T>0$ with Pauli matrices $X,Y,Z$. The two terms anticommute and each Pauli product squares to identity. For $`\theta=q_*/\sqrt2`$ the final state is

```math
|z\rangle\otimes\left[\cos\theta\,|00\rangle+
\frac{\sin\theta}{\sqrt2}\big((-1)^z|10\rangle+|11\rangle\big)\right].
```

The $X_L$ expectation is $(-1)^z\sin^2\theta$. The reader therefore attains the bound without any spectator, additional pulse or initial entanglement. In particular a larger hidden clock cannot improve the constant-generator optimum at the same summed link cost.

For comparison, the sharp timed-control bias in [Relay.md](Relay.md) is $\sin^2(\min(q,\pi/2))$. These results distinguish two specified resource models. They alone cannot establish where the physical links are, verify the independent challenge or certify an observed success probability from finite counts.

[Independent matrix checks](constant_relay.py) · [Recorded output](constant_relay.txt)
