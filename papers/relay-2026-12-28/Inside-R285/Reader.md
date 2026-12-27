# What a finite observer can learn from a finite source

[Guide](README.md) · [Construct the reader](Construction.md) · [The full measurement](Projector.md) · [Exact counts](frontier.txt) · [Interactive comparison](index.html)

## A question with two physical budgets

A source emits two occupation bits at each contact. Each bit describes an empty cell or an occupied pair of fermionic modes. In the earlier crossed-pair example the cells are A0 with B1 and A1 with B0, each occupied pair carrying energy four in the model units. Call that one charge. The reference signal has a single phase throughout the run,

$$
g(z)=\tfrac12(|00\rangle+z|01\rangle+z|10\rangle+z^2|11\rangle),\qquad |z|=1 .
$$

Use the phase average of $g(z)^{\otimes N}$, equivalently $\rho_N=\sum_k |u_k\rangle\langle u_k|$ with $u_k=2^{-N}\sum_{|x|=k}|x\rangle$. The sum uses paired occupation strings of $2N$ bits with $k$ ones. A common phase is an explicit experimental choice. A new independent phase each turn changes the problem.

The rival is a closed source. It receives one unit at every contact. Its entire retained charge lies in a fixed interval of integer width $D$ including its initial and final states. Count every drive or reservoir, allow arbitrary neutral memory and programmed charge-conserving isometries, and require permanent release. For a paired history define $X_0=0$ and $X_j$ as the number of occupied bits through contact $j$ minus $j$. Every supported basis history satisfies

$$
\max_j X_j-\min_j X_j\le D .
$$

Indeed the charge left is the starting level minus $X_j$. This is a statement about support, valid also in superposition. Every satisfying history can be scheduled by choosing a suitable starting level in $[0,D]$. The rival may emit off-code states, so our readers check each raw release and flag these. Continue the code check even after an inconclusive branch. Without feedback, disjoint checks commute with operations on earlier inputs, so the paired component can be analysed separately.

The reader starts independently. It processes each release once. Count **all** quantum memory available again after a cut, including delays, pre-shared workspace and phase references. Within any classical transcript its total charge spectrum has diameter at most $W$. Controls and final readout have conserving dilations. Fresh auxiliaries are independent and charge invariant. Classical history, computations on it, neutral degeneracy, exact settings and timing are free. No reader feedback to the source, reused discards or extra phase supply. We allow a fixed initial reader reference. On invariant inputs its charge dephasing gives identical probabilities by covariance. Both inputs used for the lower bounds are invariant.

A flag rejects the ideal. Let $N_{95}$ be the shortest deadline with flag probability at least 0.95 on **every** rival and at most $\epsilon$ on the reference, $0\le\epsilon\le0.05$. The constructions have the same ideal rates for each fixed phase.

## The result

For $L=D+2$, $D\ge1$, integer $W\ge0$, with division by zero and $\log(1/0)$ interpreted as infinity,

```math
\boxed{N_{95}=\Theta\!\left(L^2\left[1+\min\left\{L/W,\log(1/\epsilon)\right\}\right]\right).}
```

At $W=\epsilon=0$ the task is impossible at every finite deadline. The finite orders are uniform in the budgets. They have three useful refinements.

1. With no reader charge range, the exact minimum false-alarm probability for guaranteed power $p$ at horizon $N$ is $p$ times the ideal probability of a range at most $D$.
2. If $D\to\infty$, $\epsilon>0$ and $s=\log(1/\epsilon)\to\infty$ and $Ws/L\to0$, then $N_{95}\sim (4/\pi^2)L^2s$. Simple counting wins to leading order even against coherent readers with that budget.
3. With zero false alarms and $1\le W=o(D)$ the necessary and sufficient leading coefficients currently bracket the optimum,

```math
(0.303531\ldots+o(1))\,L^3/W\le N_{95}\le(2.705359+o(1))\,L^3/W .
```

