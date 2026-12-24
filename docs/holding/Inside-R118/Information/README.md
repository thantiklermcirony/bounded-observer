[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Information/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much information can a nearly undisturbed signal leave behind?

**R118 · 25 December 2026 · Finite energy model**

[Matrix tests](../../../../papers/records-2026-12-25/Inside-R118/Information/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Information/check.txt)

Two orthogonal signals can share the same energies yet be impossible to copy into a readable record while returning each signal exactly. How quickly does that obstruction disappear when errors are allowed?

**Result.** If the overlap under a small time translation first appears at order $m$, information about the pair is at most a constant times $(W+B)^m\sqrt\epsilon$ for fixed signals, apparatus energy width $W$, signal width $B$ and signal infidelity $\epsilon$. A family of orthogonal pairs attains this scaling for **every** positive integer $m$. With a suitable clock, the best possible energy-conserving binary decision at fixed clock state can also be made while returning the signal with infidelity at most twice the decision error. The clock may be consumed.

## 1. The graph with an error allowance

Use finitely many pure inputs $|i\rangle$ in a finite signal space. These names do not imply orthogonality. Let the free Hamiltonian $H$ have spectrum in an interval of width $B$. The independent apparatus starts in $c$, supported in an energy interval of width $W$. Mixed states can be purified with an inert register included in the apparatus. Use an isometry preserving total energy, including all waste. On output leave the signal Hamiltonian unchanged and denote the joint generator by $Q$. Work in the frame with known free propagation removed, with $\hbar=1$. No part of a coherent reference can enter later for free.

For output $|\Psi_i\rangle$, write

```math
 |\Psi_i\rangle=|i\rangle|u_i\rangle+|\xi_i\rangle,\qquad
 (\langle i|\otimes I)\xi_i=0,\qquad \|\xi_i\|^2=\epsilon_i .
```

The return probability is $1-\epsilon_i$. An arbitrary final measurement on all waste gives distributions $P_i$ of a classical record. We bound even measurements that would themselves require an extra phase reference. All logarithms are natural.

Draw an edge when $p_{ij}(t)=\langle i|e^{-itH}|j\rangle$ is not identically zero. On an edge let $m$ be the first nonzero order and $\mu=\langle i|H^m|j\rangle\ne0$. The lower moments vanish. Distinct energies give a Vandermonde matrix, so $m$ is at most the number of distinct energies minus one.

For $m\ge1$ set

```math
 R=(W+B)/2,\qquad M=2^{1-m}R^m,\qquad
 M'=M\,T_m(1+B/R)
```

using the Chebyshev polynomial $T_m(\cos t)=\cos(mt)$. Then

$$
 |1-\langle u_i|u_j\rangle|
 \le L_{ij}:=\frac{M(\sqrt{\epsilon_i}+\sqrt{\epsilon_j})
              +M'\sqrt{\epsilon_i\epsilon_j}}{|\mu|}.
$$

For $m=0$ one may instead take

$$
 L_{ij}=\frac{\sqrt{1-|\mu|^2}(\sqrt{\epsilon_i}+\sqrt{\epsilon_j})
                +\sqrt{\epsilon_i\epsilon_j}}{|\mu|}.
$$

**Proof.** Center the total input interval at $b$ and take $f(x)=M T_m((x-b)/R)$. This polynomial is monic. Expanding in signal powers kills every term except the leading signal moment. Thus

$$
 \langle\Psi_i|f(Q)|\Psi_j\rangle=\mu,\qquad
 \langle i,u_i|f(Q)|j,u_j\rangle=\mu\langle u_i|u_j\rangle.
$$

The first equality uses conservation. On the actual outputs $|f|\le M$. The signal projection defining $\xi_i$ can move total energy at most $B$ in either direction, since the waste energy is unchanged. Thus $|f|\le M'$ on the enlarged interval, using the growth of $T_m$ outside $[-1,1]$. Expand the difference into the two terms linear in $\xi$ with actual outputs on the opposite side, minus the quadratic term. Cauchy–Schwarz gives the bound. For $m=0$ expand with the projected products instead. The signal factor in each cross term can be projected perpendicular to the other signal, giving $\sqrt{1-|\mu|^2}$.

**Why order matters.** Dividing the orbit identity at a small nonzero time can magnify the disturbance before taking a limit. The monic polynomial extracts the first nonvanishing moment exactly and cancels every lower-order apparatus contribution.

### From edges to classical information

Write $A_{ij}=\sum_y\sqrt{P_i(y)P_j(y)}$. The reduced waste state dominates $|u_i\rangle\langle u_i|$ because the signal components are orthogonal. Cauchy–Schwarz for each measurement effect gives $A_{ij}\ge|\langle u_i|u_j\rangle|$. Hence the distance between square-root probability vectors is at most $\sqrt{2\min(1,L_{ij})}$. Let $d_{ij}$ be the shortest sum of those edge lengths along a path, capped at $\sqrt2$. Triangle inequality gives $2(1-A_{ij})\le d_{ij}^2$.

For two equiprobable inputs the success probability and mutual information obey

$$
 P_{\rm success}\le \frac{1+\sqrt{1-(1-d_{ij}^2/2)^2}}2,\qquad
 I(X;Y)\le\min(\log 2,d_{ij}^2/2).
$$

The first inequality uses total variation at most $\sqrt{1-A_{ij}^2}$. For the second, an outcome with absolute posterior bias $z$ contributes, per unit outcome probability,

$$
 \tfrac12[(1+z)\log(1+z)+(1-z)\log(1-z)]\le 1-\sqrt{1-z^2}.
$$

Both vanish at zero and the derivative inequality follows from $`\mathrm{arctanh}\,z\le z/\sqrt{1-z^2}`$. Summing yields $I\le1-A_{ij}$.

For any prior, let $C$ be the input's graph component and $\alpha_i$ the conditional probabilities within a component $c$, dropping zero weights. Then

```math
 H(C)\le I_{\max}\le H(C)+\sum_c \Pr(c)\min\left[
 H(X|C=c),\ \sum_{i<j\ \mathrm{in}\ c}(\alpha_i+\alpha_j)d_{ij}^2\right].
```

For the upper bound use the chain rule. In each component let $\bar P=\sum_i\alpha_i P_i$. Bound each relative entropy by the chi-squared divergence using $\log x\le x-1$. The weighted sum equals $`\sum_{i<j}\alpha_i\alpha_j\sum_y(P_i-P_j)^2/\bar P`$, omitting zero denominators. Factor the square and use $(\sqrt{P_i}+\sqrt{P_j})^2\le(\alpha_i^{-1}+\alpha_j^{-1})\bar P$ pointwise. For attainment of the lower bound, different components have orthogonal projected spans in every energy eigenspace. Their label can be copied into a degenerate register by sectorwise isometries. At zero disturbance only the component information survives.

## 2. Sharpness at ordinary overlap

Take two real signal rays at angle $\theta\in(0,\pi/2)$ in one degenerate energy sector. Rotate their desired outputs toward one another by $\delta=\arcsin\sqrt\epsilon<\theta/2$ each. Attach unit pointer states of overlap $z=\cos\theta/\cos(\theta-2\delta)$. These product outputs have exactly the original Gram matrix and define an isometry. A symmetric binary pointer measurement has posterior bias $\sqrt{1-z^2}$ at both outcomes. Its information is $1-z+O((1-z)^2)=2\tan\theta\sqrt\epsilon+O(\epsilon)$, attaining the leading coefficient of the $m=0$ bound.

## 3. Every higher order is attainable

For integer $m\ge1$ use signal energies $k=0,\ldots,m$ and the orthogonal pair

$$
 |\psi_\pm\rangle=\sum_{k=0}^m (\pm1)^k\sqrt{p_k}|k\rangle,\qquad
 p_k=2^{-m}\binom mk .
$$

Their translated overlap is $[(1-e^{-it})/2]^m$ and $|\mu|=m!/2^m$. For integer ladder widths $W$ sufficiently large depending on $m$, the optimum classical information for equal priors, allowing any apparatus of width at most $W$, satisfies

```math
 \boxed{I_{\max}=\Theta_m\big(\min\{1,W^m\sqrt\epsilon\}\big).}
```

The constants may depend on $m$. The upper bound is section 1. For the lower bound use a uniform pure clock on $0,\ldots,W$, a degenerate pointer and a parameter $`0<a\le1/4`$. Set $g(x)=\sin^{2m}(2\pi(x-1/4))$ on $[1/4,3/4]$ and zero elsewhere. Write $g_n=g(n/W)$. The desired product outputs are the original signals times

```math
 |u_\pm^*\rangle=\frac1{\sqrt{W+1}}\sum_{n=0}^W
 |n\rangle\big(\sqrt{1-a g_n}|0\rangle\pm\sqrt{a g_n}|1\rangle\big).
```

These products need correction to respect energy conservation. In each total energy $\ell$ the two norms already match their respective inputs. For $W\ge4m$ every sector affected by the pointer contains all $m+1$ signal terms, so its normalized inputs are orthogonal. The normalized target columns have real overlap

$$
 z_\ell=-2a\sum_{k=0}^m (-1)^k p_k g_{\ell-k},
 \qquad |z_\ell|\le2a\min(1,(2\pi m/W)^m).
$$

This is a finite difference of order $m$. The derivative bound $`\|g^{(m)}\|_\infty\le(4\pi m)^m`$ follows by expanding the sine power into exponentials with absolute coefficient sum one. The cutoff derivatives through order $m$ match at the endpoints. Iterating the fundamental theorem of calculus gives the estimate.

For the two normalized columns in a matrix $X$, replace them by $X(X^\dagger X)^{-1/2}$. Each moves at most $|z_\ell|$ in norm since the singular values are $\sqrt{1\pm z_\ell}$. Map the two input columns to these corrected columns, leaving unaffected sectors alone. This defines one energy-preserving isometry on both inputs. The joint vectors move from the desired products by at most $D=2a(2\pi m/W)^m$ each. Consequently the signal infidelity is at most $D^2$.

Read the pointer in the equal sum and difference basis. The ideal total variation is $2\sqrt a$ times the average of $\sqrt{g_n(1-a g_n)}$, which is bounded below by a positive constant depending only on $m$ times $\sqrt a$ for large $W$, using the middle quarter of the ladder. The actual variation decreases by at most $2D$. Hence it remains at least a constant times $\sqrt a$ for all sufficiently large $W$, uniformly in $a$. Binary information is at least half the squared total variation, by the posterior bias formula and Jensen's inequality. Taking $a=\min(1/4,\sqrt\epsilon(W/(2\pi m))^m/2)$ proves the claim.

## 4. Almost a full bit at the best conserving decision error

For the same pair let the independent pure clock have probabilities $r_n$ on integer energies, with zero weights outside $0,\ldots,W$. In sector $\ell$ set

$$
 q_\ell=\sum_k p_k r_{\ell-k},\qquad
 s_\ell=\sum_k(-1)^k p_k r_{\ell-k},\qquad
 \gamma_\ell=s_\ell/q_\ell
$$

and omit empty sectors. For a **time-invariant decision** the exact optimum error for this clock is

```math
 P_*=\frac12\sum_\ell q_\ell(1-\sqrt{1-\gamma_\ell^2}).
```

Indeed a conserving decision can be optimized separately within each total energy. The normalized inputs have overlap $\gamma_\ell$. Diagonalizing the difference of the two rank-one projectors gives the displayed error.

The following realization also returns each signal with infidelity at most $`2P_*`$. In sector $\ell$ let $\Phi_\pm$ be the normalized input columns with orthogonal pointer labels attached. Map the original columns to

```math
 \cos\theta_\ell\,\Phi_\pm+\sin\theta_\ell\,\Phi_\mp,\qquad
 \theta_\ell=\tfrac12\arcsin\gamma_\ell .
```

The Gram matrix is unchanged even for a one-dimensional input span. The pointer error is $`P_*`$ for either input. Overlap with the ideal full product is $`\sum q_\ell\cos\theta_\ell\ge 1-P_*`$, giving the return bound. Reading this classical pointer yields $`\log2-h(P_*)`$ nats, with $h$ binary entropy.

**Optimal scale.** As $W$ grows, the smallest conserving decision error is of order $W^{-2m}$. For the lower bound the first surviving moment gives $\sum_\ell f(\ell)s_\ell=\mu$ for the monic polynomial of section 1. Cauchy–Schwarz yields $`P_*\ge\frac14\sum s_\ell^2/q_\ell\ge|\mu|^2/(4M^2)`$. This argument also works for any finite real clock spectrum of width $W$, with sums over all distinct total energies.

For attainment take $r_n=[(n+1)(W+1-n)]^{2m}/Z$, where $Z$ is the sum of the numerators. It grows as $W^{4m+1}$ up to constants depending only on $m$. On the left half $\ell\le(W+m)/2$ and $W\ge2m$ the term $k=0$ gives $q_\ell\ge c_m W^{2m}(\ell+1)^{2m}/Z$. The finite difference defining $s_\ell$ has magnitude at most $C_m W^{2m}(\ell+1)^m/Z$. For $\ell\ge m$ this follows by differentiating the numerator polynomial $m$ times on $[\ell-m,\ell]$ and using the product rule. For $`\ell<m`$ it follows from the finitely many terms directly. Reflection gives the other half. Thus $\sum s_\ell^2/q_\ell=O_m(W^{-2m})$ and $`P_*\le\frac12\sum s_\ell^2/q_\ell`$. Together these bounds match the power of the width in the disturbance threshold.

For $m=2$ and $W=64$, the chosen smooth clock gives a decision error of about $9.22\times10^{-6}$ and signal infidelity of about $9.22\times10^{-6}$. The decision optimum here is for that clock. These numbers come from the model.

For phase pairs the [sharp coefficient and matching two-output rotation](../Rates/Frontier.md) refine this scaling. The leading error of the joint label and signal test equals the optimal decision error to first order.

## 5. A failure of uniform stability at fixed energy and dimension

Even fixing the Hamiltonian, graph, order $m$ and both energy widths does not control the answer uniformly over signal families. Add two orthogonal zero-energy vectors $|a_\pm\rangle$ in a direct summand disjoint from the signal space of section 3. Choose

```math
 |i_\pm\rangle=\sqrt{1-\delta}\,|a_\pm\rangle+\sqrt\delta\,|\psi_\pm\rangle,
 \qquad 0<\delta<1.
```

The pair remains orthogonal. Its translated overlap is $\delta[(1-e^{-it})/2]^m$, so there is still one component with the same edge order. Copy the direct-summand labels into a degenerate blank register, with a third answer for the original signal space. This commutes with energy. The answer identifies the input with probability $1-\delta$ and otherwise gives an erasure. For equal priors it carries $(1-\delta)\log 2$ nats while each returned signal has infidelity $2\delta(1-\delta)$. As $\delta$ decreases the record approaches a full bit at vanishing disturbance, with **zero** apparatus energy width. The magnitude of the first nonzero moment is essential to the bound.

**Limits.** Finite support, continuous-time conservation and independent initial resources matter. The constructions use arbitrary gates within each total energy and may disturb the clock. Local control, reference return and experimental realization are separate questions.

Run `python -B check.py` with NumPy and assertions enabled. The checks are finite examples of the written results.
