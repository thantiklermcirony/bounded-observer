# The second reading of a finite reference

**Daniel John Murray · Bounded Observer programme · R79 · 24 December 2026**

[Try the comparison](../Demo/index.html) · [Guide](../README.md) · [First-use optimum](../Witness/README.md) · [Lean](Second.lean) · [Report](Lean-log.txt)

Imagine a clockmaker with a single phase reference, two incoming signals and an isolated notebook. With two energy levels the first phase visibility can reach **0.5**. Taking it all leaves at most **0.353553** for the next reading. The best equal allocation is **0.433013 on both**. A finite reference can be rationed. The two choices have different signatures even if every outcome is recorded and no trials are discarded.

| Levels | Best first $X$ | Best next $X$ after that first | Largest equal $X$ | Largest equal three-response score on both launches |
|---:|---:|---:|---:|---:|
| 2 | 0.50000 | 0.35355 | 0.43301 | 0.29277 |
| 3 | 0.70711 | 0.62231 | 0.65751 | 0.42159 |
| 5 | 0.86603 | 0.83604 | 0.84450 | 0.51269 |
| 6 | 0.90097 | 0.88144 | 0.88633 | 0.53105 |
| 10 | 0.95949 | 0.95418 | 0.95527 | 0.55975 |

[First-priority calculation](check.py) · [Results](results.txt) · [Full tradeoff and balanced points](frontier.py) · [Two-sided numerical certificates](frontier.txt)

## 1. The promise

A signal has energies $0,1$ and the only system passed from one meter to the next is a nondegenerate ladder of $D\ge2$ consecutive energies. The two incoming qubits are independent of each other and initially independent of the ladder. Each meter can use fresh stationary resources. Interactions conserve total energy, readout records are invariant, the old signal and records are isolated, and the second instrument is fixed independently of earlier results. Correlations with those isolated records are allowed. Work with a fixed design. An uncounted shared classical random setting passed from one meter to the other would be extra memory.

The first visibility $g_1$ measures the response on opposite $X$ inputs. The input label stays hidden. Supply an equal mixture of the inputs so the reference for the next independent trial is the unconditional output for $I/2$. The second visibility $g_2$ uses this state. Both meters can be calibrated to yield effective observables $g_i X$. The basis phase is common. The cost of preparing test inputs is separate. The comparison assesses two marginal responses. For joint probabilities and devices that may keep spent wires see [Block](../Block/README.md).

For a separated [R78 readout](../Witness/README.md), a phase visibility $g$ gives an optimal common contrast $q(g)=g/\sqrt{2+g^2}$. The preceding path channel is diagonal and unital when the sign is ignored. It therefore delivers $I/2$ on average. It does not itself use the ladder. Use independently prearranged flag measurements on the two trials. This maps the two-use predictions to the full three-response task. Joint storage or feedback to the reference would change the calculation.

## 2. All possible pairs reduce to two chains

Choose probabilities $p_j$ on $`0\le j<D`$. For each site choose two nonnegative real two-vectors $A_j,B_j$ satisfying

```math
\|A_j\|^2=\|B_j\|^2=p_j,\qquad A_0=(\sqrt{p_0},0),\quad B_{D-1}=(0,\sqrt{p_{D-1}}).
```

The attainable nonnegative pairs are exactly those bounded componentwise by
$$
\boxed{\quad
g_1\le \sum_{j=0}^{D-2} A_{j+1}\cdot B_j,\qquad
g_2\le\tfrac12\sum_{j=0}^{D-2}(A_j\cdot A_{j+1}+B_j\cdot B_{j+1}).
\quad} \tag{1}
$$

**Necessity.** Resolve each first-instrument Kraus operator by outcome and definite energy shift $\ell$. This follows by conditioning on initial stationary ancilla energies and tracing the final environmental energy basis. For input $|i,j\rangle$ the ladder output is $j+i+\ell$. Collect the norms of its coefficients in two bins $\ell\ge0$ and $\ell<0$. Multiply by $\sqrt{p_j}$. These give $A_j$ for $i=0$ and $B_j$ for $i=1$. Trace preservation gives both norms and the forbidden edge transitions force the endpoint zeros.

