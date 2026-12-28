# The space required to reset a phase clock

**Daniel John Murray · Bounded Observer · R343 · Paper proof**

[Clock model](../Inside-R342/Clock.md) · [Earlier reset limit](../Inside-R342/Return.md) · [Numerical examples](reset.py) · [Replay report](reset.txt)

A machine can take longer to return to its starting state and use less room. Under an exact timing rule, the fastest possible return has a precise cost. The reason is that the machine must accommodate two lists of independent states on the way out and two more on the way back.

## 1. Results and scope

Use a fixed unit vector $x$ in complex dimension $D$, a fixed unitary $U$ and an orthogonal projection $Q$. Each tick is

$$
V(z)=U(I-Q+zQ)=A+zB,\qquad |z|=1.
$$

The same phase is used throughout a run, including the return. Write $v_t=V(z)^t x$. Fix $N\ge1$. A projection $F$ satisfies $Fv_t=0$ before $N$ and $Fv_N=v_N$ for every phase. A fixed contraction $C=CF$ gives the yes probability $`\|Cv_N\|^2`$. Its complex Fourier coefficient at order $N$ is nonzero. The terminal space can have arbitrary rank.

Demand that at a single positive integer $T$, independent of $z$, the whole unmeasured state returns to the launch ray. No measurement or intervention takes place along this trajectory. The yes probability refers to what could be read on a separate launch. There is no claim that a record survives this coherent return.

| Required return | Necessary dimension | Achievability |
|---|---:|---|
| Earlier than $2N$ | Impossible | Applies at all dimensions |
| Exactly $2N$ | $4N$ | Exact for every curve realized by an $N$-gate qubit schedule |
| Exactly $2N+1$ | At least $3N+1+\lceil N/2\rceil$ | A construction uses $4N+2$. The exact minimum is open here. |
| Any common time allowed | $2N+2$ | Exact when only a nonzero top harmonic is required. The example returns at $2N+2$. |

For $N\ge2$, the last row and the preceding bounds show that at the smallest possible dimension, the earliest possible common return is $2N+2$ if the curve can be chosen. For $N=1$ the fastest and smallest dimensions both equal four and return in two ticks is possible.

For the [sixty-use trace](../Inside-R342/Clock.md), the conditional minimum at tick 120 is **240**. Tick 121 needs at least **211** directions. With a freely chosen single cosine of order 60, tick 122 can use just **122** directions. That cosine example is a different curve. These counts concern model realizations, not the size of the apparatus that produced the published records.

## 2. Two identities that constrain the return

The vector $v_t$ is polynomial in $z$ of degree at most $t$, with extreme coefficients $A^t x$ and $B^t x$. Both are nonzero at time $N$ since the top coefficient of the yes probability is their inner product after applying $C$.

Unitarity gives $\langle x,v_t\rangle=\langle v_{N-t},v_N\rangle=0$ for $1\le t\le N$. Thus $T>N$. At return write $v_T=\lambda(z)x$. The scalar $\lambda=\langle x,v_T\rangle$ is polynomial of constant modulus one on the circle. It must be a monomial $\gamma z^q$ with $|\gamma|=1$. Otherwise the gap between its highest and lowest nonzero powers would give a nonzero frequency in $|\lambda|^2$.

Reversing $T-N$ ticks gives

$$
v_N=\gamma z^q (A^\dagger+z^{-1}B^\dagger)^{T-N}x .
$$

The two extremes $0,N$ must occur, so $N\le q\le T-N$. This proves $T\ge2N$. A second consequence of return is $\langle x,v_{T-j}\rangle=0$ for $1\le j\le N$, by reversing $j$ ticks. When $T=2N$ or $2N+1$ these zeros and the previous ones cover every positive time before return. Extracting the extreme coefficients gives

```math
\langle x,M^j x\rangle=0\qquad(1\le j<T,\ M=A,B).
```

## 3. Exact minimum at the fastest return

For either $M=A$ or $M=B$, set $P=M^\dagger M$. These two choices of $P$ are the complementary projections $I-Q$ and $Q$. In the range of $P$, consider the forward list

$$
P x,\ P M x,\ \ldots,\ P M^{N-1}x .
$$

It is independent. Applying $M$ gives $M x,\ldots,M^N x$ because $MP=M$. In any relation among these, take the largest index $j$ with nonzero coefficient and apply $F M^{N-j}$. Only that term remains, since $FM^i x=0$ for $`i<N`$ and $FM^N x=M^N x\ne0$ by coefficient extraction.

In the same sector consider a backward list $(M^\dagger)^j x$ for $1\le j\le b$. Whenever its last vector is nonzero and the next vector vanishes, this list is independent. In a putative relation, take the smallest index with nonzero coefficient and advance its power to $b$. Every other term vanishes. If $`b+N-1<T`$, every backward vector is orthogonal to every forward vector because

$$
\langle (M^\dagger)^j x,P M^i x\rangle
=\langle x,M^{j+i}x\rangle=0.
$$

At $T=2N$ one has $q=N$. Comparing powers in the reversal identity shows

$$
\gamma(A^\dagger)^N x=B^N x,\qquad
\gamma(B^\dagger)^N x=A^N x.
$$

Both next backward powers vanish. Indeed $(V^\dagger)^{N+1}x=\bar\gamma z^{-N}v_{N-1}$ has frequencies from $-N$ to $-1$, so its extreme coefficients at $0$ and $-(N+1)$ vanish. We may take $b=N$ in each sector. Each sector therefore needs $2N$ directions, proving **$D\ge4N$**.

