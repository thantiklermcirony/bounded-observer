# A score bound on the largest local eigenvalue

**Bounded Observer R529 · Paper proof for review**

Use any finite bipartite state and local binary sign observables. The state may be mixed or conditional on a remote result obtained independently of the edge questions. With indices modulo three define

$$
Y=\sum_i\langle A_i(B_i-B_{i+1})\rangle,\qquad
\delta=3\sqrt3-Y .
$$

**Claim.** For either local marginal $\rho$, its largest eigenvalue $p$ satisfies

```math
(2p-1)_+^2\le\frac8{\sqrt3}\delta,\qquad
\Pr[E]\le\min\left(1,\frac{1+\sqrt{8\delta/\sqrt3}}2\right)
\mathrm{Tr}\,E
```

for every local effect $0\le E\le I$, where $t_+=\max(t,0)$. At the maximum score, a local outcome of probability one therefore costs at least two units of trace. No optimality of the noisy constant is claimed.

## Proof

Purify on a spectator. Replace each Hermitian contraction $M$ by the reflection with block rows $(M,\sqrt{I-M^2})$ and $(\sqrt{I-M^2},-M)$, using the same embedding into the first block for all questions at a site. The scores and nonzero marginal eigenvalues are preserved. Write $\psi$ for the resulting unit vector. Put

$$
D_i=(B_i-B_{i+1})/\sqrt3,\qquad
H_i=(A_i-A_{i-1})/\sqrt3,\qquad
T_A=\sum_i A_i,\quad T_B=\sum_i B_i .
$$

Expansion of the squares gives

```math
\sum_i\|(A_i-D_i)\psi\|^2+\tfrac13\|T_B\psi\|^2
=\frac{2\delta}{\sqrt3}
=\sum_i\|(B_i-H_i)\psi\|^2+\tfrac13\|T_A\psi\|^2 .
```

Indeed $\sum_i D_i^2=3I-T_B^2/3$ and $\sum_i H_i^2=3I-T_A^2/3$. Both cross terms give the same score, by cyclic reindexing.

Consider Alice and suppose $p>1/2$. Let $a$ be her top Schmidt vector and $g=2p-1$. For any Hermitian $X$ at Alice and Hermitian $Z$ on the other side of this cut,

```math
\|(X-Z)\psi\|^2\ge g^2\mathrm{Var}_a(X).
```

To see this, write the Schmidt coefficients as $\sqrt p,\sqrt{p_j}$ for the leading and remaining components. For a fixed remaining direction let $x=\langle j|X|a\rangle$ and $z$ be the corresponding transposed matrix entry of $Z$ in the remote Schmidt basis. The two off-diagonal components of the squared norm contribute

```math
|\sqrt p\,x-\sqrt{p_j}\,z|^2+
|\sqrt{p_j}\,x-\sqrt p\,z|^2
\ \ge\ \frac{(p-p_j)^2}{p+p_j}|x|^2
\ \ge\ g^2 |x|^2 .
```

The first inequality minimizes over $z$. The second uses $p_j\le1-p$ and $p+p_j\le1$. A local null direction contributes at least $p|x|^2$ even if it has no remote partner. Summing proves the estimate.

Now $x_i=\langle a|A_i|a\rangle$ belongs to $[-1,1]$. Since $`\sum_{i<j} x_i x_j\ge-1`$ by minimizing successively at endpoints of the cube,

```math
\sum_i\mathrm{Var}_a(A_i)=3-\sum_i x_i^2
\ge 1-\left(\sum_i x_i\right)^2 .
```

Also $`g^2(\sum_i x_i)^2\le p\|T_A a\|^2\le\|T_A\psi\|^2`$. Combining the estimates gives

```math
g^2\le\sum_i\|(A_i-D_i)\psi\|^2+\|T_A\psi\|^2
\le(2/\sqrt3+2\sqrt3)\delta .
```

For Bob, take his top Schmidt vector across the other cut, use $B_i,H_i$ in the variance estimate and bound $`\|T_B\psi\|^2`$ by the first expansion. This gives the same constant. For $p\le1/2$ the positive part vanishes. Finally $\rho\le pI$ gives the stated effect bound on the original system, including for a measurement compressed from an enlarged space.
