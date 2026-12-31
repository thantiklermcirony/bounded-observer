# How much can the four-site reader learn without spoiling its reference?

**Daniel John Murray · R492 · Written proofs · 31 December 2026**

[Study](README.md) · [General bound](Robust.md) · [Finite ceilings](Test.md) · [Rotations](powers.py) · [Numerical output](powers.txt)

## 1. The question

The [four-site clock](../Draft-R490/Grid.md) has signal energies $0,1,r,1+r$ where $r=\sqrt5$. Put $a=(5-r)/20,\ b=1/2-a$ and write
$$
 A=\sqrt{2a}|0\rangle+\sqrt{2b}|r\rangle,\qquad B=\sqrt{2b}|1\rangle+\sqrt{2a}|1+r\rangle .
$$
The endpoints are $u,v=(A\pm B)/\sqrt2$ up to overall and eigenvector phases. Use the [conserving isometry model](Robust.md) with zero defect and an independent pure reference $\eta$. The two inputs occur equally often. Project the returned reference onto its initial state. Let $\epsilon$ be the mean probability that this test fails.

Write $A',B'$ for the actual joint outputs for $A,B$ and $\delta_A,\delta_B$ for their return losses. By averaging the two sign inputs,
$$
 \delta_A+\delta_B=2\epsilon .
$$
For any effect $F$ on the remaining degrees of freedom that commutes with the residual generator, the absolute difference in yes probabilities on $u,v$ is

```math
 D=|\mathrm{Re}\,\langle A'|I\otimes(2F-I)|B'\rangle|.
```

The identity term uses orthogonality. The centered observable is a contraction. Optimal accuracy for this question is $(1+D)/2$ after choosing the answer labels.

## 2. Fixed reference weights

Choose a rational-linear functional $h$ on the rational span of all energies in this finite experiment with $h(1)=1,h(r)=0$, extending from a basis. Exact additive conservation preserves this coordinate. An invariant residual readout respects its sectors. The two bands have coordinates 0 and 1. Let $q_+,q_-$ be the reference probabilities at the greatest and least occupied coordinates, adding degeneracies.

The component of $A'$ in residual coordinate $h>0$ cannot have any weight at the greatest reference coordinate. Its projected success mass is at most $1-q_+$ times its total mass by Cauchy–Schwarz. Thus its total mass is at most $\delta_A/q_+$. Similarly the $B'$ mass with residual $h\le0$ is at most $\delta_B/q_-$. Split the contrast into the two residual half spaces to obtain
$$
 D\le \sqrt{\delta_A/q_+}+\sqrt{\delta_B/q_-}
 \le \sqrt{2\epsilon(1/q_++1/q_-)}.
$$

This square-root power can be attained with a fixed uniform reference on energies 0 and 1. Append a degenerate two-state pointer in state zero. Rotate only the plane from $|0,1,0\rangle$ toward $|1,0,1\rangle$ through angle $\theta$, in signal, reference, pointer order. Read the positive superposition of the pointer states. The result is $D=\sqrt{ab}\sin\theta$ for positive small angles and $\epsilon=a(1-\cos\theta)/2$. Some fixed references do worse. A single occupied energy cannot help.

## 3. At most m levels, with weights chosen for the accuracy target

For $m\ge2$ the optimal contrast allowed at mean loss at most $\epsilon$ satisfies
$$
 D_{\max}(\epsilon)=\Theta_m(\epsilon^{p_m}),\qquad p_m=\frac{1}{4-2^{2-m}}.
$$
Here the maximum denotes a supremum over admissible finite devices and reference states with at most $m$ occupied energy levels. The first powers are $1/3,2/7,4/15$. The construction even fits in energy span below $r$.

**Upper bound.** Consider either output band. Subtract the band's initial coordinate from its residual coordinate. The actual total coordinate now has the reference distribution. Write the output as $\eta X+Z$ in product notation with $Z$ orthogonal to the reference success subspace and $`\|Z\|^2=\delta`$. Let $\beta$ be the larger of the two squared masses of $X$ strictly above and below zero. If it is zero there is nothing to bound. Otherwise reverse the coordinate if necessary to put the larger mass above zero.

At a reference coordinate $c$ of mass $p$ let $T$ be the mass strictly above it. The actual total upper tail has mass $T$. The product branch has upper-tail mass at least $(1-\delta-\beta)T+\beta p$ since its nonnegative residual mass is at least $1-\delta-\beta$ and strictly positive residual coordinates move the mass at $c$ into the upper tail. Its upper-tail norm is at most $\sqrt T+\sqrt\delta$. Therefore
$$
 \beta(T+p)\le 2\beta T+\delta(1+T)+2\sqrt{\delta T}.
$$
In particular the highest mass is at most $\delta/\beta$. The [finite calculation](Test.md) iterates the displayed inequality directly.

