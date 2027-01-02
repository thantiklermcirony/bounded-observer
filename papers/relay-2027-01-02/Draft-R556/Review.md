# Internal check of the folded two-particle proof

**Verdict.** The fold estimate and the passage to each adjacent basis state are valid for the stated uncapped, smooth-time operator. The proof even gives a common late-time threshold for all sufficiently large starts. The numbers at finite cap do not determine that threshold.

## Make the comparison precise

Work in counting-measure coordinates after the square-root multiplicity change. Write $`W=\{(V,d): d\ge1,\ V\ge2d\}`$, $P:\ell^2(\mathbb Z\times\mathbb N_{\ge1})\to\ell^2(W)$ for restriction and $`P^*`$ for zero extension. Both Hamiltonians have the same multiplication diagonal $U(d)=gf(d)$ and bounded symmetric motion. Thus $P\mathcal D(H_0)\subset\mathcal D(H)$ and $B=HP-PH_0$ extends to a bounded map. The packet lies in $\mathcal D(H_0)$ since its spectral energies are bounded on the chosen compact interval.

The relevant support condition is on **input columns**, $`B=B\,1_{\{V-2d\le C\}}`$. The two-gap moves in [the independent implementation](pair.py) allow $C=2$. When the longer gap is at least $d+3$, transferring one unit between gaps cannot tie or reverse their order. Each allowed hop has two realizations in each direction. Only the shorter gap can toggle $1\leftrightarrow2$, with one realization each way. These columns therefore agree exactly with the cylinder, including their reverse multiplicities. An input outside $W$ already satisfies $V-2d<0$. More general bounded changes within a fixed fold strip are harmless under the same support condition.

## Two integrations by parts suffice

Choose a nondegenerate closed interval strictly inside $`0<K<\pi`$. In the falling case the sine trial vector supported on sites $N+1,\ldots,2N$ gives a strict gap below $-2a$ **uniform in $K$** for a single sufficiently large $N$. The first-link change never enters this trial value. In all three cases the simple isolated ground state has a smooth local spectral projection, with phase fixed by its positive first coordinate. This gives bounded momentum derivatives in the transverse Hilbert norm on the interval. The Neumann tail estimate only needs exponential decay of the vector itself.

Let $S=L+vt$. For $V\le S/2$ the phase derivative has magnitude at least $S-V$, and $t\le 2(S-V)/v$. Two integrations by parts on the compactly supported smooth amplitude therefore give $C(1+S-V)^{-2}$ in transverse norm. The squared sum over these $V$ is $O((1+S)^{-3})$. Elsewhere in the mismatch strip, $d\ge S/4-C/2$. Enlarge to all $V$ at that fixed tail cutoff, then use Parseval in $V$. Consequently

```math
\int_0^\infty \|BF_L(t)\|\,dt\le C_1(1+L)^{-1/2}.
```

The constants can depend on the couplings and packet. This estimate controls all future times despite the infinitely long fold.

## A shorter transfer argument

Put $\psi_L(t)=e^{-itH}\delta_{L,1}$ and $s(t)=\langle\psi_L(t),PF_L(t)\rangle$, with the second slot linear. Then
$$
s(0)=\alpha>0,\qquad s'(t)=i\langle\psi_L(t),BF_L(t)\rangle.
$$
Hence $|s(t)|\ge\alpha-C_1(1+L)^{-1/2}$. For $`A_t=\{V\ge L+vt/2,\ d\le D\}`$, the same squared-sum argument below $L+vt/2$, and Parseval above $D$, give

```math
\|1_{A_t}\psi_L(t)\|\ \ge\
\alpha-C_1(1+L)^{-1/2}-C_2(1+t)^{-3/2}-C_3e^{-\gamma D}.
```

Indeed the contribution to the overlap from $A_t$ is at most the left-hand side because $`\|PF_L(t)\|\le1`$. The complement contributes at most its packet norm. No assumption about reflection, cancellation between bands or scattering completeness enters. Choose $L_0,T,D$ so each error is at most $\alpha/6$. Then probability at least $\alpha^2/4$ holds simultaneously for every $L\ge L_0,\ t\ge T$. Reality gives the reverse-time statement.

If finiteness of the mean circumference is desired, the bounded truncations $\min(V,M)$ have commutators with $H$ uniformly bounded in $M$, since each motion link changes $V$ by at most one and the diagonal commutes. Integration and monotone convergence give $\langle V\rangle_t\le L+C|t|$. The event bound supplies the linear lower estimate.

## Prior work and limits

The integrable derivative is a [Cook-type comparison](https://doi.org/10.1002/sapm195736182). [Krapivsky, Luck and Mallick](https://arxiv.org/abs/1507.01363) study ballistic center-of-mass spreading of continuous-time bound walkers. [Black, Damanik, Malinovitch and Young](https://arxiv.org/abs/2311.08612) study directional ballistic transport of surface states in a partially periodic lattice. [Damanik and Teschl, Theorem 1](https://arxiv.org/pdf/math/0509110#page=2) treat half-line binding for supercritical inverse-square tails. The longer-range attractive tail here admits the elementary sine test. These papers supply context for the method. They do not establish the folded circumference claim for this particular graph.