For the first off-diagonal signal effect, only inputs $|0,j+1\rangle,|1,j\rangle$ can interfere. The record sign has modulus at most one. Use $|\rho_{j+1,j}|\le\sqrt{p_jp_{j+1}}$ and Cauchy–Schwarz within each bin. For the next meter the relevant resource is the sum of moduli of the returned adjacent matrix elements. Each can come only from adjacent inputs at the same shift and fixed $i$. Summing the triangle and bin bounds for both equally likely $i$ gives (1). The second readout cannot exceed that sum by the single-use lemma.

**Sufficiency.** Start with amplitudes $\sqrt{p_j}$. For $C_{0j}=A_j$, $C_{1j}=B_j$, take sign $r=\pm1$ and bin $k=0,1$ with Kraus operator

```math
K_{rk}|i,j\rangle=r^i\,\frac{C_{ij,k}}{\sqrt{2p_j}}\,|j+i-k\rangle .
```

Zero endpoint amplitudes omit invalid kets. At a zero population choose any normalized allowed column pair before weighting. Only shifts $0,-1$ occur, with the discarded output qubit carrying energy $k$. Summing over signs cancels cross terms between inputs of equal total energy. Norms give completeness. The signed input observable attains the first bound. The returned adjacent entries all add constructively on input $I/2$, so the ordinary sector swap of the second reader attains the other bound. Independent sign flips can decrease either response without changing the reference. A prescribed mixed initial state can reduce both optima.

Use squared components as variables. Each product in (1) is a geometric mean of two nonnegative variables, with a second-order cone for its hypograph. The norm constraints become linear. Thus (1) is a finite convex description of the whole tradeoff for any $D$.

## 3. Exact cost of taking the largest first reading

Write $g=\cos(\pi/(D+1))$. Equality $g_1=g$ forces the positive sine profile $p_j=2\sin^2((j+1)\pi/(D+1))/(D+1)$ by the simple top eigenvalue. Equality on all cross edges makes the unit directions of $A_{j+1}$ and $B_j$ coincide. Call the angle of $A_k$ from the horizontal $\theta_k$, and that of $B_{k-1}$ the same $\theta_k$. The endpoints are $0,\pi/2$. Set $\delta_k=\theta_{k+1}-\theta_k$. Grouping the adjacent terms in (1) gives
$$
g_2\le\sum_{k=0}^{D-1}w_k\cos\delta_k,\qquad
w_k=\tfrac12\sqrt{p_k}(\sqrt{p_{k-1}}+\sqrt{p_{k+1}})=g p_k,
$$
where boundary neighbors are zero. The increments sum to $\pi/2$. Cosine is concave on $[-\pi/2,\pi/2]$. For the unique $0<\lambda<\min_k w_k$ solving
$$
\sum_k\arcsin(\lambda/w_k)=\pi/2 ,
$$
choose $\delta_k=\arcsin(\lambda/w_k)$. Existence follows by monotonicity and the two equal minimum weights. At this choice all tangent slopes of the weighted cosines coincide. Summing the tangent inequalities cancels the first-order terms and proves the exact optimum
$$
\boxed{g_2^{\max}(g)=\sum_k\sqrt{w_k^2-\lambda^2}.} \tag{2}
$$
The maximizing angles are feasible and the construction in §2 attains them. The script verifies a conserving implementation.

The loss has order $D^{-3}$. Put $R=\sum 1/w_k$. Differentiating the cotangent sum obtained from the sine product at arguments spaced by $\pi/(D+1)$, then subtracting the term at zero before taking the limit, gives $\sum_{j=1}^{D}\csc^2(j\pi/(D+1))=((D+1)^2-1)/3$. Hence $R=D(D+1)(D+2)/(6g)$. Use $1-\cos x\ge2x^2/\pi^2$ and weighted Cauchy–Schwarz for the lower bound. For the upper bound take trial increments $\pi/(2Rw_k)$ and use $1-\cos x\le x^2/2$. Thus
$$
\frac{3g}{D(D+1)(D+2)}\le g-g_2^{\max}(g)
\le\frac{3\pi^2g}{4D(D+1)(D+2)}.
$$
This is a cost for the second use after a particular optimum. Multiplying it by the number of uses would assume the same starting state each time.

