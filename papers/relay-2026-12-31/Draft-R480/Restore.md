# The price of perfect restoration

**Daniel John Murray · R480 · Stationary source**

[Guide](README.md) · [Interaction](../Draft-R477/Main.md) · [Blind arrays](Flag.md) · [Related times](Relation.md) · [Selected identities](Restore.lean)

The source controls the motion and never turns. Retain the source and the displays. Trace out every moving carrier. The decoder has no external age record.

## 1. Best deterministic operation

Write the channel as $|i\rangle\langle j|\mapsto |i\rangle\langle j|\otimes C_{ij}$, with unit-trace diagonal blocks $D_+,D_-$ and upper off-diagonal block $C$. Let $`s=\|C\|_1`$. Over deterministic operations returning a source qubit from this joint output, the best entanglement fidelity for a maximally mixed input and the smallest unhalved diamond distance to identity are

```math
 F_*=(1+s)/2,\qquad \min_{\mathcal R}\|\mathcal R\mathcal E-\mathrm{id}\|_\diamond=1-s .
```

**Proof.** Use a normalized Bell pair of reference and source. For each recovery Kraus operator $K_b$ let its row on the record from source $+$ to output $+$ be $\alpha_b$, and similarly $\beta_b$ for $-$. Stack the rows to form $A,B$. Both are contractions by trace preservation. The Bell overlap satisfies

```math
 4F=\mathrm{Tr}(AD_+ A^\dagger)+\mathrm{Tr}(BD_- B^\dagger)
       +2\mathrm{Re}\,\mathrm{Tr}(A C B^\dagger)\le 2+2s .
```

Use trace norm duality and $`\|B^\dagger A\|\le1`$. Extend the polar factor of $C$ to a unitary $Q$ so $C=Q|C|$. Conditionally on $+$ apply $Q^\dagger$ to the record, otherwise do nothing. Discard the record. Equivalently measure the spectral projectors of $Q$ on the record and apply the appropriate source phase. The qubit retains its populations and its off-diagonal multiplier is $s$. This attains the bound and implies $0\le s\le1$. Mixing identity with a $Z$ flip of weight $(1-s)/2$ gives this channel and the diamond upper bound. A Bell input and the binary test for the Bell projector give the matching lower bound $2(1-F)$ for any recovery.

