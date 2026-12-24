[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R108/Journey/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A travelling register that returns to its starting site

[R108](../README.md) · [Single-pass error](Accuracy.md) · [Fields and stress](Energy.md) · [Causal test](Cone.md) · [Arithmetic](../../../../papers/observation-2026-12-24/Inside-R108/Journey/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R108/Journey/results.txt)

**The moving carrier is also the clock.** It visits three electric sensors, carries their readings to a comparison circuit, returns through the circuit, and leaves two copies of the decision along the route. The closer copy is at the exact launch site. All link rules are fixed in the material description. Nothing at a distant station is told to switch at a prescribed instant.

This is a quantum lattice construction with a single homogeneous metric variable. It assumes a particular transport law and a particular coupling on each sensing edge. We give a bound on early arrival, and also prove that arrival is not exactly impossible at arbitrarily early positive times in this finite Hamiltonian model. That distinction matters for interpreting the result.

## 1. The signal and what the answer means

Take $6\pi G_{\rm N}=\hbar=c=1$. Write $t=\tau/A$ for proper time in units of the exposure spacing. The physical scale of the homogeneous room is $R$. A free comoving electric displacement $d=b\kappa/A$ in one direction gives the dimensionless proper signal $m=b/R^2$, with $1\le b\le2$ and $\kappa=10^{-5}$. Two extra orthogonal fluxes balance the background. We compare two unloaded templates on $t_i=-1/16$ through $t_f=t_i+6$.
$$
R_E^3=1+ut,\quad 1\le u\le4,\qquad
R_B^3=\sqrt{\frac{1+(w+v(t-1))^2}{1+(w-v)^2}},
\quad |w|\le3,\quad 2\le v\le3.
$$
E is the expanding flat Einstein solution with a massless homogeneous scalar. B is a specified homogeneous turning law coupled to the same type of scalar. Section 3 of [Energy](Energy.md) bounds the distortion when the field and reader also gravitate in the chosen reduction. A change of canonical variables that transforms the whole material law is not distinguished by this comparison.

The three target sample times are $0,1,2$. For their readings $m_i>0$ put $z_i=m_i^{-3/2}$ and $Q=(z_0+z_2)^2/(4z_1^2)$. The $z_i$ are proportional to the local volume scale. In E, $Q=1$. In B, put $s=1+w^2$ and $r=Q-1$. Strict convexity of $\sqrt{1+x^2}$ gives $r>0$. Squaring the expression for the endpoint sum gives $sr(sr+s-v^2)=v^2$. If $r\le0.06$, the left side is at most $0.6(0.6+10-4)=3.96$, impossible. Thus $Q>1.06$ even for some triples entirely on the expanding side.

Relative reading errors below 0.003 multiply $Q$ by a factor between $1/F$ and $F$, with $F=(1003/997)^3$. This keeps E below 1.019 and B above 1.041. Store a one if $Q>1.03$, otherwise zero, assigning zero to any triple containing an invalid zero bin. This is a decision between two prepared families. More general sources can mimic their readings.

## 2. A local hopping law

Use an even integer $M=10^{34}$, $`m_*=M/2`$, $\Omega=\pi/6$ and

```math
h_j=\frac{\Omega}{2}\sqrt{(j+1)(M-j)},\qquad 0\le j<M.
```

A path of $M$ bonds with these hopping matrix elements is the symmetric sector of $M$ identical two-state systems with generator $\Omega\sum_j X_j/2$. The site index counts the number of flips. From site zero its position at time $t$ has exactly the binomial law with $M$ trials and
$$
p(t)=\sin^2(\Omega(t-t_i)/2).
$$
At $t_f$ it reaches site $M$ with certainty in the undisturbed model. The standard weighted transfer construction is due to [Christandl et al.](https://arxiv.org/abs/quant-ph/0309131). We use the distribution over the entire journey and a two-lane return.

The **physical** network has one home at 0, two parallel internal lanes at each site $`1,\ldots,m_*-1`$, and one common tip at $`m_*`$. The lanes lie on the same sequence of cells. Each bond connects adjacent cells. In the one-carrier sector all internal register operations are applied to the arriving carrier and only specified local degrees of freedom. The reverse hopping block is the adjoint of the forward one. Thus the rule can also be written as nearest-neighbour exchange of an occupied and an empty local site, transforming the payload in transit, restricted to one excitation.

Label bonds by their destination $l$ on the outward trip. In either lane the block is $h_{l-1}B_l$ except at the two ends. The launch blocks are each $h_0 B_1/\sqrt2$. The two blocks entering the tip are $`h_{m_*-1}I`$ and $`h_{m_*-1}W`$. Here $W$ is a self-adjoint unitary that copies a computed flag into a returning bit by controlled NOT. It acts only on the carrier. A common positive diagonal energy is added in the energy account. The memory bits outside the carrier are attached to individual bonds.

## 3. Exactly how the route works

The payload carries three $N=2^{24}$ level registers, blank computational scratch, and a blank return bit. Each pointer starts in the normalized sine state

```math
a_j=\sqrt{2/(N+1)}\sin(\pi(j+1)/(N+1)),\qquad 0\le j<N .
```

All other cells in the transport network are empty. The material profile is as follows.

1. Bond $1$ and bond $l_b=M/10000$ each copy the travelling return bit into a different blank stationary bit by a controlled NOT. They do nothing to a blank return bit on the way out.
2. For $i=0,1,2$, the bond $l_i=\lceil M p(i)\rceil$ acts on pointer $i$ with $\exp[-i(\pi/8) J_i X_{l_i}]$, where $J_i|j\rangle=j|j\rangle$. $X_l$ is a bounded version of the **local** proper electric field in signal units. [Energy](Energy.md) defines it. Both lane labels at a site address the same physical field on that link.
3. After the third sensor, fixed links rotate the three registers from phase to digital bins and compute the decision into a scratch flag. [Circuit](Circuit.md) gives the boolean comparison, error convention and a reversible compilation bound. Remaining links carry the identity.
4. The two tip contacts differ by $W$. This difference is what allows the record to survive a return. The other gates on the way back undo the computational circuit and encounter the sensors again. The returning bit is outside these operations. Later fields need not equal their outward values.

Each site has a fixed role, without a separate trigger clock. The coordinate $t$ specifies the solution and the timing of an eventual inspection. The numbers $l_i$ are set at construction. No command is issued at the three sample times.

## 4. Fold the chain exactly

On the interior take the symmetric and antisymmetric combinations of the two lanes. The incoming matrices at the tip are then $`\sqrt2 h_{m_*-1}P_+`$ and $`\sqrt2 h_{m_*-1}P_-`$ with $P_\pm=(I\pm W)/2$. The launch excites only the symmetric lane. That lane and the $P_+$ tip subspace are invariant, even when the interior operations do not commute with $W$. On-site evolution commutes with $W$ at the tip.

For calculation use a chain with $M$ bonds. Its first half uses the same $B_l$ with $`B_{m_*}=I`$. Its second half uses $B_{M+1-l}=W B_l^\dagger W$. Reflection of positions times $W$, denoted $\mathcal R$, commutes with the chain Hamiltonian. Identify the physical symmetric-lane space with the positive eigenspace of $\mathcal R$ by sending

```math
|j\rangle\psi\ \longmapsto\
\frac{|j\rangle\psi+|M-j\rangle W\psi}{\sqrt2},\qquad j<m_* .
```

At the middle use just $`|m_*\rangle\psi`$ with $P_+\psi=\psi$. This reproduces both end factors and every interior block. It works for the full quantum field on a common metric trajectory. To compute the physical evolution we may evolve from the left only, obtaining $\zeta$, and then form $(I+\mathcal R)\zeta/\sqrt2$. A norm error on the unfolded path costs at most $\sqrt2$ times as much after this step. The gravitational source must be computed on the physical state.

## 5. Why the return can remember

First use static register gates with no free internal evolution except a common scalar. Write $C_j=B_j\cdots B_1$, $C_0=I$ on the unfolded path. The block-diagonal unitary with entries $C_j$ conjugates ordinary hopping to the decorated hopping. Thus at full transfer the payload changes by $C_M$ up to phase. After folding, its home transformation is $W C_M=U^\dagger W U$ where $`U=B_{m_*}\cdots B_1`$. This is a nontrivial operation even though the position returns exactly.

On a tree with static unitary links one could assign each vertex the ordered product along its unique path from home. Conjugating removes every link gate, so **the amplitude to return home is a scalar multiple of the identity on the whole payload and any included memories**. This requires scalar on-site energies and no independent internal dynamics. On the two-lane network the product round the loop is $U^\dagger W U$, up to orientation. It cannot be gauged away unless it is identity. The ordinary open-chain history construction is related to [Feynman's Hamiltonian computation](https://authors.library.caltech.edu/records/q2nej-gkv15). Here the return and its physical memory are part of the test.

When the signal changes, the return operation in the controlled approximation becomes $U_{\rm back}^\dagger W U_{\rm out}$. Only the sampling rotations differ between $U_{\rm out}$ and $U_{\rm back}$. If $W$ were removed, the fixed computation would cancel before any return bit could be copied. With $W$, the flag is written into the return bit before the inverse circuit and the later sampling rotations. Those rotations cannot alter its outcome probabilities. [Accuracy](Accuracy.md) quantifies the approximation, including time uncertainty, field disturbance and imperfect arrival at the inspection time.
