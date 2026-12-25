# Which dynamics are forced by a record of histories?

**Daniel John Murray · Bounded Observer · R181 · General identification theorem**

[Guide](README.md) · [Physical clock realization](Clocks.md) · [Finite check](records.py) · [Transcript](records.txt) · [Formal scope](Checks.md)

Two observers agree on every comparison they can make. Are they entitled to say that their laws are the same? The answer depends on what a comparison includes.

Here is an exact boundary for a class of coherent experiments. We assume reversible quantum evolution in each setting and do not assume particles, oscillators, interaction order, spatial dimension or a distance function. A **history** is a list of settings and nonnegative durations. The observer obtains the complex overlap of the resulting states for any two histories starting from the same reference state. Under the conditions below those data fix the entire evolution on the accessible state space, including the response to future interventions. No unique geometry or factorization into physical systems follows.

## 1. The operational assumption

Write $a(t)h$ for running history $h$ and then setting $a$ for time $t$. Let $o$ be the empty history and let $L(h,k)$ be the overlap, conjugate-linear in the first state. The absolute time convention is common. We require both quadratures of the overlap. If the two histories have different durations, prepend idle time to the shorter one. Idle leaves the initial state invariant after choosing its energy zero. An equal-path comparison then gives $L$ by measuring a register. Measurements are repeated on fresh copies. Unknown setting-dependent phases change the inference.

The law to be tested consists of a unit vector $\Omega$ and a strongly continuous unitary group $U_a(t)=e^{-itH_a}$ for each setting. Each self-adjoint generator is bounded below by some finite $E_a$ in this common convention. Idle fixes $\Omega$. We may require $E_{\rm idle}=0$ when testing a ground-state reference. We make no assumption that the generator differences are bounded or that the groups commute. The accessible space is the closed linear span of actual forward histories. This span is a mathematical construction. Preparing arbitrary linear combinations is unnecessary.

## 2. Necessary and sufficient conditions

1. Every finite matrix of $L$ is Hermitian positive semidefinite. $L(o,o)=1$. A zero-duration slot does nothing, consecutive equal settings merge by adding times, and idle on the initial state has no effect. These identifications mean identical rows and columns.
2. Common continuation preserves the overlaps, so $L(a(t)h,a(t)k)=L(h,k)$. Matrix entries are continuous in the slot times.
3. For every finite formal combination $x=\sum c_h[h]$, consider
$$
 f_{a,x}(t)=\sum_{h,k}\overline{c_h} c_k L(h,a(t)k)\qquad (t\ge0).
$$
Extend to negative times by conjugation. It must be the Fourier transform $\int e^{-itE}d\rho_{a,x}(E)$ of a finite positive measure supported on $[E_a,\infty)$, with the **same** lower bound for all $x$ at a setting.

The three tests are necessary by unitarity and the spectral theorem. They are also sufficient. Moreover **any two realizations are related on their accessible spaces by a unique unitary matching the reference and all labeled history states.** It carries each restricted generator, including its domain, to its counterpart. The theorem says nothing about an independent unseen summand.

### Proof

Give formal histories the sesquilinear form $L$. By positivity, null vectors are orthogonal to every vector. Quotient them out and complete to make a Hilbert space. Take $\Omega=[o]$. Appending a common setting gives a well-defined isometry $V_a(t)$ by test 2. These operators form strongly continuous semigroups, first on the dense span by continuity of the overlaps and then everywhere by the isometry bound.

The point needing care is **onto**. A one-sided shift can preserve every norm while leaving an unfilled part of the space. Fix $a$. By uniqueness of finite Fourier transforms, the measures from test 3 satisfy the polarization identities of their quadratic forms. On each Borel set polarize them to obtain a positive sesquilinear form $\rho_{x,y}$. The total mass on a diagonal is $`\|x\|^2`$. By Cauchy–Schwarz on each member of any measurable partition, then on the partition sum,

```math
 \|\rho_{x,y}\|_{\rm TV}\le \|x\|\|y\| .
```

Thus the measures extend in total variation to every vector, preserving their support and the transform identities. Finite Fourier uniqueness here can be seen by convolving with Gaussians of decreasing width and using the ordinary Gaussian Fourier integral.

If $y$ is orthogonal to the range of $V_a(s)$, then $\langle y,V_a(t)y\rangle=0$ for $t\ge s$. Its transform, after shifting $E_a$ to zero, extends analytically to the lower half-plane, continuously to the boundary. Reflection across any open zero interval and the identity theorem make it identically zero. At $t=0$ this gives $`\|y\|^2=0`$. The range is both dense and closed. Consequently each isometry is onto and extends by its adjoint to a strongly continuous group. Its self-adjoint generator exists by the unitary group theorem and obeys the claimed lower bound by spectral uniqueness.

