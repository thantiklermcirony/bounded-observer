# Which experiment could actually fail?

**R515 · Two tests with different conclusions · Synthetic calculations only**

[Classical simulation theorem](Letters.md) · [Code](experiment.py) · [Results](experiment.txt)

## 1. Four inputs, three signs, one product

Two independent copies of the $+X$ qubit state and two of $+Z$ are prepared. Randomly choose which of two arrangements to run. Each comparison measures the swap sign and retains one qubit. Compare the two survivors. Multiply the three signs. Record a success if the product is positive.

| Arrangement on the first round | Expected product | Success probability |
|---|---:|---:|
| Compare the two X copies together and the two Z copies together | 1/2 | 75% |
| Make two X–Z comparisons | 3/8 | 68.75% |

For the ideal projective swap, the projectors on a pair are $(I\pm S)/2$. Expanding on independent inputs and tracing out the second qubit gives the two subnormalized survivors $(N\pm J)/2$ with
$$
N(A,B)=\frac{\mathrm{Tr}(A)B+\mathrm{Tr}(B)A}{2},
\qquad J(A,B)=\frac{AB+BA}{2}.
$$
The [script](experiment.py) sums all eight joint histories per arrangement by exact arithmetic. At equal independent sample sizes $m$ the probability of mistaking an equal or reversed mean for a gap at least $1/32$ is at most $\exp(-m/1024)$ by Hoeffding's inequality applied to the difference. The same bound applies to missing the ideal $1/16$ gap at that threshold. Taking $m=3068$ per arrangement puts each bound below 5%. This presumes fixed independent trials, no drift, no discarded signs, and a threshold set before looking. A real comparison of a survivor can introduce disturbance or correlated errors.

**The loophole matters.** In a classical two-letter model with arithmetic return, let $a^2=a$, $b^2=b$ and $ab=(a+b)/4$. All branch probabilities are valid. The two four-input means are $1/2$ and $3/16$. The model fails grouping on $a,a,b$, giving $1/2$ versus $3/8$. This control from R510 shows why four-input data without the earlier laws cannot exclude every finite classical simulator. The quantum calculation is a prediction of standard theory as well.

## 2. A five-label test that does not require the comparison laws

Suppose each record carries one of at most $k$ classical labels. A source $i$ independently samples a distribution $p_i$ on them. Given the two labels the comparator reports minus with a fixed probability. Symmetrize input order. No extra information about the sources reaches the comparator and no shared randomness coordinates the draws. These conditions still matter. We place no constraint on what the comparison returns.

Write $m_{ij}$ for the minus probability. Suppose every $m_{ii}\le\epsilon$. For a threshold $\tau>0$ let $S_i$ consist of labels of probability at least $\tau$ under $p_i$. If $S_i\subseteq S_j$, write $h(a)$ for the minus probability against source $j$ given the first label $a$. Outside $S_i$ the contribution is at most $k\tau$. Inside $S_i$ we have $p_i(a)\le p_j(a)/\tau$. Thus
$$
m_{ij}\le k\tau + m_{jj}/\tau \le k\tau + \epsilon/\tau .
$$
See [Letters.heavy](Inside.lean). If every distinct-source rate exceeds this bound, the sets form an antichain. There are at most $\binom{k}{\lfloor k/2\rfloor}$ such sets. To see this, a uniformly random ordering of the labels has at most one member of the antichain as a prefix set. Each particular set of size $s$ appears with probability $1/\binom{k}{s}$. Sum those probabilities. The exact-zero version uses ordinary supports. Related classical and quantum comparison problems appear in [one-sided fingerprinting](https://arxiv.org/abs/quant-ph/0507048).

**Proposed design.** Five labels allow at most ten incomparable supports. Use twelve preparations. For $k=5$, $\tau=0.01$, a self-minus rate below $0.0005$ on every preparation and cross-minus rates above $0.10$ on every different pair are impossible together. Fewer labels are covered by padding with unused ones.

Use twelve pure qubit states pointing to the vertices of a regular icosahedron on the Bloch sphere. A convenient coordinate list is the cyclic permutations of $(0,\pm1,\pm\phi)$ divided by $\sqrt{1+\phi^2}$ with $\phi=(1+\sqrt5)/2$. Ideal swap has $m_{ij}=(1-r_i\cdot r_j)/4$, so self rates vanish and the smallest cross rate is $(1-1/\sqrt5)/4$, about 0.13820.

Fix all settings beforehand, randomize their execution order, and use 6,000 independent trials for each of the 12 equal and 66 unequal pairs. Count **468,000 comparisons** in total. Flag incompatibility with the five-label class only if every equal pair gives zero minus signs and each unequal pair gives at least 696. For a five-label model at least one population rate must fail the required condition. Passing everything implies passing that one setting. For an offending self rate the probability is at most $0.9995^{6000}<0.05$. For an offending cross rate Hoeffding gives $\exp(-2\cdot6000\cdot0.016^2)<0.05$. No selection among favorable settings is allowed. In the ideal qubit model the chance of failing at least one setting is bounded by $66\exp[-6000D(0.116\Vert0.13819660\ldots)]<0.00015$, using binary relative entropy with natural logarithms.

This is a demanding target. One false minus on a same-source setting prevents a pass. Loss filtering, source-label leakage, shared randomness, comparator drift, or changing behavior across trials invalidate the stated error analysis. The test is a proposal. No hardware data have been collected. Rejection would concern the specified five-label model under its independence conditions.
