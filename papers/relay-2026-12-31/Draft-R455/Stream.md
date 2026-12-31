# How much must a finite source spend and remember?

**Daniel John Murray · Bounded Observer R455 · 30 December 2026 · Written proof for review**

[Energy test](Main.md) · [Small reversible example](Bank.md) · [Block checks](blocks.py) · [Output](blocks.txt) · [Context](Context.md)

A device receives completely randomized systems one by one and returns a stream with a specified bias. Can it spend exactly the mean energy gained by the outputs, while retaining only the entropy they lost? In the following asymptotic sense, yes.

## 1 · Contract and result

Each input has dimension $d$ and state $I/d$, independently of the others and the initial source. Fix a basis with port energies $e_j$ and target probabilities $p_j$. Write $C=\mathrm{diag}(e_j)$, $\sigma=\mathrm{diag}(p_j)$, $H(p)=-\sum p_j\log p_j$ with natural logs and $0\log0=0$. Define
$$
 D=\log d-H(p),\qquad a=\sum_j e_j(p_j-1/d).
$$
A single finite source of dimension $m_N$ is used $N$ times without resetting. It has free Hamiltonian $H_B$ and initial ergotropy $\mathcal E_B$. One fixed unitary acts on the source and each successive port, commuting with $C+H_B$. Earlier outputs never return. The design may depend on $N$. Require joint output trace distance to $\sigma^{\otimes N}$ tending to zero. Total variation of the joint basis readings suffices for the lower bounds.

Then

```math
 \boxed{\liminf_N N^{-1}\log m_N\ge D,\qquad
 \liminf_N N^{-1}\mathcal E_B\ge[a]_+.}
```

There is also a matching lower bound on the total energy range of the free source,
$$
 \liminf_N N^{-1}\mathrm{width}(H_B)\ge |a|.
$$
All three limits can equal their lower bounds **in one family**, with a pure stationary launch. The same interaction at each step can have norm at most $\pi$ in unit duration. Port delivery and the duration of each encounter are inputs. The proof charges all private memory including the counter, buffer, energy register and idle states. It allows highly nonlocal operations inside the source. It gives no circuit size or hardware locality bound.

## 2 · Converse

The full input density has largest eigenvalue at most $d^{-N}$, even for a mixed launch. Unitarity preserves it. Thus a set $T$ of possible output words receives probability at most $m_N |T|/d^N$. For each fixed $\eta>0$ the words with $-\log p^{\otimes N}(y)\le N(H(p)+\eta)$ have target probability tending to one by the law of large numbers and number at most $\exp(N(H(p)+\eta))$. This proves the memory claim and even gives total variation tending to one along any subsequence with rate strictly below $D$ by a fixed margin.

The output mean energy differs from the ideal by at most $N(\max e-\min e)$ times the basis total variation. Energy conservation and the sorting argument in [Main](Main.md) bound the total gain by $\mathcal E_B$. Ergotropy is nonnegative, giving the second inequality. For either sign the absolute source energy change cannot exceed its spectral width. This gives the third inequality even when the source absorbs energy.

## 3 · One reversible block

Uniform $p$ needs no source beyond a scalar. Otherwise $D>0$. Use block length $b=\lceil\sqrt N\rceil$ and $J=\lceil N/b\rceil$, with $N'=Jb$. Work for $N'$ and retain the first $N$ outputs. Set $\xi=b^{-1/4}$.

Let $T_b$ contain target words with positive probability, per-letter information within $\xi$ of $H(p)$ and energy per letter within $\xi$ of the target mean. Let $S_b$ require only that input energy per letter be within $\xi$ of the uniform mean. On either finite support these are averages of bounded independent variables. By the exponential bound for bounded sums, failure probability is $O(\exp(-c\sqrt b))$ for some fixed $c>0$. Constant variables have zero failure probability.

Condition the target on $T_b$. Round the desired weights multiplied by $d^b$ to integers $n_y$, using floors and distributing the deficit by largest fractional parts. The counts sum to $d^b$ and differ from the real counts by at most one each. The resulting law $\nu_b$ is within
$$
 \Pr_p(T_b^c)+\tfrac12\exp(-b(D-\xi))
$$
in total variation of the target block, since $|T_b|\le\exp(b(H(p)+\xi))$. For large $b$,
$$
 R_b=\max_y n_y\le 2\exp(b(D+\xi))+1 .
$$
Match all $d^b$ input words in fixed order bijectively with the pairs $(y,z)$ for $1\le z\le n_y$. The output word has law $\nu_b$ on a uniform input. A register with $R_b$ states records $z$. The pair reconstructs the original word exactly.

