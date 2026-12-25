# How much can a one-port spectrum tell us about a hidden record?

[Two or three readings with unknown phase](Rays.md) · [Overview](../README.md) · [Numerical replay](check.py) · [Thresholds](check.txt) · [Lean algebra](ReadingCost.lean) · [Reports](ReadingCost-log.txt)

The [return test](../Trace/README.md) is inexpensive in the number of settings and expensive in precision. Here is a second route using a calibrated spectral probe. On a single cycle it gives an exact range for the cost of an orthogonal route record. With one added phase control it also distinguishes a phase shift from information a reader can use.

## 1. Change the energy of a prepared state

Use the positive-link graph and update rule of the return test. Arbitrary common scalar site potentials are allowed. No root detuning or normalization is necessary. Pick a known energy $z>\lambda_{\max}(A)$ for the bare real graph $A$. The tagged model $H$ also lies below $z$. Bound the Rayleigh quotient by the scalar one on the vector of component norms.

Write $b=|o\rangle\xi$ for the unit preparation. Increase $t$ in $H+tbb^\dagger$ until the highest eigenvalue first reaches $z$. As in [R130](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/signal/Inside-R130/Ports/README.md), the reciprocal threshold is

$$
F=1/t=b^\dagger(zI-H)^{-1}b.
$$

Factor out the positive square root of $zI-H$. The remaining rank-one perturbation reaches zero when its only nonzero subtracted eigenvalue reaches one. This requires addressing the prepared vector. A potential coupled to all internal states at the origin can instead select a channel we never prepared. In a distributed apparatus this rank-one control need not be local in physical space.

Put $g=(zI-A)^{-1}e_o$. All entries are strictly positive by the connected path expansion after shifting $A$ to have nonnegative entries and shifting $z$ equally. The bare reading is $g_o$. Define the loss in reciprocal threshold $D=g_o-F$. The following identity holds with each undirected edge counted once.

```math
D=\min_f\left[
 g_o\|\xi-f_o\|^2+
 \sum_{\{u,v\}}c_{uv}\|f_v-U_{vu}f_u\|^2\right],
\qquad c_{uv}=w_{uv}g_u g_v .
```

Set $h_v=g_v f_v$. Expand using $(zI-A)g=e_o$. The expression becomes $g_o-2\mathrm{Re}\langle b,h\rangle+\langle h,(zI-H)h\rangle$, minimized at $h=(zI-H)^{-1}b$. Thus **one exact unshifted threshold at this chosen energy** equals the bare threshold precisely when all walks to the same endpoint agree on this vector. Each term must vanish. Here unshifted means no phase inserted on any link.

