# A finite head with stationary registers

**R52 · Independent test of the recording Hamiltonian**  
[Full product-space check](check.py) · [Numerical results](results.txt)

Does the spinor calculation survive when the recorded signs are genuine local degrees of freedom? **Yes, for blank registers and the specified reversible writes.** We can test this without restricting the hardware to the intended histories in advance. With four edges, the full Hilbert space has dimension 1,250. Just ten basis states belong to the two intended histories. Altering one write gives a detectable failure even though the altered Hamiltonian remains positive.

## 1. Physical basis and positive Hamiltonian

Take an even number $N\ge2$ of edges, $J=N/2$, and sites $0,\ldots,J$. The head has a path label $n=0,\ldots,N$, position $a(n)=\min(n,N-n)$ and sign $d=\pm1$. Each site $j$ has a stationary register $m_j\in\mathbb Z/5$. The orthonormal basis is
$$
 |n,d,m_0,\ldots,m_J\rangle,\qquad
 \dim\mathcal H=2(N+1)5^{J+1}.
$$
The head may be realized as a single excitation of local modes labeled by path direction and sign. The outbound mode and returning mode at a given site are distinct. There is one turning mode. The label $n$ distinguishes these modes. It is neither an extra external clock nor a measured count of elapsed ticks.

On the sign and register space define the permutation $U_k$ by adding $d$ at site $a(k)$ modulo five. For a vector with components $\psi_n$ in that space, use

```math
 B_n\psi=\sqrt{N-n}\,\psi_n+\epsilon\sqrt{n+1}\,U_{n+1}^\dagger\psi_{n+1},
 \quad 0\le n<N,
```

```math
 M=\Omega\rho\sum_{j=0}^J |m_j|_5,\qquad
 R=\Omega\sum_{n=0}^{N-1}B_n^\dagger B_n,\qquad H(x)=M+xR .
```

Here $`|m|_5=\min(m,5-m)`$ on residues $0,\ldots,4$, used as a diagonal operator. Take $\Omega>0,\rho>0,\epsilon$ real and $x\ge0$. Both terms are positive semidefinite on the **whole** product space. The forward matrix element from $n$ to $n+1$ is

```math
 \Omega x\epsilon\sqrt{(N-n)(n+1)}\,U_{n+1}.
```

It moves the head to a neighboring site and writes there. Its adjoint reverses that write on the same edge. A forward advance on the return leg uses a new edge, so a second visit adds the same sign again. The model assumes these specific number-dependent couplings and a prepared head. Local adjacency by itself does not select them.

## 2. Exact decomposition, including incorrect preparations

Let $v_j(n)$ count the times $`k\in\{1,\ldots,n\}`$ with $a(k)=j$. The launch position is unmarked. Endpoint sites receive at most one visit each, interior sites at most two. For each sign and arbitrary initial offset $r\in(\mathbb Z/5)^{J+1}$ form

```math
 \mathcal H_{d,r}=\mathrm{span}\{|n,d,r+d\,v(n)\rangle:0\le n\le N\}.
```

This is an orthogonal direct sum decomposition of the whole space, since one recovers $`r=m-d\,v(n)`$ from **any** basis label. Each edge preserves $r$ and $d$ in both directions. The diagonal term does too. Hence every sector reduces $M,R$ and their time-dependent combination. No energy penalty or assumed projection is needed to keep an exactly blank launch in its history.

On all sectors the matrix of $R/\Omega$ has diagonal $N-n+\epsilon^2 n$ and adjacent entries $\epsilon\sqrt{(N-n)(n+1)}$. The diagonal of $M/\Omega$ is

```math
 \rho\sum_j |r_j+d\,v_j(n)|_5 .
```

For $r=0$ each absolute signed count equals the number of visits because $0\le v_j\le2$. Their sum is $n$. The memory cost is now exactly $\Omega\rho n$.

For $N=4$ and $d=+1$ the intended records are

| Path label $n$ | Site | Registers at sites 0, 1, 2 | $M/(\Omega\rho)$ |
|---:|---:|:---:|---:|
| 0 | 0 | (0, 0, 0) | 0 |
| 1 | 1 | (0, 1, 0) | 1 |
| 2 | 2 | (0, 1, 1) | 2 |
| 3 | 1 | (0, 2, 1) | 3 |
| 4 | 0 | (1, 2, 1) | 4 |

The memory operator is distinct from a head counter on the full space. For example, initialize $(0,2,0)$ instead. The first positive write changes the central register from $+2$ to $-2$ modulo five. It leaves the energy unchanged. A negative write changes it to $+1$ and lowers the energy. The label $n$ increases in both cases.

## 3. Why the binomial law follows

Let $|D_n\rangle$ denote the normalized symmetric state of $N$ two-level factors having $n$ entries $S$ and $N-n$ entries $L$. The map

