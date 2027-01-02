# One pointer attains the best signal at the first informative visit

**Bounded Observer R585 · Written theorem for the parity preparations**  
[Five visits](Five.md) · [Chain](Chain.md) · [Calculation](contact.py) · [Results](contact.txt) · [Scalar lemmas](Contact.lean) · [Log](Contact-log.txt)

What if we replace the ideal measurements at the end of the chain with a sensor? Here we compare three things. They are the best distinction possible with memory, the distinction available with a single pointer qubit, and the effect of changing the times at which the sensor touches the system.

**For exactly as many scheduled contacts as there are modes, one pointer qubit is optimal at every allowed pulse strength.** For continuous contact it is optimal to leading order in total action. The same determinant from [Five](Five.md) governs both answers. For five modes a bounded continuous sensor first sees the difference at order 25 in elapsed time. A weak continuous contact and a small number of instantaneous visits are physically distinct experiments.

## 1. Model and task

Take $n$ number-conserving fermion modes with Hermitian one-particle matrix $A$ and $H=\sum_{ij} A_{ij}c_i^\dagger c_j$. Only the first spin in the occupation representation is exposed. Its lowering operator is $c_1$. In the interaction picture its row at time $t$ is $v(t)=e_1^T e^{-itA}$ with annihilator $c(v(t))=\sum_j v_j(t)c_j$. Use the two valid preparations from [Five](Five.md), with

$$
 G-L=\alpha\Pi,\qquad \Pi=(-1)^{\sum_j n_j},\qquad \alpha>0 .
$$

Only the difference matters here. The laboratory starts independently in state $\sigma$. It may use arbitrary finite memory, lab-only controls and a final measurement of the laboratory alone. The total Hamiltonian applied through the port is subject to the specified bound. No free endpoint pulses, port readout or reversal of the hidden drift are allowed. Include all outcomes, including failures. We maximize the trace distance $D$ of the two laboratory states, half their trace-norm difference. With equal prior chances the optimal probability of a correct choice is $(1+D)/2$.

## 2. Exactly $n$ fixed visits

Take times $t_1\le\cdots\le t_n$ fixed in advance, and put the rows $v(t_j)$ into $V$. At time $t_j$ apply an instantaneous unitary $U_j$ of the first spin and laboratory with drift neglected during the pulse. Bound its action by $a_j$, the allowed integral of the operator norm of its generating Hamiltonian in units $\hbar=1$. Free lab-only gates can be absorbed into the lab frame. No assumption on their complexity is made.

Define a laboratory channel $\Phi_{j,b}$ by separately supplying the port in occupation $b$, applying $U_j$ and tracing out the port. These channels describe hypothetical fresh ports. In the actual experiment the same system is retained throughout.

**Identity.** The difference of the two laboratory outputs, in order G minus L, is exactly

$$
 \boxed{\Delta_{\rm lab}=\alpha|\det V|^2
  (\Phi_{n,0}-\Phi_{n,1})\cdots(\Phi_{1,0}-\Phi_{1,1})(\sigma).}
$$

Lab-only gates before, after or between visits are understood in the composition. One may keep measurement outcomes coherently in the memory. The schedule itself is fixed.

**Proof.** Pull an arbitrary lab observable backwards. Sort terms by their number of creation and annihilation factors with laboratory matrices as coefficients. Reordering fermion factors costs a sign and possibly a contraction of degree two lower. At each step choose mode coordinates with the current row first. Express every monomial in normal form with that mode separated. Its first-mode factor belongs to the span of $I,c,c^\dagger,c^\dagger c$. Conjugation by the current port unitary introduces only such factors. Passing a first-mode odd factor through the other modes contributes only signs. Thus the degree can grow by at most two.

For a previous bound $2r$, only terms of degree $2r$ with the first mode absent can reach $2r+2$. Their remaining fermion word is even and commutes with the active mode. If its lab coefficient is $D_0$, the coefficient of $c^\dagger c$ in $U_j^\dagger(I\otimes D_0)U_j$ is the difference between its two diagonal port blocks, namely $`(\Phi_{j,1}^*-\Phi_{j,0}^*)D_0`$. At top degree this is exterior multiplication by the creation and annihilation directions of the new mode. Terms already containing either direction vanish under that exterior multiplication. Thus the rule is independent of the mode coordinates.

After all visits only the degree $2n$ term contributes to the trace against $\Pi$. Its product of directions is $|\det V|^2$ times the top product for coordinate modes. That product of occupations has parity trace $(-1)^n$. This reverses every channel difference in the formula. Duality proves the identity. Fewer than $n$ visits give zero, also by the unused-mode argument in [Five](Five.md).

### The exact optimum

```math
 \boxed{ D_{\rm visits}=2^{n-1}\alpha|\det V|^2
    \prod_{j=1}^n\sin\!\left(\min\{2a_j,\pi/2\}\right).}
```