## 4 · Implement the conversion without borrowing energy

Let $E(x)$ be block energy. In a buffer with the port energies take a uniform word $x$, a blank private register and a battery state with integer vector label $v$. Its energy is $e\cdot v$ plus a common shift. Write $n(x)$ for the vector of letter counts. Map
$$
 (x,\mathrm{blank},v)\longmapsto(y,z,v+n(x)-n(y)).
$$
This preserves energy. It is injective because $y,z$ recover $x$ and then $v$. A blank may be one designated state among the $R_b$ states. Specify the map on $x\in S_b$ and allowed battery labels whose successors fit. Complete this partial permutation within each fixed total-energy space by matching unused inputs to unused outputs. No rounding of energies is involved.

Start at $v=0$. Keep labels with $|v_i|\le N'$ and

```math
 -N'([a]_+ +2\xi)\le e\cdot v\le N'([-a]_+ +2\xi).
```

Shift the bottom of this interval to zero. Every successful conversion changes the unshifted energy by $-ba$ with error at most $2b\xi$. Thus every prefix of at most $J$ successful blocks fits, by summing the bounds. The required register has at most $(2N'+1)^d$ states even for incommensurate levels. It starts with energy $`N'([a]_++2\xi)`$ after the shift. This interval also allows a downward stream to charge the source.

## 5 · Repeat the same physical interaction

Shift the port energies to have minimum zero. The shifts cancel in every difference. Initialize the buffer with a purification of one ideal output block, keeping its purifying copy inside the source. For buffer word $y$ give the purifying copy word energy $b\max_j e_j-E(y)$. Then $\sum_y\sqrt{p^{\otimes b}(y)}|y,y\rangle$ has definite energy $b\max_j e_j$. The copy never interacts. The other registers start in pure energy eigenstates. The counter and rank registers have zero energy. The whole initial source is stationary for $H_B$. Supply one blank register for each of $J-1$ conversions.

During a block, swap successive buffer slots with the incoming ports, releasing the prepared outputs and collecting uniform inputs. At the end of each block except the last, also apply the block conversion using the next blank register. The conversion acts only on the filled buffer, the battery and that register. A zero-energy cyclic counter with $N'$ states selects the operation $U_s$ for a step, and advances. The joint operator
$$
 U=\sum_{s=0}^{N'-1}|s+1\bmod N'\rangle\langle s|\otimes U_s
$$
is one unitary, identical on every encounter. Each selected operation preserves free energy, so $U$ commutes with $H_{\rm free}=C+H_B$. On each energy block choose the Hermitian logarithm $V$ of $e^{iH_{\rm free}}U$ with $e^{-iV}=e^{iH_{\rm free}}U$ and eigenvalues in $[-\pi,\pi]$. This gives $e^{-i(H_{\rm free}+V)}=U$, $[H_{\rm free},V]=0$ and $`\|V\|\le\pi`$. The arbitrary energy-block logarithm is a strong physical allowance. It can depend on the chosen energy scale. It cannot serve as a uniform approximation over changing laboratories by this argument.

Couple the implementation with the ideal rounded converter on the same incoming words. Until an input leaves $S_b$ the paths agree. The error in joint output law is at most
$$
 (J-1)\left[\Pr_u(S_b^c)+\Pr_p(T_b^c)+\tfrac12 e^{-b(D-\xi)}\right]\longrightarrow0 .
$$
This comparison uses permutations on basis states. The initial block becomes diagonal on tracing its untouched purification, and all other inputs are diagonal. Therefore the bound also holds in trace distance, and discarding the last $N'-N$ outputs cannot increase it. No future encounter is needed to determine the reduced state of earlier outputs.

The full log dimension is bounded by
$$
 (J-1)\log R_b+2b\log d+d\log(2N'+1)+\log N'\le ND+o(N)
$$
where the upper estimate is understood asymptotically. Source ergotropy is at most its starting energy above the ground, bounded by $`N'([a]_++2\xi)+b\max e=N[a]_++o(N)`$. The total free width, including all unused states, is at most $N'(|a|+4\xi)+2b\max e=N|a|+o(N)$. Sections 2 and 5 prove simultaneous optimality at leading order.

## 6 · Scope

This is a statement about a prepared finite stream, with a known basis and energy ordering. A recorder given genuinely random inputs can produce the same distribution by many internal mechanisms. The result identifies minimum costs under the contract. [Clock](Clock.md) removes the external sequence of arrivals if the input systems are prepositioned. Changing interventions and the joint cost of spatial locality and timing remain open. It does not identify a physical reservoir from its output.
