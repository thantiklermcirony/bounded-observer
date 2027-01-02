# Finite loss from a loop conflict

**R562 · Written bounds**  
[Experiment and limiting theorem](Spectral.md)

Let $`e_n^*=1-S_n^*`$ in the stated experiment. Restricting to the same ordered orthonormal basis for reading and writing at each vertex gives error $b_n$ optimized over these local bases. Write $P_a(x)$ for their letter projectors and $D_n(P)=\langle P,(I-T^n)P\rangle$ for the error of one such choice. The tuple inner product averages over the $q$ letters.

## 1. Restricting to basis codes costs at most a factor 18 in error

For all $n\ge1$,

```math
 b_n/18\le e_n^*\le b_n .
```

Choose a maximizing code $F,N$ with pure preparations, possible by linearity at each site and letter. Put $L=I-T^n$ and $`\epsilon=e_n^*`$. Both tuples have norm at most one. By $T^n\ge0$,

$$
 \langle F,LF\rangle+\langle N,LN\rangle\le 2\epsilon .
$$

Thus $\langle N,F\rangle\ge1-2\epsilon$ by Cauchy–Schwarz in the $L$ seminorm. At a vertex with preparations $\psi_a$, form the isometry $V\psi=\bigoplus_a\sqrt{N_a}\psi$ and matrix $Y$ with columns $\psi_a$. Normalizing the component of $V\psi_a$ in slot $a$ gives orthonormal vectors $z_a$ across slots. Use any unit vector in that slot if the component vanishes. Then

```math
 \sum_a\|V\psi_a-z_a\|^2
 \le2\sum_a(1-\langle\psi_a,N_a\psi_a\rangle).
```

The closest isometry to $VY$ in Frobenius norm can be chosen as $VW$, with $W$ a unitary polar completion of $Y$. Indeed in singular vector bases the minimum is the sum of squared distances of singular values from one, achieved inside the range of $V$. Therefore the columns of $W$ differ from $\psi_a$ by at most the displayed bound in summed squared norm. Passing to rank-one projectors costs a factor at most two. Averaging gives a basis tuple $P$ with $`\|F-P\|^2\le8\epsilon`$. Since $0\le L\le I$, the triangle inequality gives $D_n(P)\le(\sqrt{2\epsilon}+\sqrt{8\epsilon})^2=18\epsilon$.

## 2. A spectral and a loop obstruction

Let $\lambda_j$ be the eigenvalues in increasing order of $I-T$ on the **pointwise traceless** bundle. The letter fields of a basis are orthonormal in the single-field inner product and their span splits into the constant identity and $q-1$ pointwise traceless directions. The minimum possible sum of Rayleigh quotients over $q-1$ orthonormal vectors is the sum of the $q-1$ smallest eigenvalues. Therefore

$$
 b_n\ge q^{-1}\sum_{j=1}^{q-1}\bigl[1-(1-\lambda_j)^n\bigr].
$$

This can vanish in the [four-letter example](Spectral.md) even when $b_n$ is positive. A complementary obstruction uses actual loop conflict.

For each unoriented edge let $w_e=2\pi_x p_{xy}$ be the stationary probability of traversing it in either direction. Let $H,K$ be two closed walks from the same root, also denoting their holonomy matrices by the same letters. Let $m_e$ count traversals by both walks combined, in either direction. If at least one edge occurs, then

```math
 b_n \ \ge\ \frac{\|HK-KH\|_F^2}{4q\sum_e m_e^2/w_e} .
```

In the chosen endpoint bases let $\delta(U)$ be the Frobenius norm of the off-diagonal part of a transport matrix divided by $\sqrt q$. It is the distance between the transported and target projector tuples in Frobenius norm divided by $\sqrt{2q}$. Thus it is invariant under reversing an edge and subadditive under composition. Here $D_1(P)=\sum_e w_e\delta(U_e)^2$. Subtract the diagonal of $H$ in the first argument of the commutator, then subtract the diagonal of $K$ in the remaining term. Since the diagonal contractions have operator norm at most one,

```math
 \|[H,K]\|_F\le 2\sqrt q\,(\delta(H)+\delta(K))
 \le 2\sqrt q\sum_e m_e\delta(U_e).
```

Weighted Cauchy–Schwarz and $D_n(P)\ge D_1(P)$ finish the proof. Together with section 1 this forces loss even with arbitrary unassisted encoding and decoding. The bound weakens when the conflicting routes have tiny weight.

## 3. A constructive upper bound

Choose a spanning tree. Let $H_e$ denote the fundamental holonomy of each chord in tree frames. Define

```math
 \kappa^2=\sum_{e,f\ {\rm chords}}w_e w_f\|[H_e,H_f]\|_F^2,
 \qquad C_1=0,\quad C_j=\max(q^2j(j-1)^2,1+6C_{j-1}).
```

Use the simultaneous diagonalization estimate in [R561](../Draft-R561/Stability.md) on the Hermitian real and imaginary parts of $\sqrt{w_e} H_e$. Their total off-diagonal squared norm is unchanged, and their total commutator squared norm is $\kappa^2$ by the parallelogram identity in both slots. All four choices of adjoint on a pair of unitaries have the same commutator norm by multiplication by unitaries. A real orthogonal change of tuple coordinates reduces to at most $q^2$ nonzero Hermitian matrices. The estimate gives a common basis with total squared off-diagonal norm at most $C_q\kappa$. Propagate it along the tree. All tree edges now have zero cost and $D_1(P)\le C_q\kappa/q$.

The constant identity accounts for exactly $1/q$ of the spectral weight of every such tuple. Jensen's inequality on the rest, using $0\le T\le I$, gives

```math
 b_n\le\frac{q-1}{q}
 \left[1-\left(1-\min\left\{1,\frac{C_q\kappa}{q-1}\right\}\right)^n\right].
```

The constants are conservative and the tree affects this estimate. All tests are unchanged by local frame rotations. Neither bound requires an embedding of the graph in a metric space.

[The script](spectral.py) checks the spectral, edge, commutator and Jensen inequalities on sampled bases of weighted four-vertex graphs, along with the limiting signed spectral formula. The optimization, rounding factor and simultaneous diagonalization argument are written proofs.

