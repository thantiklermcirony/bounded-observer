# The cost of preparing shared evidence

**Daniel John Murray · Bounded Observer · R352 companion · 29 December 2026 · Research draft**

[Paper](Blank.pdf) · [Main result](../Inside-R352/Share.pdf) · [Source](../Inside-R352/Source.md) · [Checks](Checks.md)

## 1. What makes a source useful?

Two observers have each checked a set of instructions in private. They can use the same source to predict something they have never tried together. But who prepares the source? It would be easy to hide all the work in a supply of perfect starting states.

Here the apparatus begins completely mixed. A register with $k$ levels begins in one specified pure state. Allow a single arbitrary joint unitary and then ignore the register. Nothing else is supplied. We ask how much of the new state both observers can detect.

**Result.** A majority for both is possible exactly when their verified spaces overlap and twice the product of frame size and register size exceeds the system dimension. This is an optimum with full control and known frames.

For exact preparation of any specified state, a second result confines the smallest register to two consecutive integers. We give an explicit construction and examples in which the larger integer is necessary. This separates preparing one useful signal from preparing a specified distribution of signals.

## 2. Two observers and one blank register

Use the frame model of R352. Let $P,Q$ be projections onto the two verified spaces of dimension $n$ inside dimension $d\ge2n$. The theorem gives isometries $T,U$ with $P=TT^\ast$, $Q=UU^\ast$, and after a phase choice $T^\ast U=cI$ with $0\le c\le1$. For a source $\rho$ their coverages are $\mathrm{Tr}(\rho P)$ and $\mathrm{Tr}(\rho Q)$. A perfect reference transfer actually succeeds with probability $c^2$.

With $A=(P+Q)/2$, the smaller coverage is at most $\mathrm{Tr}(\rho A)$. For $c<1$ the $n$ normalized sums and $n$ normalized differences

$$
\frac{Te_j\pm Ue_j}{\sqrt{2(1\pm c)}}
$$

are orthonormal eigenvectors of $A$ with eigenvalues $(1\pm c)/2$. Each eigenvector has equal coverage at both observers. The remaining eigenvalues vanish. For $c=1$ use the shared frame and any orthonormal complement.

The joint input $(I_d/d)\otimes |0\rangle\langle0|$ is uniform on a $d$-dimensional subspace. Unitary evolution can move that subspace anywhere. Its output is $\Pi/d$ for an arbitrary rank-$`d`$ projection $\Pi$ in dimension $dk$, and the source is the partial trace over the register. This accounts for the whole spectrum of the joint input.

## 3. The threshold for common evidence

Put $x=\min(nk,d)$ and $y=\min(nk,d-x)$. The best possible smaller coverage is

$$
\boxed{\quad t_k=\frac{x(1+c)+y(1-c)}{2d}.\quad}
$$

In the eigenbasis of $A\otimes I_k$ the diagonal of $\Pi$ lies in $[0,1]$ and sums to $d$. To maximize its weighted sum, fill the largest $d$ entries of the spectrum. A projection onto those basis vectors exists and attains equal coverage for both observers. Thus optimizing the average also optimizes the minimum.

If $2nk\le d$, both nonzero bands fit and $t_k=nk/d\le1/2$. Otherwise $x+y=d$ and $x>y$, so $t_k=1/2+c(x-y)/(2d)$. In particular

$$
t_k>1/2\quad\Longleftrightarrow\quad c>0\ \text{ and }\ 2nk>d .
$$

A common coverage of at least $t>1/2$ implies $c\ge2t-1$ even without any register model. If the resource limit is trusted, the stronger bound is $c\ge d(2t-1)/(x-y)$ when $x>y$. Exceeding the maximum at $c=1$ contradicts the premises.

For $n=4$, $d=16$ and $c=3/5$, one, two, three and four register levels permit respectively 25, 50, 65 and 80 percent. More levels cannot improve the last number.

## 4. The cost of an exact state

Now forget the two frames and prescribe an arbitrary density matrix $\rho$ on $d$ directions. Let $\lambda_i$ be its eigenvalues. Write $k_\ast$ for the smallest register dimension that prepares it exactly using the same resources. Then

$$
M=\left\lceil d\max_i\lambda_i\right\rceil,\qquad
\boxed{\quad M\le k_\ast\le M+1 .\quad}
$$

**Lower bound.** Since $\Pi\le I$, tracing out the register gives $d\rho\le kI$. This forces the left inequality. It need not be sufficient because the joint spectrum is fixed.

**Construction.** Set $t_i=d\lambda_i$. These nonnegative lengths sum to $d$ and each is at most $M$. Reorder them so the successive sums $p_i$, with $p_0=0$, satisfy

```math
i\le p_i<i+M .
```

Indeed let the current excess be $e=p_i-i$. If $e\ge1$, take a remaining length at most one. Such a length exists because the remaining average is below one. The new excess lies between $e-1$ and $e$. If $e<1$, take a length at least one if available. The new excess is nonnegative and strictly below $M$. Otherwise every remaining length is below one and the sum of all remaining deficits is $e$. Any next length works. Induction proves the ordering.

## 5. Turning the lengths into a physical operation

