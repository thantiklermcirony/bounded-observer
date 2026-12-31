# A rate the laboratory can define

**Daniel John Murray · Bounded Observer R453 · 30 December 2026 · Written proof for review**

[Resource theorem](Main.md) · [Upper construction](Cap.md) · [Lower experiment](Reset.md)

Fix a finite port and any time-independent finite-dimensional Lindblad generator in the Schrödinger picture,

```math
 \mathcal L(\rho)=-i[H,\rho]+\sum_a
 \left(F_a\rho F_a^\dagger-\tfrac12\{F_a^\dagger F_a,\rho\}\right).
```

All sums are finite. The jump representation need not be unique. A source does not have to use these labels.

## An invariant

For a density matrix $\rho$ prepare a purification $u$ on port and a finite reference. Let $P_u=|u\rangle\langle u|$. The instantaneous departure rate is

```math
 d(\rho)=-\langle u|(\mathcal L\otimes I)(P_u)|u\rangle
 =\sum_a(\mathrm{tr}\,\rho F_a^\dagger F_a-|\mathrm{tr}\,\rho F_a|^2).
```

This follows by expansion. Every Hamiltonian commutator contributes zero. The left side is a property of the effective motion on a specified test, so changing its representation cannot change the value. Define
$$
 R=\max_\rho d(\rho).
$$
This is a slope in the ideal effective evolution, not in a bounded closed implementation at arbitrarily short times. A port-sized reference suffices. Excluding the reference can change the maximum.

## Centering without a preferred list of jumps

Choose a maximizer $`\rho_*`$ by compactness. Put $`c_a=\mathrm{tr}\,\rho_* F_a`$, $J_a=F_a-c_a I$ and $S=\sum J_a^\dagger J_a$. Shifting the jumps changes the Hamiltonian in the representation to
$$
 H_0=H+\tfrac i2\sum_a(\overline{c_a}J_a-c_a J_a^\dagger)
$$
by direct substitution. The centered list has zero mean in $`\rho_*`$. For any state $\sigma$,

```math
 d((1-t)\rho_*+t\sigma)
 = R+t(\mathrm{tr}\,\sigma S-R)-t^2\sum_a|\mathrm{tr}\,\sigma J_a|^2 .
```

The right derivative at zero is nonpositive, hence $S\le RI$. Conversely $`\mathrm{tr}\,\rho_* S=R`$. The support of $`\rho_*`$ is in the top eigenspace of $S$ and every purification $u$ satisfies
$$
 (S\otimes I)u=Ru,\qquad \langle u|(J_a\otimes I)u\rangle=0.
$$
For any other centering vector $b$, the expectation of $\sum(F_a-b_a I)^\dagger(F_a-b_a I)$ at $`\rho_*`$ is $`R+\|b-c\|_2^2`$. Thus

```math
 \boxed{R=\min_b\left\|\sum_a(F_a-b_a I)^\dagger(F_a-b_a I)\right\|.}
```

The optimal centering vector is unique for the given list even when the maximizing state is not. The result also minimizes the worst instantaneous total jump intensity over all equivalent Lindblad lists, since every list has the same departure slopes and its uncentered total jump rate dominates them. This does not prove that a particular microscopic source minimizes its jump rate.

If $R=0$, every centered jump vanishes and the generator is purely Hamiltonian. If $R>0$, a jump from the maximizing purification lands in an orthogonal direction. Its total rate there is exactly $R$. The maximizing preparation and the orthogonal departure make the [lower experiment](Reset.md) possible.

For the lowering operator $F=\sqrt{\kappa}|0\rangle\langle1|$, $R=\kappa$ with the excited launch, even though a freely decaying qubit alone can emit at most once. For three equally weighted Pauli jumps $`F_i=\sqrt{\kappa/3}\,\sigma_i`$, $d(\rho)=\kappa(1-|\mathbf r|^2/3)$ for Bloch vector $\mathbf r$. A pure port alone gives $2\kappa/3$, while a maximally entangled preparation gives $\kappa$.

## A second way to quantify the same limit

The distance in diamond norm to the set of Hamiltonian generators is

```math
 \inf_{G=G^\dagger}\|\mathcal L+i[G,\cdot]\|_\diamond=2R .
```

Here the diamond norm is the completely bounded trace norm on maps, with no factor of one half. For the lower bound, apply any difference to the maximizing purification. The output is traceless and Hermitian, and its expectation on the launch ray is $-R$ since commutators contribute zero. The sum of the absolute negative eigenvalues is at least $R$ and the trace norm at least $2R$.

For the upper bound remove the centered drift $H_0$. Stack the $J_a$ into a column $V$ with $V^\dagger V=S$. The jump map $`X\mapsto\mathrm{tr}_{a} VXV^\dagger`$ has diamond norm at most $R$ by trace-norm contraction under partial trace and $`\|V\|^2=R`$, also with any reference. The two anticommutator terms together have diamond norm at most $`\|S\|=R`$. This proves equality and exhibits an attaining Hamiltonian. No uniqueness of the closest Hamiltonian is needed.
