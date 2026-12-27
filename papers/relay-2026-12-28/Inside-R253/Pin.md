# Learning a commuting Hamiltonian around one local perturbation

**Daniel John Murray · Bounded Observer · R253 · 27 December 2026 UTC · Research draft**

[Guide](README.md) · [Ring theorem](Ring.md) · [Reproduce](Checks.md)

## 1 · Question

An observer who knows a list of possible terms in the Hamiltonian may still have no external clock or calibrated energy standard. When can a change at one site reveal their relative coefficients through equilibrium measurements confined to a small neighbourhood?

The answer below uses the same positive energy cost that constrained missing spectral weight in [R251](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-27/Inside-R251). With the choice of probes here, that cost is the quadratic form of a measured linear system. Its zero directions tell us exactly what the equations miss in two important cases.

## 2 · Apparatus

Work on a finite Hilbert space. Known Hermitian operators $T_1,\ldots,T_p$ commute pairwise. They can be extensive sums. The terms within each sum need not commute. Add one known local Hermitian operator $D$ with an unknown positive strength $g$. Up to a constant the Hamiltonian is

$$
 H=g\left(D+\sum_{j=1}^p x_j T_j\right).
$$

We seek the real ratios $x_j$, using repeated preparations of one stationary state $\rho$. Brackets $\langle A\rangle$ mean $\mathrm{Tr}(\rho A)$. The commutator convention is $[A,B]=AB-BA$. A pin is the added local term $gD$. We assume its location, form and sign, a known family of generators, and the ability to measure the specified static expectations.

Let $Q_i=[D,T_i]$ and form the real matrix and column

$$
 M_{ij}=\langle[T_j,Q_i]\rangle,\qquad b_i=-\langle[D,Q_i]\rangle.
$$

The $Q_i$ are anti-Hermitian and the measured operators are Hermitian. Stationarity gives $0=\langle[H,Q_i]\rangle$, hence **$Mx=b$**. The Jacobi identity and mutual commutation make $M$ symmetric. At most $p(p+1)/2+p$ real expectations are required, before exploiting further symmetries. An expectation can require many measurements on independent preparations.

**Locality.** Suppose each $T_i$ is a sum of operators of support diameter at most $R$ on a given graph. Disjoint supports commute, as for tensor products or even fermion operators. Only terms meeting the support of $D$ enter $Q_i$. A second commutator can enlarge that support by at most another $R$. All the equations use only the reduced state within distance $2R$ of the pin. There is no boundary-size or total-volume term. The geometry, generator list and locality of the interactions are inputs. The result does not reconstruct a geometry from scratch.

## 3 · What makes the equations decisive?

For $K=\sum_j v_j T_j$ we have $[D,K]=[H,K]/g$. Therefore

$$
 v^T M v=\frac{1}{g}\langle[K,[H,K]]\rangle.
$$

In a joint eigenbasis of $H,\rho$ write energies $E_a$ and populations $p_a$. Expanding the two products and grouping ordered pairs gives

```math
 v^T M v=\frac{2}{g}\sum_{E_a<E_b}
 (E_b-E_a)(p_a-p_b)|K_{ab}|^2 .
```

Every term is nonnegative for passive populations, meaning $p_a\geq p_b$ whenever $`E_a<E_b`$. The matrix is then positive semidefinite. A zero direction is exactly a combination with no matrix elements between levels of different energy and different population.

**Strict populations.** For a finite positive-temperature Gibbs state every distinct energy has a distinct population per eigenvector. The kernel is therefore exactly the set of $v$ with $[H,K]=0$, equivalently $[D,K]=0$. The same holds for any strictly decreasing function of energy giving the state. Linear independence of the commutators $[D,T_j]$ over the reals suffices for unique recovery at every such temperature, even when the temperature is unknown. The argument uses no measured value of the temperature.

**Simple ground state.** The kernel consists exactly of the combinations $K$ for which the ground vector is an eigenvector. In this case a nonzero direction is a genuine ambiguity of the entire ground-state record. Changing $x$ by a sufficiently small multiple of $v$ leaves that ground vector an eigenvector. It stays lowest because the original positive gap exceeds twice the norm of a sufficiently small perturbation. In particular no other static observation of that state can remove this ambiguity.

In either case a nonsingular $M$ uniquely identifies the ratios within the model. The converse statement about all observations in the preceding paragraph is specific to the simple ground state. A zero direction for a thermal state may change its populations. A different protocol could read those. An additive identity term always escapes these commutators.

## 4 · A check on the price of finite precision

Let the observed symmetric matrix and column be $\widehat M,\widehat b$. Suppose the spectral-norm error and Euclidean error are bounded by $e,d$ respectively. Let $s$ be the smallest eigenvalue of $\widehat M$. If $s>e$ and $\widehat x=\widehat M^{-1}\widehat b$, then

```math
 \|\widehat x-x\|_2\leq
 \frac{d+e\|\widehat x\|_2}{s-e}.
```

Indeed $`s\|\widehat x-x\|\le d+e\|x\|`$ by substitution. Apply the triangle inequality and rearrange. For two unknowns with absolute error at most $\epsilon$ per matrix and column entry take $e=2\epsilon$, $d=\sqrt{2}\epsilon$. The [interactive page](index.html) uses this conservative bound. If $s\le e$ it withholds a certificate. This does not prove ambiguity. The bound requires justified errors on measured expectations and the correct model, including stationarity. The page uses synthetic errors and supplies no experimental confidence level.

## 5 · A genuinely interacting example

On an open spin chain let $T_1=\sum_i Z_i$, $T_2=\sum_i Z_i Z_{i+1}$ and put $D=X_0$ on an interior site. The two totals commute. Put $S=Z_{-1}+Z_1$. For a real combination $K$ only $Z_0(v_1+v_2 S)$ affects the pin. Since $S$ takes at least two values and $[X_0,Z_0]\ne0$, $[D,K]=0$ forces $v_1=v_2=0$. In a finite positive-temperature Gibbs state three sites suffice. A direct form of the equations is

```math
 \begin{pmatrix}
 \langle X_0\rangle & \langle X_0 S\rangle \\
 \langle X_0 S\rangle & \langle X_0 S^2\rangle
 \end{pmatrix}
 \binom{x_1}{x_2}
 =
 \binom{\langle Z_0\rangle}{\langle Z_0 S\rangle}.
```

This divides both sides of the commutator system by $-4$. [Numerical tests](pin.txt) compare all full-chain equations with a three-site partial trace on 144 five-spin thermal examples. At infinite temperature the commutators have zero expectation. The field and interaction then escape this record completely.

## 6 · Relation to existing methods

[Qi and Ranard](https://arxiv.org/abs/1712.01850) studied Hamiltonian reconstruction from one eigenstate. [Bairey, Arad and Lindner](https://arxiv.org/abs/1807.04564) developed local reconstruction using stationarity and local measurements. Our calculation uses that established approach. The specific choice of probes here makes the unknown generator commute with the bare Hamiltonian. It converts the equations into a positive energy-cost matrix and supplies a neighbourhood and kernel criterion. We have not established historical priority.

Neither identification within a chosen family nor small residuals prove the family is correct. The [ring example](Ring.md) includes the error obtained when the experimental observables have been transformed but the analysis uses their original form. Generic noncommuting totals, unknown support, arbitrary states and robustness as a gap closes all require separate work.