For a state input purify the laboratory. Compare the pulse and its conjugate by a port bit flip acting on the same initial port zero and purified laboratory. Their reduced lab states realize the two channel outputs. Each final ray lies within angle $a_j$ of the initial one since the angular speed is the generator's standard deviation, bounded by its norm. The final rays are at most $2a_j$ apart. For $2a_j\le\pi/2$ their trace distance is at most $\sin(2a_j)$, and discarding systems cannot increase it. For larger angles use one. Decomposing any Hermitian input into positive and negative parts bounds the induced trace norm of the channel difference by twice this sine bound. Iteration gives the upper bound.

Prepare a single laboratory qubit in $|+\rangle$ and use $U_j=\exp(-i\theta_j Z_1\otimes Z)$ with $\theta_j=\min(a_j,\pi/4)$. The two occupation channels rotate the pointer in opposite directions. Their difference multiplies its upper off-diagonal entry by $-2i\sin(2\theta_j)$ and kills its diagonal. This attains equality. Read $X$ for even $n$ and $Y$ for odd $n$, with known sign. If the total action is fixed and visits can share it freely, equal division up to saturation is best by concavity of $\log\sin(2\theta)$ on $(0,\pi/4]$.

In the five-mode example the full 37.5 percentage point contrast is attained at unit spacing with five pulses of action $\pi/4$ and one final pointer readout. Giving each pulse half that action multiplies the signal by $2^{-5/2}$. Neither result requires measuring or resetting the chain between pulses.

## 3. Continuous contact with the drift always on

Over $0\le t\le T$ allow any time-dependent Hermitian interaction between the laboratory and the first spin with operator norm at most the integrable envelope $j(t)$. Lab-only operations are free in the interaction picture. Define

```math
 S=\int_0^T j(t)\,dt,\qquad d\mu(t)=j(t)\,dt/S,\qquad
 M=\int v(t)^\dagger v(t)\,d\mu(t).
```

Zero action gives zero distinction. For $S>0$ the best laboratory trace distance has the uniform estimate

$$
 \boxed{\left|D_{\rm cont}-\frac{\alpha}{2}(4S)^n\det M\right|
 \le 2^{n-1}\alpha\det M
 \sum_{q=n+1}^{\infty}\frac{(10n^2S)^q}{q!}.}
$$

The remainder is conservative. Its merit is that it carries the **same determinant** and is independent of lab dimension, internal speed, the shape of the envelope and the drift spectrum. The leading relative error is $O_n(S)$ as $S\to0$ whenever the determinant is nonzero. At zero determinant the distinction vanishes exactly.

**Leading term.** Expand the density operator in time-ordered nested commutators of the interaction-picture contact. After factoring out $j(t)$, the contact has the form

$$
 I\otimes B_0+c(v)\otimes B_1+c(v)^\dagger\otimes B_2+
 c(v)^\dagger c(v)\otimes B_3.
$$

Its first three block norms are at most one and the last at most two since it is a difference of diagonal blocks. In the partial trace against $\Pi$, orders $`q<n`$ vanish by degree. At order $n$ every contact must supply the occupation term. In every ordering the system trace against parity is $(-1)^n|\det V|^2$ by the same top-degree calculation. Cyclicity of the system trace permits bringing parity to the front. The lab factor is a nested commutator with the $B_3$ blocks, of trace norm at most $4^n$. For independent draws of $n$ times from $\mu$,

$$
 \mathbb E|\det V|^2=n!\det M .
$$

Expand both determinants and integrate each row separately to see this. The time-ordered integral divides by $n!$ by symmetry. This gives the displayed leading upper bound, including the factor one half for trace distance. The single pointer interaction $j(t)Z_1\otimes Z$ has $B_3=-2Z$. On the initial plus state each commutator attains its norm factor, with a common phase for all ordered times. Hence this pointer attains the leading term.

**Uniform tail.** Choose mode coordinates diagonalizing $M$ with eigenvalues $\lambda_i$. Expand the monomials at order $q$ into these modes. Nonzero parity trace requires each mode at least once as creator and once as annihilator. An unbalanced word has zero diagonal and a missing mode cancels by parity. Bound each system trace by $2^n$ since every individual mode operator is a contraction. Bound the laboratory factors by the block norms above. Each commutator costs a further factor two for its two orderings.

The remaining scalar majorant sums absolute products of row entries over all allowed choices of factors and mode labels. Keep only the necessary coverage constraint and drop all ordering tests. The sum is symmetric in the times, so its ordered integral is $1/q!$ of its full integral. In each summand select one creation and one annihilation occurrence for every mode. Bound all other entries by one. At any time there are at most two selected entries. Cauchy-Schwarz under $\mu$ bounds their integral by the product of their root mean squares, one $\sqrt{\lambda_i}$ per selected entry. Independence across times gives at most $\prod_i\lambda_i=\det M$. The sum of block weights with labels per contact, including the two commutator choices, is at most $2(1+2n+2n^2)\le10n^2$. This proves the tail estimate for every laboratory, hence both sides of the optimum estimate by the pointer construction. This proof uses a density in time. Section 2 treats isolated instantaneous pulses separately.

