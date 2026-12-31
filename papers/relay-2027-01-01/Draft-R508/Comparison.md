# Which part of a comparison has to be a law?

**R508 · Working note after R507 · 31 December 2026**  
[Exact checks](comparison.py) · [Replay](comparison.txt)

R507 used a comparator with one retained output and a sign. The experiment needs its effective branches. Does it need the entire internal state change of an ideal two-output device? Here is a finite set of operational conditions sufficient to fix both effective branches. The proof assumes the quantum joint cone and independent calibration. It does not assume a specified swap measurement, complete positivity, covariance under all rotations, a Hamiltonian or repeatability.

## A finite characterization

Two equal complex carriers have dimension $m\ge2$. The device produces one carrier and a sign. Its **reported** branches $F_\pm$ are positive real-linear maps on all joint Hermitian matrices with trace-preserving sum $N$. This includes positivity on entangled inputs. Supply inputs in random order with equal probability. Study the averaged branches, so each is invariant under interchange. If the native device already has that symmetry no randomization is needed.

Use coordinate states $D_i$ on vectors $e_i$. Write $P(v)$ for the normalized ray projector of $v$. The following $m^2$ states form a real linear basis of Hermitian matrices,

```math
B=\{D_i\}\cup\{P(e_i+e_j), P(e_i+i e_j):i<j\}.
```

Subtracting coordinate terms isolates each real and imaginary off-diagonal entry.

Require three observations, each on independently prepared products.

1. **Returning copies.** Ignore the sign. For each $\rho$ in $B$ and each pairwise midpoint $(\rho_i+\rho_j)/2$ of distinct members, two independently prepared copies give one output in state $\rho$.
2. **No false difference.** The minus sign never occurs on two copies of $D_i$ or two copies of $P(e_i+e_j)$ for $`i<j`$.
3. **Best discrimination of distinct labels.** Feed distinct coordinate labels uniformly at random. The minus probability averages $1/2$.

Then for every pair of Hermitian inputs the effective branches are exactly

```math
\boxed{F_\pm(X\otimes Y)
=\tfrac14\left[X\mathrm{Tr}\,Y+Y\mathrm{Tr}\,X\ \pm(XY+YX)\right].}
```

Conversely these branches pass all three requirements. Hence the one-output signed rule used to build the entire R507 comparison tree follows. There is no uniqueness statement for an unobserved second output or a device with history.

## Proof

Write $N(X,Y)=N(X\otimes Y)$. Expansion on the midpoint and symmetry give
$$
4N((\rho_i+\rho_j)/2,(\rho_i+\rho_j)/2)
=\rho_i+\rho_j+2N(\rho_i,\rho_j).
$$
Thus $N(\rho_i,\rho_j)=(\rho_i+\rho_j)/2$ on every basis pair. By bilinearity $N$ is the arithmetic mean of the two partial traces on the entire joint Hermitian space. Preparing a midpoint requires independent choices on the two inputs. Reusing a single random choice would test a different state.

Let $S(x\otimes y)=y\otimes x$, $P_\pm=(I\pm S)/2$. These are the mathematical projections onto the symmetric and antisymmetric subspaces. The minus probability is represented by an effect $0\le E\le I$. Zero expectation kills a vector for a positive effect. The tested vectors $e_i\otimes e_i$ and $(e_i+e_j)\otimes(e_i+e_j)$ span the symmetric subspace by subtraction. Thus $0\le E\le P_-$. In particular every distinct ordered coordinate pair has minus probability at most $1/2$.

At the measured optimum the positive residual $P_--E$ has zero diagonal on all distinct coordinate pairs. It already vanishes on equal pairs. Its trace is zero, so $E=P_-$. This proves that $1/2$ is the attainable maximum if false differences on the specified identical pairs are forbidden. Optimality is an extra condition, not a consequence of being bounded.

