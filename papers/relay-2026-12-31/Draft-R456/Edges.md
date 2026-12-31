# How far can a local Hamiltonian lie below its mean?

**Daniel John Murray · Bounded Observer R456 · Written proof for review**

[Main](Main.md) · [Checks](edges.py) · [Output](edges.txt)

## A sharp bound on a line

Let $H$ be any Hermitian sum of on-site and edge terms on a finite bipartite graph, including an open chain. Site $i$ has dimension $d_i\le q$, with $q\ge2$. Write $D=\prod_i d_i$, $\mu=\mathrm{tr}(H)/D$, and $w=E_{\max}-E_{\min}$ for the full spectral width. Then

$$
\boxed{\min(\mu-E_{\min},E_{\max}-\mu)\ \ge\ w/q^2.}
$$

The trace is over the entire tensor product. No commutativity or simultaneous minimization of the terms is assumed. A rank-one projector on a single edge of two $q$-dimensional sites has width one and mean $1/q^2$. Negating it saturates the other sign.

## Constructing the comparison state

Fix a product basis. For a site of dimension $d\le q$ and a sign $s=\pm1$ define

$$
\Phi_s^{(d,q)}(X)=\frac{(q/d)\mathrm{tr}(X)I_d+sX^{\mathsf T}}{q+s}.
$$

These maps preserve trace. Their unnormalized Choi matrices, obtained by summing $|a\rangle\langle b|\otimes\Phi_s^{(d,q)}(|a\rangle\langle b|)$ over $a,b$, are

$$
\frac{(q/d)I+sF}{q+s},\qquad F|a,b\rangle=|b,a\rangle.
$$

The swap has eigenvalues $\pm1$, so these matrices are positive semidefinite. To see complete positivity directly, decompose each Choi matrix into a sum of outer products of vectors $\sum_a |a\rangle\otimes K|a\rangle$. Reading its $a,b$ block gives the map $X\mapsto\sum_K KXK^\dagger$.

For any state $\rho$, take its **full** transpose $\rho^{\mathsf T}$, which is itself a state. Apply the tensor product of the plus maps on one colour class and the minus maps on the other. Average equally with the colours reversed. Denote the resulting state by $\sigma$. This is an existence argument about states. It does not require a device to transpose an unknown input.

Trace preservation lets us compute each marginal using only the local maps on that marginal. Across every edge the denominators multiply to $q^2-1$. Averaging cancels the terms with a single transpose. The double transpose cancels the initial full transpose on the pair, giving

$$
\sigma_{ij}=\frac{q^2 I_{ij}/(d_i d_j)-\rho_{ij}}{q^2-1},
\qquad
\sigma_i=\frac{q^2 I_i/d_i-\rho_i}{q^2-1}.
$$

The second identity also follows by averaging the single-site maps directly, including on isolated vertices. For every allowed $H$ we obtain

$$
\mathrm{tr}(H\sigma)=\frac{q^2\mu-\mathrm{tr}(H\rho)}{q^2-1}.
$$

Take $\rho$ to be a maximizing state. The left side is at least $E_{\min}$, proving $\mu-E_{\min}\ge w/q^2$. Apply the same argument to $-H$ to obtain the other bound.

## The sharp constant for unequal dimensions

For any finite bipartite graph, even with cycles, set

```math
C=\max\big(\{d_i\}_i\cup\{d_i d_j\}_{ij\ {\rm edge}}\big).
```

Both bounds hold with $C$ in place of $q^2$. A rank-one projector on a largest allowed support proves sharpness. One-dimensional factors can first be removed, reducing their incident terms to single-site terms. If all factors disappear, $w=0$.

Use the preceding maps with $q=d_i$ at each remaining site. Instead of reversing two fixed colours, sample signs with edge probabilities

$$
p_{ij}(s,t)=
\frac{(d_i+s)(d_j+t)}{4(C-1)}
\left(\frac{C}{d_i d_j}-st\right).
$$

They are nonnegative. Summing over $t$ gives the same normalized marginal at $i$ for every incident edge,

$$
p_i(s)=\frac{d_i+s}{2(C-1)}\left(\frac C{d_i}-s\right).
$$

The main issue is whether all these edge laws can hold in a single draw of signs. Write

```math
m_d=\frac{C/d-d}{C-1},\qquad c_d=\frac{\sqrt C\,(d-1/d)}{C-1}.
```

The prescribed mean of $S_i$ is $m_{d_i}$. Expanding $p_{ij}$ gives $\mathbb E[S_i S_j]=(C/(d_i d_j)-d_i d_j)/(C-1)$, hence the required covariance is $-c_{d_i}c_{d_j}$. The two means and the covariance determine the joint law for a pair of signs. This follows by taking the expectation of $(1+sS_i)(1+tS_j)/4$.

Draw isolated signs independently from $p_i$. Write $A,B$ for the two colour classes on the remaining graph. Order the vertices in $B$ by decreasing dimension, breaking ties arbitrarily. Draw the first sign from its prescribed marginal, then generate the rest as a Markov chain. For successive vertices $b,b'$ of dimensions $d\ge e$ use

$$
\mathbb E[S_{b'}\mid S_b]=m_e+\frac{c_e}{c_d}(S_b-m_d).
$$

This gives the desired mean at $b'$ by induction. Both possible conditional means lie in $[-1,1]$, since

$$
\frac{1-m_d}{c_d}=\frac{C+d}{(d+1)\sqrt C},\qquad
\frac{1+m_d}{c_d}=\frac{C-d}{(d-1)\sqrt C}
$$

are decreasing functions of $d>1$. Assign probability $(1+x)/2$ to the plus sign for conditional mean $x$. Equal dimensions simply copy the preceding sign. By iterated conditioning, the same regression formula holds from any earlier vertex to any later one, since the ratios telescope.

For each $i\in A$ choose its earliest neighbour $b$ in that order. Given the entire $B$ chain, draw $S_i$ from $p_{ib}(s,S_b)/p_b(S_b)$, independently over $i$. This gives the prescribed law on the chosen edge. The sign $S_i$ is conditionally independent of the other $B$ signs given $S_b$. Thus for any later neighbour $b'$,

$$
\mathrm{Cov}(S_i,S_{b'})
=\frac{c_{d_{b'}}}{c_{d_b}}\mathrm{Cov}(S_i,S_b)
=-c_{d_i}c_{d_{b'}}.
$$

This gives every required pair law, including on cycles. The ordering here is only for generating a probability distribution. It does not change the Hamiltonian or the graph.

The factors $d_i+s,d_j+t$ cancel the map denominators. Summing over the two signs independently in the resulting expression leaves $[C I_{ij}/(d_i d_j)-\rho_{ij}]/(C-1)$. The single-site calculation gives $[C I_i/d_i-\rho_i]/(C-1)$. The same extremal-state argument completes the proof.

## Why the graph matters

For equal dimensions the sharp construction assigns opposite signs on each edge. This cannot be done around a triangle. That observation alone does not disprove the inequality on a triangle.

The bound does fail on some nonbipartite graphs. On four qubits with all six edges allowed, let $Z_i$ be diagonal with eigenvalues $\pm1$ at site $i$ and take

```math
H=(I+\textstyle\sum_i Z_i)^2
=5I+2\sum_i Z_i+2\sum_{i<j}Z_i Z_j .
```

The diagonal energies are $1,9,25$ with normalized trace $5$. Hence $(\mu-E_{\min})/w=4/24=1/6<1/4$. This failure already occurs for commuting terms.
