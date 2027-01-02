# The finite runs show two different speeds

**R561 · Local expansion with numerical tests · No claim of equilibration**  
[Four chains](experiment.py) · [Full transcript](experiment.txt) · [Prediction from the width alone](slow.py) · [Results](slow.txt)

The simulation did **not** show the large-penalty scalar regime predicted by [R560](../Draft-R560/Microscopic.md). Instead it showed very slow modes alongside fast ones. This led to a separate, local formula for estimating the ring cost. The formula was developed after looking at these runs. It has no fitted coefficient, but these are exploratory checks on the same data.

## 1. What was tried

Use five doors, $q=3$, one layer, the whole determinant, price five and rest one half. Fix the fifth link to identity by the two frame changes. Run 4,000 Metropolis proposals in each of four chains, with $\beta=10^4,10^8$ and either identity or random commuting diagonal starting links. An update left-multiplies one of the first four links by a symmetric unitary increment. Its eigenvectors come either from a random Hermitian matrix or from a different, unchanged link. Both choices have inverse symmetry conditional on the other links. The target is the [original microscopic weight](../Draft-R560/reference/stack_holds_it.py). The log determinant and ring expression were cross-checked against the original functions at every saved state.

The [saved arrays](states/README.md) contain 40 snapshots per chain at spacing 100 and the final links separately. An early diagonal snapshot had additional exact invariant modes. The initial general-purpose window checker rejected it. The sampler now retains those modes at zero transfer and records their occurrence. No such point was silently dropped. The chains are short, correlated and lack a convergence certificate. At high penalty the mean late one-trip deficit was about 0.7 instead of near zero. The control phase remained active. A mean ring cost near a predicted value would be a weak test on its own.

## 2. A local calculation for separated phases

In suitable fixed left and right frames let $U_i(t)=e^{itH_i}D_i$, with $D_i$ diagonal unitary, $H_i$ Hermitian. Write $`z_i^{ab}=(D_i)_{aa}\overline{(D_i)_{bb}}`$, $`x_i^{ab}=(H_i)_{ab}`$ and $K_{ab}=D^2-|\sum_i z_i^{ab}|^2$. Assume $K_{ab}>0$ for every distinct pair and expand at fixed matrices. Let $\Pi_{ab}$ project perpendicular to the span of the constant vector and $z^{ab}$ in door space. Differentiating $U_i U_j^\dagger U_k-U_k U_j^\dagger U_i$ gives, in entry $ab$, the three-row minor of $[1,z^{ab},x^{ab}]$ times a phase and possibly a sign. The two conjugate entries cancel the factor one half in the square cost. Cauchy–Binet yields

```math
 S=t^2\sum_{a<b}K_{ab}\|\Pi_{ab}x^{ab}\|^2+O(t^3).
```

On the other hand the width $W_A=I-XX^\dagger$ obeys the exact least-squares identity

```math
 \langle Z,W_A Z\rangle_F
 =\min_B D^{-1}\sum_i\|Z-U_i B U_i^\dagger\|_F^2 .
```

Complete the square in $B$ to see this. At zero, diagonal matrices span its kernel of dimension $q$. The off-diagonal matrix units have positive widths $K_{ab}/D^2$. Set $`Z=\mathrm{diag}\,v+tA`$, $`B=\mathrm{diag}\,v+tB'`$. The linear residual on $ab$ is $`A_{ab}-z_i^{ab} B'_{ab}-i x_i^{ab}(v_b-v_a)`$. Minimizing over both off-diagonal corrections projects away exactly the same two columns as before. Including both orders yields a graph Laplacian on the slow diagonal sector with edge weights

```math
 c_{ab}=\frac{2t^2}{D}\|\Pi_{ab}x^{ab}\|^2,\qquad
 S=\frac D2\sum_{a<b}K_{ab} c_{ab}+O(t^3).
```

To justify the minimization, in the diagonal and complementary splitting the width blocks have orders $O(t^2), O(t), F+O(t)$ with $F$ positive definite, by the variational formula and the fixed gap. The lowest $q$ eigenvalues are $O(t^2)$ by testing the diagonal sector. In their eigenvector equations replacing the fast inverse $(W_{ff}-\lambda I)^{-1}$ by $W_{ff}^{-1}$ changes the slow equation by $O(t^4)$. The fast coordinate thus agrees to first order with the minimizing correction. Projection of an orthonormal slow frame to diagonal coordinates changes its Gram matrix by $O(t^2)$. This proves the second-order effective operator, even when some slow eigenvalues coincide.

**How to read it.** Use only $W_A,q,D$. Project a generic Hermitian test matrix onto its lowest $q$ modes and diagonalize that projection. When the limiting diagonal entries are separated the recovered basis is accurate to $O(t)$ up to phases and permutation. The code chooses the best separated of 16 fixed tests. Estimate $K$ by $D^2$ times the width on the resulting matrix units, accurate to $O(t)$. Estimate $c$ from minus the off-diagonal entries of the slow spectral part of $W_A$ compressed onto the recovered letter projectors, accurate to $O(t^3)$ since the slow part itself is $O(t^2)$. This is an operator measurement requirement, stronger than a list of eigenvalues or a single probability.

## 3. Results and failure control

Each row uses the final 20 snapshots of that chain. Transfer is averaged over a uniformly mixed traceless probe and times 1 through $N$.

| Penalty | Start | Worst relative cost error | Reflection at 1,000 | Reflection at 100,000 | Control at 100,000 |
|---:|---|---:|---:|---:|---:|
| $10^4$ | Central | 0.0002380 | 0.50076 | 0.50000 | 0.35092 |
| $10^4$ | Spread | 0.0002946 | 0.50021 | 0.50001 | 0.34914 |
| $10^8$ | Central | 0.00000324 | 0.37567 | 0.50107 | 0.35561 |
| $10^8$ | Spread | 0.00000366 | 0.37575 | 0.50097 | 0.34597 |

For a regular perturbation $t=\beta^{-1/2}$ with all fast widths strictly between zero and one and a connected leading slow graph, the window $1\ll N\ll\sqrt\beta$ resolves only $q(q-1)$ fast modes. By the [window identity](Half.md) they contribute $q/[2(q+1)]$, or $3/8$ here. For $N\gg\sqrt\beta$ all traceless modes contribute and the average approaches one half. These are conditional limits on this family. The control at phase $\pi/2$ still sees fast modes. The data explain how an apparently successful half-transfer test could be misleading.

The test on a constructed family approaching scalar links gave only **0.244 times** the true cost. The required fast gap closes there. A [global counterexample](Records.md) also rules out a universal formula from the two widths. The [three-copy measurement](Records.md) remains exact on both kinds of configurations. A new simulation would need independent mixing diagnostics and should report the phase deficits, control, slow widths and time windows together.