Mapping each formal history to the corresponding prepared state in another realization gives a norm-preserving map on their spans and hence a unitary onto the accessible space. This map intertwines the groups, and differentiation at zero intertwines the generators on their domains. In any larger realization the accessible space reduces each group by the onto argument, so its orthogonal complement cannot affect the data.

The construction is a version of the [Gelfand–Naimark–Segal construction for positive definite functions](https://arxiv.org/pdf/1104.0018#page=29). The forward-only range argument explains why no reverse experiment needs to be given. For related system identification under control assumptions see [Burgarth and Yuasa](https://arxiv.org/abs/1104.0583).

## 3. A finite stopping test

For a finite menu of fixed-duration unitary operations let $W_n$ contain the states of all words through length $n$, including the reference, and let $r_n$ be the rank of the measured overlap matrix. If $r_n=r_{n-1}<\infty$ for $n\ge1$, the preceding span is invariant under every operation. Each isometry on this finite span is already onto. No future word increases the dimension. Conversely every finite accessible dimension $d$ forces a plateau by $n=d$, since $r_0=1$ and every prior strict step raises the rank by at least one.

Choose a basis of history states of length at most $n-1$ with Gram matrix $G$. The matrix of operation $a$ in this basis is $G^{-1}B_a$ where $`(B_a)_{ij}=L(h_i,a h_j)`$. These entries are already among the length-$`n`$ comparisons. Thus **an exact plateau in a unitary realization certifies all future overlaps for this menu**, with no assumed upper dimension for a rival. If testing an arbitrary finite table for existence, also check positivity, unit norms, duplicate-word identities and preservation of all overlaps on appending each letter to words through length $n-1$. Those conditions make the continuation maps well defined and isometric and give a discrete unitary realization by the same construction.

If several letters are intended to be durations of one continuous setting, existence needs another test. Their recovered unitaries must commute and on each joint eigenvector their phases must equal $e^{-it_j E}$ for one common $E\ge E_a$ across all the stipulated durations $t_j$. This suffices by choosing the eigenvalues in that basis. For an idle ground state require energy zero for the reference. For example a one-dimensional carrier can have discrete letters $U(1)=1$ and $U(\sqrt2)=-1$ but no real energy gives both. The first condition forces $E=2\pi k$, the second $2\sqrt2 k$ odd, an impossibility.

The length bound is sharp for a fixed menu. Start at the first of $d$ orthogonal states. Shift cyclically by one at each tick, with a factor $+1$ in one device and $-1$ in another each time the shift wraps around. Include an identity idle. These are unitary operations realizable for one time unit by bounded nonnegative generators, by taking the spectral phases modulo $2\pi$. The overlaps through $d-1$ ticks are identical. At $d$ the two return amplitudes are opposite, giving opposite deterministic register outputs. Without phase, squared single returns in this example agree forever.

One time step does not determine its continuous generator. If the menu contains two durations of irrational ratio **for each setting**, an exact finite plateau fixes both sampled unitaries on the same span. Their integer powers, including inverses there, give a dense subgroup of times. Strong continuity fixes the complete group and its generator. The bound $d$ is for the fixed menu. The last sharpness example uses only one duration.

### Finite precision changes the conclusion

A finite table of size $m$ with complex entry errors at most $\varepsilon$ gives an operator norm error at most $m\varepsilon$. Each eigenvalue above that level certifies a dimension contribution by the variational principle. Tiny eigenvalues need not certify an exact zero. Indeed an extra sector of squared reference weight $\delta$ can change every table entry by at most $2\delta$ while increasing the accessible dimension by an arbitrarily large finite amount, using distinct new sampled eigenphases. This example gives persistent dimension uncertainty even when predictions remain close.

A second example changes a sampled phase from zero to $\pi/N$ on a one-dimensional carrier. Up to length $n$ all overlaps differ by at most $\pi n/N$, yet at length $N$ the reference comparisons are opposite. For direct scalar generator errors a telescoping product bounds the error in a word of length $n$ by $n$ times a uniform single-step operator error in matched coordinates. Recovering such an error bound from noisy overlaps needs a conditioning analysis and a dimension or leakage premise. A numerical plateau alone is insufficient.

## 4. Scope

This theorem is about states generated by the specified experimental alphabet. The reducing space of [Clocks](Clocks.md) is instead a **one-particle** space in a particular wave representation. The two spaces need not coincide. For example, squared-momentum pulses can preserve parity and fail to prepare a single quantum, even as their even excitations reveal the one-particle frequencies.

The overlap data and quantum probability rules are assumptions. A hidden sector, a different physical factorization or an untested control can change the microscopic account without changing the table. Even a perfect reconstruction within these assumptions does not derive the assumptions from boundedness or provide an independent proof that world dynamics are quantum.