For an explicit exponent let $T_j$ be the cumulative mass of the highest $j+1$ levels. Put $h_j=2-2^{-j}$ and $s_j=\delta/\beta^{h_j}$. Then
$$
 T_j\le6^j s_j.
$$
The first step was just proved. For the next, $s_j\le s_{j+1}$ and $\sqrt{\delta s_j}=\beta s_{j+1}\ge\delta$. If $T_j\le C s_j$ with $C=6^j$, the three terms on the right of the recurrence are each at most $2C\beta s_{j+1}$. This proves the induction, including $\delta=0$. [Lean components](Tail.lean)

There are at most $m$ occupied coordinates and the last cumulative mass is one. Thus $\sqrt\beta\le(6^{m-1}\delta)^{p_m}$. In the contrast the success and failure terms separate since the question acts on the rest. The failure term is at most $\sqrt{\delta_A\delta_B}\le\epsilon$. Splitting the success term at the original residual coordinate zero gives at most $\sqrt{\beta_A}+\sqrt{\beta_B}$. Concavity yields
$$
 D\le 2(6^{m-1}\epsilon)^{p_m}+\epsilon.
$$

**Matching construction.** For $j=0,\ldots,m-1$ take reference energies $q_j=j-r\lfloor j/r\rfloor$. They are distinct by irrationality. For $`j<m-1`$, $e_j=q_j+1-q_{j+1}$ equals 0 or $r$. Use amplitudes $\sqrt{P_j}$ with

```math
 P_j\propto t^{\gamma(2^j-1)},\qquad \gamma=2^{2-m},\quad 0<t<1.
```

With the pointer initially zero, rotate the mutually disjoint planes
$$
 |e_j,q_{j+1},0\rangle\longrightarrow |1,q_j,1\rangle,\qquad
 \sin\theta_j=t\sqrt{P_j/P_{j+1}}/\langle e_j|A\rangle .
$$
Each conserves energy. The sines are at most $\sqrt{t/(2a)}$ so this works for small $t$. The $B$ input stays fixed. For the positive superposition pointer effect, with $`P_*=P_{m-1}`$,

```math
 D=\sqrt{2b}\,t(1-P_*),\qquad
 t^2P_*(1-P_*)\le 2\epsilon\le t^2P_*+\frac{t^4}{2a}\sum_{j<m-1} P_j^2/P_{j+1}.
```

The newly occupied pointer-one vector has reference amplitudes $t\sqrt{P_j}$ missing only the last component. Its exact failure mass gives the lower bound. For the pointer-zero term bound the change in amplitude by $1-\sqrt{1-x}\le x$ with $x=\sin^2\theta_j$. The unrotated state lies entirely in the success subspace. The squared changes add because the donor vectors are orthogonal. This gives the upper bound. Each term scales as $t^{4-\gamma}$ since $2\gamma(2^j-1)-\gamma(2^{j+1}-1)=-\gamma$. Choosing $t$ proportional to $\epsilon^{p_m}$ with a sufficiently small constant gives the lower estimate on optimal contrast.

## 4. Bounded span and growing level count

Use uniform $P_j=1/m$ in the same construction, with $m=\lceil t^{-2}\rceil$. The sines are now $t/\langle e_j|A\rangle$. The same formulas give $D$ of order $t$ and $\epsilon=O(t^4)$. The energies stay in $[0,\sqrt5)$. The [general bound](Robust.md) gives $D=O(\epsilon^{1/4})$ at any fixed span, since an energy-invariant measurement alone sees identical endpoint statistics. Thus the fourth root is sharp here with a fixed permitted span of at least $\sqrt5$ and freely growing level count. The increasingly dense spectrum is a resource.

## 5. Two boundary controls

* A different fixed three-level signal already attains a fourth root with only two fixed reference levels. Take $A=(|0\rangle+|2\rangle)/\sqrt2$, $B=|1\rangle$, uniform reference on 0 and 1. Rotate $|0,1,0\rangle$ toward $|1,0,1\rangle$ and $|2,0,0\rangle$ toward $|1,1,1\rangle$ by the same angle. Both donor changes have a return defect of second order in amplitude. The positive pointer gives $D=\sin\theta/\sqrt2$, $\epsilon=(1-\cos\theta)^2/8$, hence $D^2=\sqrt{8\epsilon}-4\epsilon$. The four-site coordinate separation fails here.
* Let the span and count both grow. For qubit sign messages and an initially uniform reference on $0,\ldots,m-1$, swap $|1,j,0\rangle$ with $|0,j+1,1\rangle$ for $`j<m-1`$. Then $D=1-1/m$, $\epsilon=1/m-1/m^2$. No dimension- and span-independent bound forcing contrast to zero is possible.

[Control code](limits.py) · [Output](limits.txt) · [Power tests](powers.txt) · [General finite-ensemble result](Robust.md). The sharp exponents are comparisons of families of finite devices. No experiment or optimal finite coefficient is claimed.