Randomized ordering removes the cross terms between the two subspaces from each branch, since $S$ changes their sign. On positive matrices supported in the opposite subspace the corresponding branch has trace zero and is positive, hence vanishes. Linear extension gives
$$
F_\pm(W)=N(P_\pm W P_\pm).
$$
The two partial traces agree on the right-hand input by symmetry. Expanding its first partial trace on a product gives the boxed formula. Conversely partial trace of each projected block supplies a positive implementation and substitution verifies all the observations.

## Why each condition matters

* Without the return test a device can report the correct sign and replace its output by a fixed density. All sign statistics for one isolated comparison remain correct.
* Without the no-false-difference test split the ordinary forgetful operation equally between both reported signs. It passes the other two requirements.
* Without optimum discrimination always report plus and keep a uniformly random input. This preserves identical records exactly and never announces a false difference.
* If the observer tests identical **pure** states alone, even every one of them, the minus branch can erase its entire output and prepare a fixed density after reporting the correct sign. The plus branch of an ideal comparer and this altered minus branch pass all such tests. A midpoint of two orthogonal labels exposes the change when the replacement differs from their mixture.

For an unknown device with an unknown carrier, the basis, phase references, control of the mixtures and output-state equality checks are genuine costs. A device cannot serve as its own sole trusted source for these checks. The two-output repeat calibration in the R507 supplement still requires a separate assumption about what is retained. This theorem identifies exactly which effective operation the finite conditions buy inside a specified model.

## Finite-precision diagnostics

If each return error has trace norm at most $\delta$, the same midpoint identity bounds the error of $N$ on every tested basis pair by $3\delta$. The resulting estimate on arbitrary states depends on the conditioning of the basis expansion.

If the zero-error condition on false differences holds exactly and the mean discrimination deficit is $h$, then

```math
\|P_--E\|_1=m(m-1)h .
```

The left side is the trace of a positive residual and only the distinct ordered pairs contribute. 
Now allow every specified false-difference probability to be at most $\alpha$. Keep $h$ signed, defined as $1/2$ minus the measured average. Input randomization makes $E$ block diagonal. Write $d_i$ for its diagonal on $e_i\otimes e_i$ and $s_{ij}$ for the diagonal on the normalized symmetrized $ij$ vector $w_{ij}$. With $v=(e_i+e_j)/\sqrt2$,
$$
w_{ij}=(2v\otimes v-e_i\otimes e_i-e_j\otimes e_j)/\sqrt2 .
$$
Apply $E^{1/2}$ and the triangle inequality to obtain $s_{ij}\le8\alpha$. Counting the trace on each block separately gives

```math
\|P_--E\|_1=m(m-1)h+\sum_i d_i+2\sum_{i<j}s_{ij}
\le m(m-1)h+[m+8m(m-1)]\alpha.
```

Use the measured signed deficit, since leakage can put the measured average above $1/2$.

For a joint bound let $B_i^\vee$ be the trace-dual basis of $B$ and $`C=\sum_i\|B_i^\vee\|_\infty`$. Each joint density has expansion coefficients bounded in absolute value by $`\|B_i^\vee\|_\infty\|B_j^\vee\|_\infty`$ by trace duality. Thus the trace-norm error of $N$ on every joint density is at most $3C^2\delta$. To compare an actual sign branch with the ideal branch, first compare it with $N(P_\pm W P_\pm)$. The only errors on positive $W$ are leakage from the wrong block and loss from the right one. Their summed traces on a density are at most $`\|P_--E\|_\infty`$, by the block structure. Applying the bound on $N$ to the subnormalized projected input therefore gives the uniform branch error bound

```math
3C^2\delta+\|P_--E\|_1.
```

This concerns a single use on two carriers. Repeated conditional selection can amplify errors on rare branches.

Run `python -B comparison.py` with assertions enabled. The replay checks all required inputs and the full basis-pair identities for dimensions 2 through 5 with rational complex entries, including the four negative controls and example perturbations in the finite-error estimates. These are synthetic tests of a written proof.
