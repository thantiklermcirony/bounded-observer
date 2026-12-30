# Exactly what one bit buys in the triangle game

**Daniel John Murray · The Bounded Observer · R419 · 30 December 2026 · Written calculation for review**

[Guide](README.md) · [Game and scoring](Game.md) · [One qubit](Qubit.md) · [Checks](bit.py) · [Output](bit.txt)

One classical bit identifying which **group of edges** was chosen raises the best score from $2/3$ to
$$
 \boxed{\frac{13+2\sqrt2}{18}=0.879357\ldots}
$$
Even the best single unitary on the three input levels, selected by the bit, reaches only $29/36=0.805556\ldots$. The unrestricted optimum leaves information outside those three levels.

## 1. What reaches the process

The edge $`\{i,j\}`$ of the triangle is uniform. Given this edge, either endpoint state $|i\rangle,|j\rangle$ is sent with probability $1/6$ each, and each signed state $(|i\rangle\pm|j\rangle)/\sqrt2$ with probability $1/3$. This makes the three distinct endpoints and six signed preparations equally likely. Score a win for **no return** on an endpoint and for **return** on a signed state. Every trial counts.

In addition to the state, the process receives one classical bit chosen from the edge alone. Independent shared classical randomness is allowed. Conditional on this seed, the process has one fixed trace-preserving quantum channel for each bit. It receives no further indication of the edge, preparation or test. The output may have extra states outside the three tested levels. Probability in those states counts as no return.

For fixed channels the expected score is linear in each edge's message probabilities. A deterministic assignment therefore suffices. Conditioning on an independent shared seed and averaging cannot increase the optimum. A constant message gives the [no-label case](Game.md). Otherwise one edge is identified exactly and two are grouped. On the singleton edge a swap of its endpoints wins every time. The remaining edges have a common vertex. Relabel them $01,02$ and write $q$ for the score conditional on that message. The overall score is at most $(1+2q)/3$, with equality when the singleton is won.

## 2. The grouped edges

Write the channel as an isometry into output and environment followed by discarding the environment. Equivalently, stack the channel's Kraus matrix elements into environment vectors $k_{ij}$, with output index first. For input $x$ the return probability is

```math
 \left\|\sum_{ij}\bar x_i x_j k_{ij}\right\|^2.
```

The isometry has orthonormal input columns. Put
$$
 a=k_{00},\quad b_j=k_{jj},\quad h_j=k_{0j},\quad v_j=k_{j0}
 \qquad(j=1,2).
$$
Write $h=(h_1,h_2)$ and $v=(v_1,v_2)$ with the direct-sum norm. Define the nonnegative quantities

```math
 A=\|a\|^2,\qquad B=\sum_j\|b_j\|^2,\quad
 R=2-B-\|h\|^2,\quad R_0=1-A-\|v\|^2.
```

Here $R$ sums the probabilities of transitions from the two outer vertices that reach neither their own vertex nor the centre. $R_0$ counts any exit from the three levels on the central input.

For edge $0j$ the two signed return amplitudes are $(a+b_j\pm(h_j+v_j))/2$ in the environment. Squaring, averaging the signs and including the endpoint tests gives

```math
 12q=4+2\mathrm{Re}\,\langle a,b_1+b_2\rangle+\|h+v\|^2.
```

Define $`q_*=(7+2\sqrt2)/12`$. Completing squares gives an exact accounting of the shortfall,

```math
\begin{aligned}
 12(q_*-q)={}&\sum_{j=1}^2\|a-b_j\|^2
   +(\sqrt2-1)A+B/\sqrt2\\
 &+\|h-\sqrt2v\|^2/\sqrt2
   +(1+1/\sqrt2)R+(1+\sqrt2)R_0 . \tag{1}
\end{aligned}
```

To verify it, expand the squares and substitute $`\|h\|^2=2-B-R`$, $`\|v\|^2=1-A-R_0`$. Every term is nonnegative.

**Attainment and uniqueness.** Equality forces $a=b_1=b_2=0$, both remainders zero and $v_j=h_j/\sqrt2$. On the two outer inputs the output is the central vertex, with orthonormal environment vectors $h_1,h_2$ since the input columns are orthogonal. This specifies the channel on the tested input space uniquely up to choice of environment coordinates. Its two Kraus operators are
$$
 K_j=|0\rangle\langle j|+\frac1{\sqrt2}|j\rangle\langle0|,
 \qquad j=1,2 .
$$
They satisfy $\sum_j K_j^\dagger K_j=I$. Every endpoint wins. Each signed state returns with probability $(1+1/\sqrt2)^2/4$. Thus $`q_*=0.819036\ldots`$ is achieved and $`(1+2q_*)/3`$ is the stated one-bit score.

## 3. How close must a near-optimal channel be?

Suppose the grouped score is $`q_*-\delta`$. Allow any extra retained reference entangled with the input. For every such input the trace distance between the actual and optimal channel outputs, including that reference, is at most

```math
 \min\{1,\ \sqrt{36\sqrt2\,\delta}\}. \tag{2}
```

This is a sufficient stability estimate. The coefficient need not be optimal.

To see this, form the matrix $L$ with columns $h_1,h_2$. It is a contraction as a restriction of the isometry followed by a projection. Write $`D=2-\|L\|_F^2=B+R`$. Pad the environment if needed. In a singular value decomposition replace both singular values by one to obtain orthonormal columns $z_1,z_2$ at total squared distance at most $D$, since $(1-s)^2\le 1-s^2$ for $0\le s\le1$. Use these columns for the ideal channel's environment.