To attain this bound for any given two-level schedule, place $2N$ pairs on a ring. Use the prescribed qubit gates $G_P(z)=I-P+zP$ on the first $N$ pairs. Apply the complementary projections in reverse order on the following $N$ pairs. After each phase gate advance to the next pair. The projections form one block diagonal $Q$ and the advance is one fixed $U$. The terminal pair is distinct from every earlier pair. Since $G_{I-P}(z)G_P(z)=zI$, the return is $z^N x$. This is the [earlier upper construction](../Inside-R342/Return.md), now with a matching lower bound.

## 4. Allowing one extra tick

Take $T=2N+1$. The only possible exponents are $q=N,N+1$. We can suppose $q=N$. Swapping $A$ and $B$ replaces the step by $zV(z^{-1})$, reversing the phase and changing the exponent from $q$ to $T-q$ while preserving the hypotheses.

First $(V^\dagger)^{N+1}x=\bar\gamma z^{-N} v_N$ has nonzero constant term $\bar\gamma B^N x$. At power $N+2$ its constant term vanishes, since $v_{N-1}$ has degree at most $N-1$. The preceding argument for $M=A$ now gives $2N+1$ directions in the range of $I-Q$.

For the other sector use the polynomial $W=zV^\dagger=B^\dagger+zA^\dagger$. Let $\beta_j$ and $\delta_j$ be the constant and linear coefficients of $W^j x$. Thus

$$
\beta_j=(B^\dagger)^j x,\qquad
\delta_{j+1}=B^\dagger\delta_j+A^\dagger\beta_j.
$$

Because $W^j x=\bar\gamma z^{j-N}v_{T-j}$ for $j\le T$, we have

$$
\beta_{N+1}=0,\qquad \delta_{N+1}=\bar\gamma A^N x\ne0,\qquad \delta_{N+2}=0 .
$$

Let $`m\in\{0,\ldots,N\}`$ be the last nonzero index for $\beta_j$, counting $\beta_0=x$. The ordinary backward list supplies $m$ independent vectors in the range of $Q$ orthogonal to the $N$ forward vectors for $M=B$.

There is a second available list $\delta_{m+2},\ldots,\delta_{N+1}$ of length $N-m$, understood as empty at $m=N$. Starting at $j=m+2$, each $\delta_j=B^\dagger\delta_{j-1}$, so each belongs to the range of $Q$. The list ends at a nonzero vector followed by zero, giving independence by the same smallest-index argument.

To see its orthogonality to the forward list, let $`0\le i<N`$ and $m+2\le j\le N+1$. We have

$$
\langle W^j x,v_i\rangle=z^{-j}\langle x,v_{i+j}\rangle=0 .
$$

The coefficient at $z^{i-1}$ is $\langle\delta_j,B^i x\rangle$, since $\beta_j=0$ and no higher coefficient of $W^j x$ can contribute. This includes the frequency $-1$ when $i=0$. Thus these vectors are orthogonal to $Q B^i x$ too.

We make no assumption about independence **between** the two backward lists. Taking the longer one gives at least $N+\max(m,N-m)$ directions in the range of $Q$. Adding both sectors proves the bound $3N+1+\lceil N/2\rceil$. An extra pair with projection zero or identity anywhere in the return half of the ring gives an upper bound $4N+2$ for the same qubit schedules.

## 5. The smallest common-return machine

The [earlier dimension theorem](../Inside-R342/Clock.md) gives $D\ge2N+1$ even without return. The [minimum-clock obstruction](../Inside-R342/Return.md) excludes equality for a common exact return at any positive time. Hence $D\ge2N+2$.

Use $N+1$ pairs on a ring. Launch $(1,1)/\sqrt2$ in the first pair. On each of the first $N$ pairs apply $\mathrm{diag}(1,z)$ and advance. On the last pair apply no phase and swap the coordinates while moving back to the first pair. The whole step again has the required fixed form. At time $N$ the terminal pair holds $(1,z^N)/\sqrt2$, and testing against $(1,1)/\sqrt2$ there gives $(1+\cos(N\phi))/2$ for $z=e^{i\phi}$. The matrix for one circuit on the launch pair is

```math
\begin{pmatrix}0&z^N\\1&0\end{pmatrix}.
```

Its square is $z^N I$. This attains the lower dimension bound with a common return at $2N+2$. In fact any probability of the form $a+b\cos(N\phi+\theta)$ lying in $[0,1]$ is available by a fixed terminal effect with diagonal entries $a$ and off-diagonal entries $b e^{i\theta}$ and its conjugate. The eigenvalues $a\pm |b|$ certify the effect. This construction does not settle the smallest dimension for a prescribed curve with additional harmonics at arbitrary later deadlines.

## 6. Checks and limits

Run **python -B reset.py PATH_TO_R341** with NumPy and the directory containing the [archived axes](../Inside-R341/gates.csv). The [script](reset.py) checks matrix unitarity, phase projections, vector-polynomial coefficients, terminal timing, chain independence and the returned monomial. The [report](reset.txt) uses all eight schedules for the fast and extra-tick machines. The last column uses the separate cosine example in a basis where the swap is diagonal. The finite calculations are checks on the constructions. The lower bounds above are paper proofs.

The proofs demand exact silence, exact completion and an exact return for every phase. The experimental curves only constrain the required harmonic within the [earlier model and tolerance](../Inside-R342/Clock.md). No return experiment is inferred. A working device that can discharge information into an external environment or retain a distinct record outside the returning state has a different resource account.