The exact expressions are $\log(20)/\pi^2$ and $2(37/36)^3\log(36\cdot78^2)/\pi^2$. The upper decimal is rounded. The constructive bound needs at most $\min(W,D)+2$ carried quantum dimensions. No optimality of this dimension is asserted.

These laws compare one pair of hypotheses. They do not follow from finiteness alone.

## 1. Which histories can still interfere?

Write $F$ for the flag effect. Within any fixed total-charge block,

$$
F_{xy}=0 \quad\text{if}\quad |X_j(x)-X_j(y)|>W\ \text{at any cut } j .
$$

For the bounds on invariant inputs use the dephased reader described above. Resolve initial and incoming charges, discarded charge and the classical transcript through the cut. In each refined Kraus map, memory charge equals prefix input charge plus a fixed offset. Two images separated by more than $W$ cannot both occur in this map. Subsequent measurements have access only to that memory and the suffix. Sum over refinements. This argument applies separately at every cut, with early stops padded by discards. A large collection of neutral labels cannot restore these entries.

When $W=0$ only identical **contact counts** can interfere. Within a given count word $c$, the ideal component is a product of the uniform local rays of the indicated charges, including $(|01\rangle+|10\rangle)/\sqrt2$ at charge one. For every legal $c$ that same normalized product is a valid rival using a deterministic charge route. Thus the diagonal contribution on each such ray is at least $p$. The identical-count blocks exhaust the ideal probability calculation. Equality follows by measuring the counts and flagging with probability $p$ precisely on legal words, with off-code outcomes always flagged.

Let $A_d$ have $d+1$ levels with diagonal two and adjacent entries one, $K_d=A_d/4$, and $S_d(N)=\mathbf1^T K_d^N\mathbf1$, with $S_{-1}=0$. A path of range $r$ admits $`(D+1-r)_+`$ placements. Subtracting placements on the next smaller ladder counts each legal path once. Hence the exact price is

```math
\boxed{\epsilon_{\min}(W=0)=p\,[S_D(N)-S_{D-1}(N)] .}
```

It is positive at any finite $N$ if $p>0$. For $D=4,p=0.95$ the first horizons at false budgets 0.05, 0.001 and one in a million are 63, 121 and 221. The classical coin matters. Always flagging legal paths gives a different threshold.

## 2. A single stationary rival gives the lower bound

Write $\lambda_d=\cos^2(\pi/(2(d+2)))$, $\lambda=\lambda_D$, and $h_i=\sqrt{2/L}\sin(\pi(i+1)/L)$. Then $K_Dh=\lambda h$. Use initial probabilities $h_i^2$ and amplitude $\sqrt{h_b/(4\lambda h_a)}$ for each letter taking level $a$ to $b=a+1-\text{count}$. Omit exits. The eigenvector identity gives unit columns, conservation gives orthogonality, and detailed balance gives stationarity. Tracing the final level gives a sum of outer products of vectors
$$
v_{ab}=\sqrt{h_a h_b/\lambda^N}\ P_{ab} u_{N+a-b},
$$
where $P_{ab}$ selects histories staying on the ladder from $a$ to $b$. Missing sectors are zero. Multiplication of the amplitudes telescopes.

Even an unrestricted reader needs order $L^2$. Purify the source using orthogonal labels $a,b$ and the ideal with the same labels and vectors $`\sqrt{h_a h_b}\,u_{N+a-b}`$. For each total sector the squared weights sum to at most one by Cauchy. Supply the unused weights with extra orthogonal labels. The overlap is $\lambda^{N/2}$ by normalization of the rival. Resolving flag and no flag and using Cauchy gives
$$
 \lambda^{N/2}\le\sqrt{\epsilon}+\sqrt{\mathrm{miss}} .
$$

