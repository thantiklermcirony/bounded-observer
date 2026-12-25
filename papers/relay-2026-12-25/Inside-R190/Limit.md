# Why a longer programme of finite tests may still fail

**Daniel John Murray · The Bounded Observer · R190 · Operational limit**

[Guide](README.md) · [Stationary detector](Density.md) · [What can be calibrated](Two.md)

The previous results answer two different questions. In a finite clock with a justified size bound and accessible ports we can recover a relative spectrum. On an unbounded space, arbitrary additional levels are a physical alternative. Can one rule out *every* positive ordinary clock simply by specifying more experiments of finite duration?

## One ordinary law for the whole test list

Let $T$ be any nonnegative self-adjoint operator. Take a fixed finite tree of preparations, bounded controls, waits, quantum instruments and records, with finite branching. Allow fixed ancillary systems. During each wait take the target generator $G=-T+M$ with bounded self-adjoint $M$, changing from segment to segment. Use the same $T$ on the clock factor and arbitrary piecewise constant $M$. Instrument maps and initial preparations are common to both accounts. Times are finite. This is a dynamical model with a supplied time parameter.

For any tolerance there is **one** finite $B$ such that every complete record distribution on the list is reproduced to that tolerance in total variation by ordinary clocks with

$$
 h_B=(T-2B)^2/(4B)\ge0,\qquad G_B=h_B-B+M .
$$

This is a single kinetic law with universal loading. For a Laplacian $T$ it is fourth order and local with the domain of the squared operator. Positivity refers to the clock. A bounded negative part of the applied load can be covered by another common offset. The scalar subtraction matters if a reference couples to it. The assertion compares dynamics of $G_B$ and $G$ or unitaries up to a common phase, with any coherent branches sharing the subtraction.

**Proof.** On each fixed vector, free propagators converge uniformly over a compact time interval. By spectral resolution the squared difference is bounded by the integral of $\min(4,t_{\max}^2 x^4/(16B^2))$ against its finite spectral measure. Dominated convergence applies. For each bounded load, expand by the iterated integral of free propagators and $M$. Products of finitely many uniformly bounded strongly converging operators converge strongly on fixed vectors. At fixed times use dominated convergence in every term. The tail is bounded by the tail of the exponential series at $`|t|\|M\|`$. This proves strong convergence through any finite sequence of waits.

On a fixed density matrix this gives trace norm convergence by finite rank approximation, using unitary invariance of that norm. With varying inputs insert the target input and apply the triangle inequality. Bundle every instrument with orthogonal outcome flags. This trace-preserving map contracts trace distance, so induction down the finite tree gives convergence of the final classical distributions, including rejected and terminated records. A finite maximum gives one common $B$. $\square$

When the target trajectories are sufficiently regular to differentiate the comparison on $`\mathrm{dom}\, T^2`$, the vector error for a wait on a pure input obeys

```math
 \|\psi_B(t)-\psi(t)\|\le\frac{1}{4B}\int_0^t\|T^2\psi(s)\|\,ds .
```

Differentiate $e^{-i(t-s)G_B}\psi(s)$ and integrate. The preceding convergence proof does not require this extra regularity.

## A statistical consequence

For any fixed finite test decision rule, acceptance probability is continuous in total variation. If it falsely rejects **every** one of these positive alternatives with probability at most $\alpha$, its probability of rejecting on the limiting target is also at most $\alpha$. The order of the quantifiers matters. One progressively more demanding sequence of tests can keep raising the required $B$. The construction supplies no one finite allowance that passes an unlimited sequence.

The statement excludes a justified prior cap, an exact infinite-time spectral oracle, unbounded control interventions, an operator-dependent preparation assumed available for free and any independent constraint on stress or high-momentum dispersion. In particular ideal sharp spectral windows and scattering at infinity require a separate proof. [Density](Density.md) supplies one for the specific stationary experiment. The [four-return test](Four.md) can expose a proposed finite ceiling. Neither result is a theorem that all physical theories are indistinguishable.

This is the reason to look for a physical consistency requirement on the *whole family*. A cap fixed by another independently calibrated source, a symmetry that disallows higher derivatives, or a common matter law governing the alternatives' stress would have to be established on independent grounds.
