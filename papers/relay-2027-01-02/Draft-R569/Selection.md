# Recovering the order of the measurement cost on general observables

**Bounded Observer R569 · Extension of [the spin construction](Labels.md)**  
[Reference challenge](../Draft-R568/Reference.md) · [Sector optimization](Two.md) · [Input estimates](../Draft-R567/Records.md) · [Finite examples](selection.py) · [Results](selection.txt)

[Labels §2](Labels.md) showed that at least order $h^{-2}$ hidden cyclic phases are needed to recover the order $h$ system-only error. The spin example established sufficiency for one pair. This note gives a matching construction for the actual orthogonal unit tests in R567, using their moment and commutator estimates. It requires neither spin representations nor a metric on physical space.

## 1. Sufficient inputs

Let $A,B$ be Hermitian on a $d$-dimensional system, $\tau=\mathrm{tr}/d$ and $`\|X\|_2^2=\tau(X^\dagger X)`$. Put $T=i[A,B]/h^2$ with $h>0$, $h\to0$. Assume

```math
 \tau(A^2+B^2)\le M,\quad
 \tau T^2\ge c>0,\quad \tau T^4\le M,\quad
 \|[A,T]\|_2+\|[B,T]\|_2\le M h .
```

**Theorem.** There is an orthogonal partition into $K=O(h^{-2})$ sectors for which the cyclic hidden phases of [Labels §1](Labels.md) have optimum joint RMS error $\Theta(h)$. Constants depend only on $c,M$. The construction is calibrated to the matrices. It assigns no cost to manufacturing the reference, computing the sectors or applying their phases.

For additive $A,B$ as in [Records §1](../Draft-R567/Records.md), $h^4=\sum w_j^4$, $D=i[X,Y]$ and $T=\sum w_j^2 D_j/h^2$, the first three bounds follow for centered unit tests from bounded single-slot moments through degree eight and nonzero commutator variance. The final condition follows because

```math
 \|[A,T]\|_2^2=\frac{\sum w_j^6}{h^4}\|[X,D]\|_2^2
 \le h^2 \|[X,D]\|_2^2
```

and similarly for $B$. Consequently, for the orthogonal unit tests of [Matrix](../Draft-R567/Matrix.md) with independent trace carriers, these estimates and the necessary count in Labels apply with probability tending to one. The minimum number of cyclic labels sufficient to retain some fixed positive fraction of the system-only error has order $h^{-2}$. With $n$ equal slots this is $\sqrt n$. The count to attain the exact system-only optimum is a different question.

## 2. A collection of narrow vectors with the same commutator sign

Since $\tau T=0$, Hölder gives $\tau T_+=\tau|T|/2\ge c^{3/2}/(2\sqrt M)$. Fix $\delta>0$ so $4\delta$ is at most this lower bound. Then $\tau(T\mathbf1_{T\ge 2\delta})\ge 2\delta$, and Cauchy–Schwarz gives a positive lower bound for $\tau(\mathbf1_{T\ge2\delta})$. Choose a piecewise linear function $f$ equal to zero below $\delta$ and one above $2\delta$. Thus $F=f(T)$ is a positive contraction with $\tau F^2\ge c_0>0$. Every unit vector in its range has expectation of $T$ at least $\delta$. In an eigenbasis of $T$ the Lipschitz bound gives $`\|[A,F]\|_2+\|[B,F]\|_2\le Mh/\delta`$.

Partition each outcome axis with functions

```math
 g_a(x)=\cos(\pi(x-a)/(2h))\,\mathbf1_{|x-a|\le h},\qquad a\in h\mathbb Z .
```

Adjacent sine and cosine pieces give $\sum_a g_a(x)^2=1$. The vector $`(g_a(x))_a`$ moves at speed $\pi/(2h)$ on each interval. Hence

$$
 \sum_a |g_a(x)-g_a(y)|^2\le\pi^2|x-y|^2/(4h^2).
$$

Take $P_a=g_a(A)$, $Q_b=g_b(B)$ and $M_{ab}=F P_a Q_b$. Only finitely many factors are nonzero. Direct summation gives

```math
 \sum_{a,b} M_{ab}M_{ab}^\dagger=F^2\le I,\qquad
 \sum_{a,b}\|M_{ab}\|_2^2=\tau F^2\ge c_0.
```

The combined squared spread is small,

```math
 \sum_{a,b}\left(\|(A-a)M_{ab}\|_2^2+\|(B-b)M_{ab}\|_2^2\right)\le C h^2 .
```

Indeed, move $A-a$ past $F$. The commutator terms have squared sum $`\|[A,F]\|_2^2`$ by the partitions of unity. The remaining terms have squared sum at most $h^2$ by the support condition. Moving $B-b$ past $F$ and $P_a$ gives a further squared sum bounded by

```math
 \sum_a\|[B,P_a]\|_2^2\le\frac{\pi^2}{4h^2}\|[B,A]\|_2^2=O(h^2)
```

in an eigenbasis of $A$. Apply the triangle inequality in the direct sum of matrix spaces. Also $`\sum_{a,b}(a^2+b^2)\|M_{ab}\|_2^2=O(1)`$ by this spread bound and $\sum M_{ab}M_{ab}^\dagger\le I$.

Take all columns in one fixed orthonormal basis. Write each nonzero column as $`\sqrt{\alpha_i}\,u_i`$ with unit $u_i$. Their total weight is at least $c_0d$. By Markov's inequality retain only columns with $a^2+b^2\le C_1$ and $`\|(A-a)u_i\|^2+\|(B-b)u_i\|^2\le C_1h^2`$ for sufficiently large fixed $C_1$. They have total weight $W\ge c_0d/2$, with