For $2W\le D$ let $R_{ab}$ retain only paths staying inside $[W,D-W]$ including endpoints. Within the total sector every such row is uncoupled by $F$ from every path outside $P_{ab}$. For $M=I-F$, $M^2\le M$. Apply the reverse triangle inequality to the direct sum of $R_{ab} M v_{ab}$. In the subtracted term drop $P_{ab}$ by the row identity. For each $k$ the sum of $h_a h_b$ with $k=N+a-b$ is at most one and $`\sum_k\|Fu_k\|^2\le\epsilon`$. This proves
$$
 \sqrt{\mathrm{miss}}\ \ge\ \sqrt{B}-\sqrt{\epsilon/\lambda^N},\qquad
 B=\lambda^{-N}h_{\rm in}^T K_{D-2W}^N h_{\rm in}
 \ge \frac{L-2W}{L}\left(\frac{\lambda_{D-2W}}{\lambda}\right)^N .
$$
Here $h_{\rm in}$ is restricted to the interior. All eigenvalues are nonnegative. Retain the top mode alone. In centered coordinates the wider cosine profile is pointwise larger before normalization, giving the stated overlap.

For $W\le L/8$ and $D\ge1$ with integer widths the interior exists. The log derivative of $\lambda_{L-2}$ with respect to $L$ is $\pi\tan(\pi/(2L))/L^2$. For $0\le x\le\pi/6$ we have $\tan x\le 2x/\sqrt{3}$. Integration gives $-\log\lambda\le\pi^2/(2\sqrt{3}L^2)<4/L^2$. The interior log gap is at most $47W/L^3$ by $\tan x\le2x$ on $[0,\pi/4]$. At any $N\le L^2\min(L/W,s)/256$ we get $B\ge(3/4)e^{-47/256}>3/5$ and $\epsilon/\lambda^N\le\epsilon^{63/64}<1/10$, interpreting zero directly. This excludes 5% miss. For larger widths the unrestricted lower bound suffices. At zero false alarms and $W=o(D)$ the gap is $(\pi^2+o(1))W/L^3$, yielding the lower coefficient in the result.

## 3. Upper bounds and the crossover

Counting alone costs $O(L^2s)$ for positive error. In a block of $16(D+1)^2$ contacts the ideal probability that even the endpoint is within $D$ of zero is below one half by the central binomial bound $\binom{2n}n/4^n\le 1/\sqrt{n+1}$ (induction). Use disjoint blocks. Counts are independent under every ideal phase. The zero-error construction costs $O(L^2+L^3/W)$ at positive width by the [coupling and clearing proof](Construction.md). Choose the cheaper valid procedure.

For the sharper counting regime fix $\eta>0$. At $N\le(1-\eta)(4/\pi^2)L^2s$, $s\to\infty$, $Ws/L\to0$ and $D\to\infty$, the interior term tends to one while $\epsilon/\lambda^N\to0$. This excludes the target. Conversely cover every legal placement by at most $c$ intervals of diameter $D+\lfloor D/c\rfloor$ or $D+\lceil(D+1)/c\rceil$ using the grid in [Construction](Construction.md). For fixed sufficiently large $c$ the ideal survival probability in each such interval is at most $3\lambda_{D+\lceil(D+1)/c\rceil}^N$ once $N\ge(D+\lceil(D+1)/c\rceil+2)^2$, by the sine sum there. At $N\ge(1+\eta)(4/\pi^2)L^2s$ their sum is below $\epsilon$ eventually. Send $\eta$ to zero. The joint limit requires growing $D$. At fixed $D$, width zero instead has exponential decay rate $-\log\lambda_D$.

## What would change the answer?

The exact-zero task has a compulsory cubic cost at fixed positive width. A sufficiently fast shrinking tolerance also reaches that order. Constant tolerance permits quadratic cost with no reader charge. These are statements about the allowed probability of wrongly rejecting the ideal. Instrument drift, loss, calibration error and approximate conservation require their own model. No experimental false-alarm guarantee is implied.

See [width.py](width.py) for the detailed cut argument and centered reader, [frontier.py](frontier.py) for counts and [Checks](Checks.md) for the formal scope.