Lay the lengths consecutively on $[0,d]$. Let $a_{ij}$ be the length of overlap of $[p_{i-1},p_i]$ with the unit interval $[j-1,j]$. The row sums are $t_i$ and the column sums are one. Positive overlap implies $`p_{i-1}<j`$ and $p_i>j-1$, whence

$$
0\le j-i\le M .
$$

For each input basis state with blank register choose the output

```math
\psi_j=\sum_{i:a_{ij}>0}\sqrt{a_{ij}}\,|i\rangle\,|j-i\rangle .
```

There are at most $M+1$ labels. Within each column the labels are distinct, so tracing out the register leaves a diagonal mixture. Across columns the ordered pairs $(i,j-i)$ are distinct, so the outputs are orthogonal. The column sums normalize them. Complete these two orthonormal lists to bases to obtain a joint unitary.

A uniform mixture of the outputs now gives diagonal entries $t_i/d=\lambda_i$ in the ordered eigenbasis. This proves the upper bound. There are at most $2d-1$ nonzero coefficients in these specified columns since the two partitions have at most $2d-2$ internal boundaries in total. Completing the rest of the unitary and implementing it with available interactions are separate problems.

## 6. Why the extra level can be necessary

In dimension five prescribe $d\rho$ with eigenvalues $2,2,1/3,1/3,1/3$. Two register levels would saturate the first two directions. Their four joint directions would lie entirely in the projection. The single remaining pure vector can give reduced rank at most two, yet the remaining target has rank three. Thus three levels are necessary and sufficient.

**A family strictly inside the bound.** Fix an integer $m\ge2$, put $d=m^2+1$, and choose a small positive $e$. Give $d\rho$ its first $m$ eigenvalues $m-e$ and give the other $d-m$ eigenvalues $b=(1+me)/(d-m)$. Choose $e$ so $M=m$, $`b<m-e`$ and $me<(d-2m)b$. This is possible since $d-2m=(m-1)^2>0$.

If $k=m$, a rank-$`d`$ projection must contain a unit vector in the tail system space tensored with the register, since the leading joint space has dimension $`m^2<d`$. This vector alone contributes tail trace one with reduced rank at most $m$. The entire tail has trace $1+me$. On at least $d-2m$ unused tail directions the required mass is at least $(d-2m)b$, greater than the available $me$. This contradiction shows $k_\ast=m+1$ even with strict slack in $d\rho\le m I$.

The extra cost here is one level of the register. Its logarithmic cost in bits is $\log_2(1+1/m)$.

## 7. Repeating an independent experiment

For $N$ systems initially uniform and one pure register, require the exact output $\rho^{\otimes N}$. Its largest eigenvalue is $\lambda_{\max}^N$. Hence for $s=d\lambda_{\max}$ the needed dimension $K_N$ lies from $\lceil s^N\rceil$ to $\lceil s^N\rceil+1$. The cost per system approaches $\log_2 s$ bits. A completely mixed target costs nothing.

For a target lower coverage $t$ between $n/d$ and $(1+c)/2$, minimize $\lambda_{\max}$ over qualifying single-system states. The answer is

```math
\lambda_\ast(t)=
\begin{cases}
t/n,& t\le1/2,\\
(t-(1-c)/2)/(nc),& t>1/2 .
\end{cases}
```

The second range requires $c>0$. In the first range both observer probabilities are at most $n\lambda_{\max}$. Put mass $t$ uniformly in each band and spread the rest uniformly outside. At $d=2n$ this case only requires $t=1/2$. In the second range at most $n\lambda_{\max}$ mass fits in the upper band. Put that much there and the rest in the lower band, uniformly within each. These choices attain the bounds with equal coverages.

Thus the exact independent rate is $\log_2(d\lambda_\ast(t))$. Requiring only average coverage on a batch allows correlations and has a different cost. For $n=2,d=4,c=3/5,t=13/20$, independent copies cost about 0.585 bits each. The average criterion costs about 0.189 bits.

## 8. The physical meaning of the blank

A prepared register is a resource. If it must be returned exactly to its pure state, the joint output factors because one marginal is pure. The original joint spectrum then forces the system to remain uniform. To obtain the advantage we have to leave a change somewhere else.

This gives a precise sense in which a supply of order, sometimes called negentropy, can matter to an observer. It quantifies a local preparation task. It does not identify a new field, an energy scale, an origin for the blanks or a universal force that produces life. No Hamiltonian, reservoir or rule of energy conservation was specified for the preparation unitary.

**Prior work.** The largest-eigenvalue scale is familiar in [the resource theory of purity](https://arxiv.org/pdf/1612.07570#page=5), where unital operations are allowed. The spectral compatibility problem is related to [Li, Poon and Wang](https://arxiv.org/abs/1403.1108). Here the global spectrum is fixed to a uniform projection and the only extra system is the register being counted. We give an explicit construction for that restriction and make no priority claim.

**Verification.** The accompanying checks enumerate 38,599 rational spectra, including an explicit three-level preparation for the five-dimensional failure. That enumeration checks the construction. Necessity of the extra level comes from the argument on page six. The catalogue distinguishes formal statements from written proofs.