## 4. The entire two-level boundary

For $D=2$, let the directions of $A_1,B_0$ be $\alpha,\beta$. The common factor $\sqrt{p_0p_1}$ is maximal at $1/2$. The first expression in (1) is then $\cos(\beta-\alpha)/2$. At fixed separation $d=|\beta-\alpha|$, the second, $(\cos\alpha+\sin\beta)/4$, is largest at $\alpha=\pi/4-d/2,\ \beta=\pi/4+d/2$. Thus
$$
(g_1,g_2)=\left(\tfrac12\cos d,\ \tfrac12\cos(\pi/4-d/2)\right),\qquad 0\le d\le\pi/2.
$$
The intersection is at $d=\pi/6$, giving $\sqrt3/4$ for each reading. The [Lean proof](Second.lean) gives the whole feasible region for nonnegative responses and a supporting inequality,
$$
g_1^2\le1/4,\qquad 4g_2^2\le1/2+\sqrt{1/4-g_1^2},\qquad
g_1+2g_2\le 3\sqrt3/4 .
$$
This holds without requiring exact optimality. If the first reading is known only within an interval, insert the lower endpoint when computing an upper allowance for the next reading.

## 5. Checking larger sizes without trusting an optimizer

For a weight $s\in[0,1]$ consider $s g_1+(1-s)g_2$. A direct implementation of (1) gives a lower certificate. For an upper bound add $`\sum_j z_j(\|A_j\|^2-\|B_j\|^2)=0`$ with $z_j=-z_{D-1-j}$. Separate the two components. The nonnegative-shift component has the $2D-1$ vertices $A_0,\ldots,A_{D-1},B_0,\ldots,B_{D-2}$. Write $M$ for its symmetric matrix. Its entries are

- diagonal $z_j$ on $A_j$, $-z_j$ on $B_j$,
- $s/2$ on cross edges,
- $(1-s)/4$ on consecutive edges of a single chain.

Reflection and exchange of the chains identifies the other component with the same matrix. For **any** strictly positive vector $y$, the objective is at most $`2\max_i(My)_i/y_i`$. Indeed on each edge apply $2x_i x_j\le x_i^2y_j/y_i+x_j^2 y_i/y_j$. The diagonal terms are exact and the total squared norm of the components is two.

The [certificate code](frontier.py) uses numerical search only to propose $s,z,y$. It evaluates the bound with interval arithmetic. For the lower bound, reflect $y$ to obtain a trial second component, average the two squared norms at each site, then renormalize the two site vectors separately to their common population. The script checks actual instruments as well. To bound the best minimum over both uses, the smaller attainable visibility is a lower bound and **any** convex combination's upper certificate suffices. Independent flips equalize the responses. All 28 reported gaps between lower and upper bounds were below $10^{-9}$. The table uses rounded values. No global precision claim is based on a floating point eigenvalue.

## 6. A falsification test

Calibrate a two-level reference and use batches of two trials. Prepare the same starting reference for every batch. Within a batch prepare independent uniform $X$ eigenstates with hidden signs. Record each sign times the meter output. The sample means estimate $g_1,g_2$. Count every batch. Make the two meters independent of the labels and isolate the first output, including its record, from the second meter.

Randomize between keeping the reference and supplying a fresh one, with the second meter blind to that choice. Two fresh ideal readers give $(0.5,0.5)$. That pair violates the retained-reference inequality. Even if both lower confidence limits are 0.45, their weighted sum 1.35 exceeds $3\sqrt3/4\approx1.29904$. Check leakage from the source, other shared memories, extra energy levels, correlated preparations, sign calibration and unreported outcomes before attributing an apparent violation to the dynamics.

This is a prediction about a specified observer with finite hardware. The known single-use bound enters through [Witness](../Witness/README.md). The comparison with [long sequences](../Return/README.md) and [degenerate encodings](../Relational/README.md) states which resources can change the result.