```math
 V_d|D_n\rangle=|n,d,d\,v(n)\rangle
```

is an isometry into the physical basis. On that space

```math
 H(x)V_d=V_d\,\Omega\sum_{i=1}^N T_i(x),\qquad
 T(x)=\begin{pmatrix}x&\epsilon x\\ \epsilon x&\rho+\epsilon^2 x\end{pmatrix},
```

with the sum restricted to the symmetric subspace. The diagonal agrees by §2. There are $(N-n)\binom Nn$ forward bit flips between the two unnormalized sums at consecutive counts. Dividing by $\sqrt{\binom Nn\binom N{n+1}}$ gives precisely the required square root. The symmetric factors are a representation of this block, without adding physical registers to the hardware.

For any common piecewise continuous $x(\sigma)$, evolve the two-component vector by $i\partial_\sigma(L,S)^T=\Omega T(x)(L,S)^T$ starting at $(1,0)$. Differentiating its $N$-fold tensor product proves the physical solution

```math
 |\Psi_d\rangle=\sum_{n=0}^N\sqrt{\binom Nn}L^{N-n}S^n |n,d,d\,v(n)\rangle.
```

This works for noncommuting generators at different times. With $p=|S|^2$,
$$
 n\sim{\rm Binomial}(N,p),\quad
 \frac{\langle M\rangle}{N\Omega}=\rho p,\qquad
 \frac{\langle H\rangle}{N\Omega}=\rho p+x|L+\epsilon S|^2 .
$$
The stored term is $p/2$ at $\rho=1/2$. The registers already pay this term. Adding the same energy to a separate head counter would count it twice.

For site 1 in this example the blank, once and twice probabilities are $P(n=0)$, $P(n=1)+P(n=2)$ and $P(n\ge3)$. A nonzero register identifies the sign. These are single-time probabilities. Coherent backward motion can undo writes, so the path label need not increase with physical time. An actual intermediate measurement changes the problem.

## 4. What the symmetry protects

Simultaneously changing $d\to-d$ and every $m_j\to-m_j$ commutes with both $M$ and $R$ as a permutation on the full space. Blank initial data are preserved by register negation. The two legal Hamiltonian matrices agree exactly, so all energy moments and their time correlations under a common prescribed history agree between the signs. A local pointer read can still distinguish them. This symmetry also permits a common mean-energy expansion history when coupled to a unique homogeneous evolution.

A fixed nonblank offset need not be invariant under sign reversal. The example above shows sign dependence when the same dirty memory is used for both launches. A changed write rule can also destroy the legal subspace. Replace $U_1$ by the identity while retaining the positive square construction. From the blank initial state the coupling to $|1,d,0\rangle$, outside the intended sector, has magnitude $\Omega x|\epsilon|\sqrt N$. At constant $x$ the probability outside starts as $N x^2\epsilon^2 u^2+O(u^3)$ with $u=\Omega\sigma$. The check gives an amplitude rate of $0.04$ at $x=1$. Positivity alone does not protect the record.

An optional local redundancy follows by using $c$ registers per site and incrementing them together. On initially blank copies the same proof works if the coefficient of each absolute count is divided by $c$. With unchanged coefficients the storage energy instead grows by $c$ and changes the two-state generator. The copies are perfectly correlated records of an orthogonal label. They supply no independent trials or correction mechanism. A superposed label becomes entangled with the copies.

## 5. Reproduce the test

Run `python check.py` in this directory with NumPy and assertions enabled. The script uses $\rho=1/2,\epsilon=1/50$ and measures time in $u=\Omega\sigma$. It constructs every physical edge from the register permutation and independently indexes the candidate sectors by a closed visit formula.

* All 1,250 matrix columns are checked against the decomposition, including 1,240 outside the intended histories. The largest block or sign-symmetry discrepancy was $4.45\times10^{-16}$ or less. Legal leakage was zero.
* Eight prescribed constant-$`x`$ intervals test the dynamics. All 250 five-dimensional Hamiltonians are exponentiated by spectral decomposition. A random superposition over the entire space checks norm and energy conservation on each plateau. A coherent superposition of the two blank launches is compared with the independent spinor evolution, including complex phases and both pointer laws.
* In the [recorded run](results.txt), $p$ rose from below $0.002$ at the first checkpoint to above $0.99$. The maximum amplitude discrepancy was below $5.2\times10^{-14}$. The deliberately omitted first write gives nonzero leakage as predicted.

The plateau schedule is a test input. It does not solve the gravitational feedback equation. The computation checks a finite Hamiltonian in floating point. The decomposition and isometry arguments apply to every even $N$ under the stated couplings and preparations. They give no experimental implementation, continuum limit or general guarantee against hardware errors.