$$
 \sum_{\rm retained}\alpha_i u_i u_i^\dagger\le I .
$$

Every column still lies in the positive band of $T$. There are only $O(h^{-2})$ retained center pairs. The columns need not yet be orthogonal.

## 3. Selecting and orthogonalizing without losing the spread

We give the needed restricted-invertibility argument, using the lower spectral barrier method of [Spielman and Srivastava](https://arxiv.org/abs/0911.1114).

**Selection lemma.** For a weighted collection of unit vectors as above with $W=\sum\alpha_i$, an unweighted selection of $m=\max(1,\lfloor W^2/(256d)\rfloor)$ columns has all singular values at least $\sqrt{15/32}$.

**Proof.** If $m=1$, any column works. Otherwise let $G$ be the sum of unweighted outer products of $k$ selected vectors and set $b_k=1/2-8k/W$. Throughout $k\le m$ we have $b_k\ge15/32$ since $W\le d$. Maintain rank $k$, all positive eigenvalues greater than $b=b_k$, and potential $\Phi(G,b)=\mathrm{tr}(G-bI)^{-1}\le-2d$. This holds at $k=0$. When $`k<m`$ set $b'=b_{k+1}$, $R=(G-b'I)^{-1}$ and $\Delta=\Phi(G,b)-\Phi(G,b')$. Term by term on the spectrum, including the zero eigenspace,

```math
 \Delta\ge (8/W)(b'/b)\,\mathrm{tr}R^2>0 .
```

Draw a retained column $u$ with probability $\alpha_i/W$. Then $\mathbb E uu^\dagger\le I/W$. Since $R$ is $-1/b'$ on the kernel of $G$ and positive on its range,

```math
 \mathbb E\langle u,Ru\rangle
 \le -1/b'+\frac{\mathrm{tr}_{\rm ran} R+k/b'}{W}.
```

The range trace is at most $(d-k)/b-2d$ by the potential bound at $b$. Therefore the last fraction is at most

$$
 \frac{d(1/b-2)+k/b'}{W}
 \le \frac{32}{15}\left(\frac1{16}+\frac1{256}\right)<0.15 .
$$

Also $\mathbb E\langle u,R^2 u\rangle/\Delta\le b/(8b')<0.14$. Thus some column satisfies $\langle u,Ru\rangle+\langle u,R^2u\rangle/\Delta<-1$. A previously selected column could not satisfy this since it lies in the range. For this column the determinant of $G+uu^\dagger-b'I$ has opposite sign from that of $G-b'I$ by the rank-one determinant formula. A positive rank-one update cannot reduce the count above $b'$ and the rank is at most $k+1$. Thus the new count is $k+1$. The inverse update formula gives

$$
 \Phi(G+uu^\dagger,b')=\Phi(G,b')-
 \frac{\langle u,R^2u\rangle}{1+\langle u,Ru\rangle}\le\Phi(G,b).
$$

This proves the induction and the lemma.

**Polar step.** Let $V$ have the selected vectors as columns and $V=U R$ be its polar decomposition, with $U^\dagger U=I_m$ and $R\ge\sigma I$ for $\sigma=\sqrt{15/32}$. Let $D_a$ collect their real centers for $A$ on its diagonal. Put $Z=A V-V D_a$ and $L=U^\dagger A U-D_a$. Then

$$
 (I-UU^\dagger)Z=(I-UU^\dagger)A U R,\qquad
 U^\dagger Z+Z^\dagger U=L R+R L.
$$

Using the eigenbasis of $R$ in the second equality gives $`\|L\|_F\le\|U^\dagger Z\|_F/\sigma`$. Combining the orthogonal components gives

```math
 \|A U-U D_a\|_F\le \|Z\|_F/\sigma,
```

with ordinary unnormalized Frobenius norm. The same holds for $B$. Hence the orthogonalized columns have total squared spread $O(m h^2)$. They stay in the positive band since their span is unchanged.

## 4. The phase labels

By Markov's inequality at least half the orthogonalized columns have total squared deviation from their own two centers at most $2 C_1 h^2/\sigma^2$. Keep them, group by common center pair and take the orthogonal projection onto each group. Add the remaining orthogonal complement. This gives $O(h^{-2})$ sectors. Since $W\ge c_0d/2$, the selection lemma gives $m\ge c_2 d$ with $c_2>0$. The kept sectors therefore carry a positive fraction of the trace.

In each kept sector the sum of conditional variances is $O(h^2)$ by averaging the deviations from the common centers. The conditional mean of $T$ is at least $\delta$. Thus in [Labels §1](Labels.md) we have $s_j+t_j\le C h^2$ and $c_j\ge\delta h^2/2$. Rationalizing at $\lambda=1/2$ gives $F_j(1/2)\ge c_j^2/(2(s_j+t_j))\ge c_3 h^2$. Summing proves $e_K\ge c_4 h$.

For the reverse inequality ignore the reference. The Gaussian pointer of [Records §3](../Draft-R567/Records.md) with width $h$ followed by a sharp second readout gives errors at most $h$ and $`\|[A,B]\|_2/(2h)=O(h)`$. This completes the order estimate.

**Scope.** The lower construction uses arbitrary orthogonal reference sectors and an externally hidden phase index. No control costs, finite propagation times or internal mechanism selecting that ensemble have been derived. The general theorem above establishes that the sharp label count from the spin example extends to the five-door observables when the conditional matrix limits hold. It does not prove spontaneous loss of reference access in a closed system. The [finite calculations](selection.txt) check the frame and polar identities on small matrices and a separate selection barrier trial. They are not growing equilibrium simulations.