### A relation between two actual protocols

Draw $n$ independent times from $\mu$ and sort them. In the ideal occupation experiment let $`\overline{\Delta}_{\rm odd}`$ denote the difference in probabilities of odd outcomes, averaged over these schedules. By [Five](Five.md) and the integral identity,

```math
 \overline{\Delta}_{\rm odd}=2^{n-1}\alpha n!\det M,\qquad
 D_{\rm cont}=\frac{(2S)^n}{n!}\overline{\Delta}_{\rm odd}\,[1+O_n(S)] .
```

The first protocol uses repeated sharp measurements. The second is a sensor with a small total action and a single final inspection. They can be compared using fresh preparations. Since $M$ has trace one, $\det M\le n^{-n}$ with equality precisely for equal coverage of all modes. In [the engineered chain](Chain.md), the uniform interval of $n$ ticks attains it by integrating the equally spaced spectral phases.

For $n=5$, $\alpha=3/128$, the mean odd gap over uniform schedules in five ticks is **0.0144**, compared with **0.375** for the particular unit-spaced schedule. With a constant contact cap $J$ over those same five ticks the best continuous trace distance is **$12J^5+O(J^6)$** in tick units as $J\to0$. The [direct pointer calculation](contact.txt) at $J=0.025$ gives a ratio of 0.997919 to the leading prediction. This last finite-strength value is for the specified pointer. The theorem proves optimality in the leading coefficient only.

## 4. Short times at fixed strength

Let the envelope be constant $J>0$. The rows $e_1^T A^r$, $`0\le r<n`$, either span all modes or remain deficient forever by Cayley-Hamilton. In the deficient case no duration suffices. Otherwise define a matrix $K$ with rows $e_1^T(-iA)^r/r!$ and put $H_{rs}=1/(r+s+1)$ for $`0\le r,s<n`$ in this paragraph only. Uniformly for $x\in[0,1]$ the row $v(Tx)K^{-1}$ has entries $(Tx)^r+O(T^n)$. Factoring $T^r$ out of the corresponding rows and columns of the Gram matrix gives

$$
 \det M=|\det K|^2 T^{n(n-1)}(\det H+O(T)).
$$

The Hilbert matrix $H$ is positive definite as the Gram matrix of independent monomials on $[0,1]$. The contact formula yields

```math
 \boxed{D_{\rm cont}=\frac{\alpha}{2}(4J)^n|\det K|^2\det H\,
 T^{n^2}+O(T^{n^2+1}).}
```

For a tridiagonal chain with positive off-diagonal links $b_1,\ldots,b_{n-1}$, $|\det K|^2=\prod_{r=0}^{n-1}(b_1\cdots b_r/r!)^2$ by triangularity. The exponent is 25 in the five-mode example. This is a small-duration asymptotic at fixed strength. The fifth power of the strength above holds at fixed duration. These are different limits. A small nonzero distinction may be impossible to resolve at realistic precision.

## 5. Checks and context

The [script](contact.py) compares the full retained system and coherent memory with the channel identity directly. It checks the pulse optimum for arbitrary spacings including ties, weighted schedule averages, the series on integer chains through seven modes and a continuous sensor by a second method.

For that method write $P=|1\rangle\langle1|$ for the first **one-particle** coordinate and $U_\pm=e^{-iT(A\mp2JP)}$. The pointer coherence difference in modulus is $\alpha|\det(I-U_-^\dagger U_+)|/2$, which also equals the pointer trace distance. Each pointer arm evolves the modes by its one-particle unitary up to a scalar phase. In an eigenbasis of the relative unitary, the parity-weighted trace over occupations multiplies the factors $1-\lambda$ for its eigenvalues. This proves the formula directly. The absolute determinant also equals $|\det(U_--U_+)|$, useful for exact leading terms without subtracting two nearly equal probabilities.

The trace reduction is standard in [Klich's trace formula](https://arxiv.org/abs/cond-mat/0209642). The small-time orders of integrated linear response matrices have a classical counterpart in [Schmerling, Janson and Pavone, Lemma III.1](https://web.stanford.edu/~pavone/papers/Schmerling.Janson.ea.CDC15.pdf). The issue addressed here is optimal access to a particular many-mode preparation difference by a laboratory limited to one port. No general priority claim follows. The Lean file checks scalar identities only. The operator proofs above require independent review.

Nothing here requires geometric coordinates for the modes. The chosen subsystem, accessible operator, unitary dynamics and parity difference are all substantive inputs. Different preparations, interactions that fail to conserve number, or direct access to the final port can change the result.