This is a weighted connection energy. Related mathematics includes [Cloninger and colleagues on connection resistance](https://arxiv.org/abs/2308.09690) and [Kenyon on vector bundles](https://arxiv.org/abs/1001.4028). The choice of weights, measured difference and prepared state tie the variational problem to the R130 reading.

## 2. A loop at the end of a stem

Select a simple cycle and a simple path from the origin to it meeting it only at its entrance. The stem may be empty. Write

$$
R=\sum_{\mathrm{cycle}}1/c_{uv},\qquad
\gamma=1/g_o+\sum_{\mathrm{stem}}1/c_{uv}.
$$

The symbols describe these weights, not geometric lengths. Denote by $U$ the ordered internal transformation going out along the stem, around the cycle and back. Set $L=2I-U-U^\dagger$. Its eigenvalues lie in $[0,4]$.

Discard the other edge penalties to get a lower bound. Choose local coordinates along the stem and all but the closing edge of the cycle so those transports are identities. A series of increments with total vector displacement $y$ minimizes its quadratic energy by assigning each a share proportional to the reciprocal weight. Its energy is $`\|y\|^2`$ divided by the sum of reciprocal weights. At the cycle entrance, writing $v$ in these coordinates, the reduced problem is

```math
D\ge D_*=\min_v\left\{\|\xi-v\|^2/\gamma+\|(I-U)v\|^2/R\right\}
=\langle\xi,L(RI+\gamma L)^{-1}\xi\rangle .
```

Complete the square on each eigenspace of $L$. Equality holds if the graph contains only one independent cycle, since any attached tree can copy a transported vector for zero additional penalty. The full graph's $g$ is used even when dropping edges.

Let $`d=\|(I-U)\xi\|^2=2(1-\mathrm{Re}\langle\xi,U\xi\rangle)`$. The concave function $\ell/(R+\gamma\ell)$ lies above its chord between zero and four and below its tangent at $d$. Taking expectations gives

```math
\frac{d}{R+4\gamma}\le D_*\le\frac{d}{R+\gamma d}.
```

These inequalities concern the selected loop. Only the **lower** bound transfers to $D$ without the single-cycle assumption. An orthogonal record gives $d=2$. With a bit prepared at zero, both $X$ and $iX$ write the opposite bit. The former has equal weights at eigenvalues zero and four of $L$, the latter is entirely at two. They saturate the two ends. A global phase $-I$ gives a still larger loss while writing no distinguishable information.

| Unit square, $z=5/2$ | Reciprocal threshold | Drive required |
|---|---:|---:|
| Identity | 0.755556 | 1.323529 |
| Bit flip | 0.671895 | 1.488327 |
| Bit flip times $i$ | 0.661479 | 1.511765 |
| Minus identity | 0.588235 | 1.700000 |

The square has unit hopping and zero diagonal, and its origin lies on the cycle. These numbers are predictions of the specified Hamiltonian. The [code](check.py) also checks the highest eigenvalue directly for every reported drive.

## 3. Six phases separate a bit from a phase

For a single cycle add a controllable scalar phase $\phi$ to its closing edge, using the conjugate phase in reverse. Keep $g,R,\gamma$ from the real bare graph. Now the loop operator is $e^{i\phi}U$. Define

$$
s=\sqrt{R(R+4\gamma)},\quad q=\frac{2\gamma}{R+2\gamma+s},\quad
Y(\phi)=\frac{\gamma s}{R}\left(F(\phi)-g_o+1/\gamma\right).
$$

For an eigenphase $\theta$ of $U$ this gives $s/(R+2\gamma-2\gamma\cos(\theta+\phi))$. Expand the two geometric series of the Poisson kernel and take the prepared spectral average. With $\mu_k=\langle\xi,U^k\xi\rangle$,

$$
Y(\phi)=\sum_{k\in\mathbb Z}q^{|k|}\mu_k e^{ik\phi}.
$$

For $M\ge3$ take equal phases $\phi_j=2\pi j/M$ and form $\widehat\mu_1=\sum_j Y(\phi_j)e^{-i\phi_j}/(Mq)$. Only harmonics $1+\ell M$ remain. Each $|\mu_k|\le1$. If every reciprocal threshold has absolute error at most $\epsilon$ and the other calibrations are exact, then

$$
|\widehat\mu_1-\mu_1|\le
\frac{q^{M-2}+q^M}{1-q^M}+\frac{\gamma s}{Rq}\epsilon.
$$

For the square above $q=1/16$. With **six settings** the bound is **$0.00001532+24\epsilon$** independent of internal dimension. The display rounds the first term up. This is an error bound on six threshold values, not six shots. The script tests 320 random five-dimensional choices across four probe energies. Moving further above the band reduces aliasing but amplifies measurement error. The table gives both effects.

For two alternative routes formed by the two sides of the loop, the absolute inner product of the transported states is $|\mu_1|$. Their best equal-prior pure-state discrimination probability is $(1+\sqrt{1-|\mu_1|^2})/2$, by diagonalizing the difference of the two projectors in their two-dimensional span. A marker may be inaccessible to an actual reader. This gives its full-space potential. A fixed analyzer can do worse, as the [optical data](../Evidence/README.md) illustrate. Unknown gain, phase errors, uncontrolled leakage, or additional cycles require a new analysis. Nothing in these calculations implies a trajectory can be read without changing a coherent experiment.
