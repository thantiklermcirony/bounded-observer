# The same ground state with a different charge gap

**R257 · A local interaction that leaves all one-particle transport intact**

[Guide](README.md) · [Graph and notation](Pair.md) · [Transition lines](Web.md) · [Calculation](transfer.py) · [Results](transfer.txt)

A ground-state winding can signify a real degeneracy. Does that settle whether a charged particle can be added at zero energy? We can answer with two systems whose ground energies, ground vectors and adiabatic transport agree at every regular twist. Even the full Hamiltonians in the ground particle-number sector coincide.

## 1 · Keep the states, change the cost

Let $h=h_1$ be the undelayed pole example in [Pair](Pair.md). Use fermionic second quantization on its sixteen orbitals, number operator $N$ and the two occupation operators $n_1,n_2$ at port $U$. Compare

$$
H_A=d\Gamma(h),\qquad H_B=d\Gamma(h)+n_1n_2-\frac{N-1}{64}.
$$

The added terms are an onsite repulsion, uniform chemical potential and constant. They vanish identically at $N=1$. Away from the eight corners $h$ has exactly one negative eigenvalue $e_1$, hence the free system has a simple one-particle ground state. At a corner there are two zero levels and all the others are positive. The free system then has degenerate ground states in sectors 0, 1 and 2. The interaction leaves the crossing inside sector 1 while raising the other sectors.

**Proposition.** For every twist, all ground states of $H_B$ are in sector 1. Every other sector has energy at least $1/64$ above its ground energy $e_1$. Thus both systems have the same ground-energy function and the same ground projector at every regular setting. Only the free system permits transfer of a unit charge at zero cost at a corner.

## 2 · Uniform inequalities

Write $e_1\le e_2\le\cdots$ for the eigenvalues of $h$. A vector has components $(u,v,y)$ on $U,V$ and the outer sites. Completing squares gives

```math
\langle h\rangle=\|u+v\|^2-\langle v,Mv\rangle+
\|D^{1/2}(y+D^{-1}W_1^\dagger v)\|^2 .
```

Hence $e_1\ge-0.11$. Testing on the two-dimensional space $u=-v,\ y=-D^{-1}W_1^\dagger v$ gives $e_2\le0.055$ since the norm squared is at least $`2\|v\|^2`$. Restricting to $v=0$ gives $e_3\ge1$ by min-max. The signs $e_1\le0\le e_2$ follow by inertia.

Take a unit vector in the span of the first two levels. Then $`\|h(u,v,y)\|\le0.11`$. The first and last rows and the outer bound from Pair give

```math
\|v\|\le\|u\|+0.11,\qquad \|y\|\le0.11+0.61\|v\|.
```

If $`\|u\|\le1/2`$ then $`\|v\|\le0.61`$ and $`\|y\|<0.49`$, contradicting normalization. Thus the two singular values of the port projection of this low subspace are both greater than $1/2$.

## 3 · Repulsion lifts the charged pair

Let $\ell$ be the normalized wedge of the two lowest eigenvectors, and $d$ the normalized wedge occupying both port orbitals. The squared overlap $w=|\langle d,\ell\rangle|^2$ is the squared determinant of that projection, so $w>1/16$.

In sector 2 subtract $e_1$. The free energy of $\ell$ is $e_2\ge0$ and all other free energies are at least $e_3\ge1$. The added repulsion is the projector onto $d$. Thus before the chemical shift the excess is bounded below by the least eigenvalue of

$$
I-|\ell\rangle\langle\ell|+|d\rangle\langle d|.
$$

On the two-dimensional span the eigenvalues are $1\pm\sqrt{1-w}$ when the vectors are independent. The identical-line case gives the identity. The minimum is at least $w/2>1/32$. The shift subtracts $1/64$, giving the claimed lower bound.

For $N=0$ the energy excess is $1/64-e_1\ge1/64$. For $N\ge3$ it is at least $N-2-(N-1)/64$ since the repulsion is positive. This proves the proposition for the full many-body Hilbert space.

**What would work.** Ground-state comparisons miss the difference. Direct transfer spectroscopy, with the cost and measurement of the transferred charge specified, distinguishes it. All number-conserving time evolution started in the one-particle sector also agrees, provided one applies the same number-conserving drives. The comparison assumes a fixed energy convention for adding charge. The repulsion itself opens a chemical-potential interval permitting the charge plateau.

The [numerical test](transfer.txt) checks all 120 two-fermion states at 72 settings, including all corners. The calculation does not supply the all-settings bound, which comes from the argument above.