Compare [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025), the [trace norm in Eq. 11](https://arxiv.org/pdf/1410.2313) and [Eq. 4 of this related analysis](https://arxiv.org/pdf/1502.07030). The calculation here explicitly allows a joint source and record operation.

In the [blind limit](Flag.md) we have $C=PDP$ and $s=p=\mathrm{Tr}(PD)$. With a success flag one achieves exact restoration with probability $p$ by selecting $P$. On a Bell input the complementary part is separable across the outside reference cut. No local successful operation can turn any of it into a pure Bell pair. For the [minimal relations](Relation.md) deterministic fidelity improves even though this exact success probability stays fixed. The latter conclusion extends further.

## 2. One populated time can cap every success

Use $n$ devices, the [R479 launch spin](../Draft-R479/Main.md) $u$ with $Ku=\sqrt6u$, $K=(7\chi+\sqrt5\alpha_4)/3$, reference label $+$, initial vertex zero and route $v$. At each device hold $X_b=+1$ and label $X_a=-1,+1$ by $L,R$ respectively. Allow **any** pure display superposition $\sum_w a_w |w\rangle$ over the $2^n$ words in these letters. There is no additional record. The unknown nonnegative integer ages may be dependent, with a distribution independent of the source.

**Theorem.** If at least one positive-probability tuple has every age at least two, the best probability for exact recovery of every input with a success flag is

```math
                            p_*=|a_{L^n}|^2 .
```

For the balanced product launch this is $2^{-n}$. The theorem also holds for the infinite-window limits of the zero-delay, nonzero nonnegative integer rows in [R478](../Draft-R478/Clock.md), whether or not the rows have equal subset sums.

### Local independence

At every integer $t\ge2$ the three carrier vectors $\ell(t),r_+(t),r_-(t)$ for the left branch (either label) and the two right branches are linearly independent. Here the carrier includes route, spin and vertex. Write $q=u\otimes|0\rangle$ and use the [exact recurrence](../Draft-R477/Finite.md)
$$
 W^t Vq=V f(L)q+S V g(L)q,\quad
 f=C_t+(h-i)B_t/2,\quad g=(i-1)B_t/2 ,
$$
where $L=8V^\dagger S V$, $h=\lambda/8$, $x=(8+\lambda)/16=\cos\theta$, $C_t=\cos(t\theta)$ and $B_t=\sin(t\theta)/\sin\theta$ on each eigenvalue $\lambda$. Every $B_t$ here is nonzero for positive $t$ by [the phase proof](../Draft-R477/Angles.md).

Both right vectors are symmetric in routes 1 and 2. The left branch has opposite route signs there. Its antisymmetric part is nonzero since $g(\sqrt6)\ne0$ and $\chi X_z$ is invertible. Its vertex in the compressed space stays zero, making that branch independent of the source.

Suppose $r_+=c r_-$ for nonzero $c$. Compare routes 0 and 3 after removing their nonzero launch weights. Their spin factors are $\chi$ and $-\chi$. Adding and subtracting shows that both $f(L_+)q=c f(L_-)q$ and $g(L_+)q=c g(L_-)q$. Comparing route 4 now forces the two $g$ vectors to be supported at vertex zero, since the difference of the two route operators is invertible on vertex one.

The cyclic space of $L_-$ at $q$ is spanned by $q,\chi X_zq$, with eigenvalues $\sqrt6\pm2$. Hence $g(L_-)q$ is a multiple of $q$, and $f(L_-)q$ is in the span of $q,L_-q$. Since $L_+q=L_-q$, the same conclusions hold with $+$ in place of $-$. The vector $q$ has nonzero weight on each of the four $L_+$ eigenvalues. Indeed it has both vertex flip components and $u$ cannot be an eigenvector of $K\pm2\chi$, since it cannot be a common eigenvector of $K$ and $\chi$.

Thus $B_t$ is a common nonzero real $r$ and $C_t$ is affine in $x$ on these four points, say $a+bx$ with $a,b$ real. At three distinct points we already have
$$
                    (a+bx)^2+r^2(1-x^2)=1 .
$$
The quadratic must be identically constant, so $a=0$ and $b^2=r^2=1$. This forces $\cos(t\theta)=\pm\cos\theta$, hence one of $e^{2i(t-1)\theta},e^{2i(t+1)\theta}$ is one. Both exponents use positive integer multiples at $t\ge2$, contradicting the same phase proof. This proves independence.

### From one tuple to the entire distribution

Use the specified populated tuple. All $3^n$ carrier tensors formed by choosing one of the three vectors at each site are independent, by taking tensor products of dual coordinate functionals. The tensors possible for source $+$ and for source $-$ have precisely one common word, $L^n$.

Send half of a Bell pair. The final successful reference and output state must be a multiple of its rank-one projector. By positivity this holds separately for each successful Kraus operator and each populated tuple. Before tracing carriers, the resulting vector must therefore be the Bell vector tensored with a single carrier vector, allowing the zero vector. The wrong output component vanishes for each reference label. The two correct components must agree. Independence now forces the successful operator to kill **both** source basis inputs on every populated display word other than $L^n$. These are constraints on that operator's input columns, common to every age. At all other tuples only $L^n$ can therefore contribute. Trace nonincrease bounds success by its initial weight. Projecting on this word preserves the source at every age and achieves the bound.

For an infinite-window limit the independent hidden counters average over independent copies of the [phase torus](../Draft-R477/Angles.md). This follows directly by averaging each finite Fourier term. The nonnegative probability of a successful output outside the Bell line is continuous on that torus and has integral zero. It vanishes everywhere. Choose the phase point corresponding to each independent counter equal to two. Every nonzero nonnegative row then has age at least two, giving the same argument. The limiting law need not assign positive mass to any individual tuple.

The support condition matters. If all devices only ever have ages zero or one, the initial vertex has yet to feed a source-dependent phase into any carrier. Restoration then succeeds with certainty even for an all-right launch. Likewise, retaining the carriers or turning the source changes the question.

[Restore.lean](Restore.lean) checks the quadratic argument, one power obstruction, route splitting, tag overlap, coefficient elimination and scalar bounds. The operator argument, the other power case, the tensor reduction and the torus limit are written proofs for review.