The two outer input columns of the actual and ideal isometries now differ by at most $2D$ in summed squared norm. The central columns differ by at most $`A+R_0+\|h-\sqrt2 v\|^2+D`$, by the squared triangle inequality applied to $v-(z_1,z_2)/\sqrt2$. The total is at most $`3D+A+R_0+\|h-\sqrt2v\|^2\le36\sqrt2\,\delta`$ by (1). The operator norm is bounded by the Frobenius norm. Applying the two isometries to a common purification, including any reference, bounds the pure-state trace distance by this operator norm. Discarding registers cannot increase it. This proves (2) for the grouped channel of a specified partition.

## 4. A unitary with no extra output system

For a single three-by-three unitary write $x=|a|$. The central row and column each give $`\|h\|^2=\|v\|^2=1-x^2`$. The two-by-two outer block $B_{\rm out}$ has singular values $1,x$, since $B_{\rm out}^\dagger B_{\rm out}$ is identity minus the rank-at-most-one Gram matrix of the outer part of the central row. Hence $`|b_1+b_2|=|\mathrm{Tr}\, B_{\rm out}|\le 1+x`$. It follows that
$$
 12q\le 4+2x(1+x)+4(1-x^2)=8+2x-2x^2\le 17/2.
$$
Equality is attained by $\exp(i\pi X/3)$ on vertices 0 and 1 and identity on vertex 2, with $X$ the exchange matrix. Thus $q=17/24$ is sharp and the bit score is $29/36$.

**Where the information goes.** The unrestricted optimum sends both outer inputs to the same central output. Their two distinguishable directions survive in the environment. Two environment dimensions suffice for a unitary dilation with a fixed pure blank, by completing the isometry.

There is a further cost if the entire unitary must be generated for one fixed duration by a real symmetric Hamiltonian in the tested basis and the environment blank is real. Such a unitary is complex symmetric. Its compression onto the blank is a symmetric matrix. At the optimum that compression is $\sum_j\langle{\rm blank}|h_j\rangle K_j$. No nonzero linear combination of the two displayed Kraus operators is symmetric, so the blank must be orthogonal to both environment vectors. At least three environment dimensions are required under this extra condition.

Three suffice. Take two real output environment axes perpendicular to the blank. The input and output isometries $J,V$ now have orthogonal ranges. The real symmetric reflection $U=I-(J-V)(J-V)^T$ exchanges their columns. It is generated in time one by $\pi(I-U)/2$. Any internal bit register used for storage is included in the environment count. The singleton swap can be generated by a separate block selected by the bit.

## 5. Exactly one bit assisted by shared entanglement

Allow any finite entangled state shared independently of the edge. The sender acts on their share using the edge alone and sends one classical bit. The tested path state is still prepared independently conditional on its label. No additional system is sent. **The sharp assisted score is $(4+\sqrt3)/6$, the same as for the joint qubit strategy.**

For attainment, take a real qubit program $p_e$ selected by edge $e$. Measure one half of $(|00\rangle+|11\rangle)/\sqrt2$ in the basis $p_e,p_e^\perp$. The other half becomes the corresponding real vector. A single outcome bit and a fixed quarter-turn on the second outcome produce $p_e$ up to sign. This is the great-circle remote preparation protocol of [Pati](https://arxiv.org/abs/quant-ph/9907022). Use the [real trine strategy](Qubit.md) for the resulting program.

For the upper bound let $\sigma$ be the receiver's initial marginal. Discarding the message leaves the marginal unchanged since the sender's total operation is trace preserving. The full program available to the process, including the received bit, therefore has the form
$$
 \rho_e=\tau_e\oplus(\sigma-\tau_e),\qquad 0\le\tau_e\le\sigma .
$$
Any subsequent decoding can be included in the fixed channel. On the support of $\sigma$ set $A_e=\sigma^{-1/2}\tau_e\sigma^{-1/2}$, so $0\le A_e\le I$. The trace distances between the three programs obey

```math
 T_{ef}^2=\|\tau_e-\tau_f\|_1^2
 \le\mathrm{Tr}\,\sigma(A_e-A_f)^2 .
```

Indeed the trace norm of $\sqrt\sigma(A_e-A_f)\sqrt\sigma$ is bounded by the product of the Hilbert–Schmidt norms of $\sqrt\sigma$ and $(A_e-A_f)\sqrt\sigma$, by Cauchy–Schwarz after inserting the sign of the Hermitian product. With $B_e=A_e-I/2$ the identity

```math
 \sum_{e<f}(A_e-A_f)^2=3\sum_e B_e^2-\left(\sum_e B_e\right)^2
 \ \preceq\ \tfrac94 I
```

holds even for noncommuting operators. Thus $`\sum_{e<f} T_{ef}\le 3\sqrt3/2`$. The [vertex decision inequality, equation (1)](Qubit.md) gives $`s\le2/3+\sum_{e<f}T_{ef}/9`$. Its proof up to that inequality uses arbitrary program states. Only the subsequent Bloch-vector argument needs dimension two. The operator estimate here replaces that step and proves the assisted bound independently of the shared state's dimension.

[The calculations](bit.py) test all eight deterministic assignments, the two attaining constructions, 600 synthetic complex channels including outputs beyond the three levels, the remainder identity, the symmetric reflection and all six remote preparation branches. [Transcript](bit.txt). The bounds are algebraic proofs. No physical trials were run.
