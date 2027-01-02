# Identifying the generator with a known size limit

**Bounded Observer R583 · Written stability theorem**  
[Repeated record without a size assumption](Repeat.md) · [Fresh-record ambiguity](Alias.md) · [Lean inequalities](Selection.lean) · [Axiom log](Selection-log.txt) · [Checks](reloadcheck.py) · [Transcript](reloadcheck.txt)

Assume the stationary product, biased qubit, fixed finite evolution, local work controls and conventions of [Repeat](Repeat.md). In this note even $m=1$ is allowed. Instead of observing a repeated tail, suppose the entire hidden Hilbert space has dimension **at most** $D\ge2$. We need only the loaded emptying probability $p$ at time $T$ and the mean energy increment $\mu$. Write $S_d=\sum_{j=0}^{d-1}r^j$, $K_d=S_{d-1}/S_d$ for $d\ge1$.

## An exact structural threshold

Always $p\le K_D$. More surprisingly, the **strict** inequality $p>K_{D-1}$ already forces dimension exactly $D$ with a simple geometric hidden spectrum

```math
 b_j=r^j/S_D,\qquad 0\le j<D .
```

Indeed the successful amplitude $B$ takes each hidden eigenspace with weight $x$ into that of weight $rx$, by stationarity. Partition the eigenvalues into runs of consecutive powers $cr^j$ with multiplicities $n_j$. The contribution from each source to the probability is bounded by $cr^j\min(n_j,n_{j+1})$ by rank and contractivity. Split the histogram into horizontal layers. At height $a=1,2,\ldots$ split the positions with $n_j\ge a$ into contiguous intervals. A length $d$ interval starting at weight $x$ contributes $x S_d$ to the normalization and $x S_{d-1}$ to the bound. The bound is therefore a convex average of $K_d$, and the lengths sum to the dimension. The $K_d$ increase strictly. Exceeding the previous threshold requires a single interval of length $D$.

The same conclusion follows immediately from [Repeat, section 1](Repeat.md). Above the previous threshold $B^{D-1}\ne0$. A starting eigenvector that survives this many steps supplies $D$ distinct weights. Every successive transition has nonzero amplitude. At equality $p=K_{D-1}$ a shorter ladder is possible, so the strict inequality is necessary.

## Two exact readings

The stationary Hamiltonian splits into the vacuum, the pairs $|1,i-1\rangle,|0,i\rangle$ for $`1\le i<D`$, and the full state. Write $l_i,h_i$ for the least and greatest energies in sector $i$ including both singletons. Set $y_i=T(h_i-l_i)$ for the pairs, $g_j=l_{j+1}-h_j$ for $`0\le j<D`$. Denote the upper energy probability in the occupied basis vector of pair $i$ by $a_i$.

All pairs mix since all links are used. Thus the neutral projector $P$ sees the width of every pair and $G$ sees every neighboring gap, since each link of $G$ is a single nonzero rank-one matrix between the corresponding sectors and every overlap is nonzero. The [port line condition](Contact.md) gives $Tg_j\ge(m-1)\max_i y_i$. Direct evaluation in the pairs gives

```math
 \begin{aligned}
 p&=\sum_{i=1}^{D-1} b_{i-1}4a_i(1-a_i)\sin^2(y_i/2),\\
 \mu T&=\sum_{j=0}^{D-1} b_j T g_j+
 (1+r)\sum_{i=1}^{D-1} b_{i-1} y_i a_i .
 \end{aligned}
```

At $p=K_D$ all $a_i=1/2$ and every $y_i$ is an odd positive multiple of $\pi$. Thus $\mu T\ge\pi[(m-1)+(1+r)K_D/2]$. Equality fixes all $y_i=\pi$ and $Tg_j=(m-1)\pi$. Rephase each successive hidden level to remove the phase of its pair. What remains is exactly [the table in Repeat](Repeat.md), up to the vacuum energy. The converse holds even under global work control by the interval ordering there. Away from the price minimum, larger odd widths or larger gaps need not change the first reading.

## Quantitative stability

Suppose $p>K_{D-1}$. Put $\delta=K_D-p$. For each pair define

$$
 u_i=\sqrt{\delta/b_{i-1}},\qquad
 L_i=\pi-2\arcsin u_i,\qquad d_i=(1-u_i)/2 .
$$

These have $u_i<1$ since $K_D-K_{D-1}=b_{D-2}/S_{D-1}$. Each link loses at most the entire deficit. Consequently $|2a_i-1|\le u_i$ and $y_i\ge L_i$. Define the nonnegative budget

$$
 E=\mu T-(m-1)\max_i L_i-(1+r)\sum_{i=1}^{D-1} b_{i-1}L_i d_i .
$$

Every term in the energy formula exceeds its own lower bound. Charging the whole slack to one term at a time yields

```math
 \begin{aligned}
 |Tg_j-(m-1)\pi|&\le (m-1)(\pi-\max L)+E/b_j=:C_j,\\
 |y_i-\pi|&\le \pi-L_i+E/[(1+r)b_{i-1}d_i]=:V_i .
 \end{aligned}
```

For the width inequality use $y_i a_i-L_i d_i\ge d_i(y_i-L_i)$. After setting vacuum energy to zero and fixing phases, the operator norm obeys

```math
 \boxed{\|TH-TH_*\|\le \sum_j C_j+\sum_i V_i+
 \pi\max_i\sqrt{(1-\sqrt{1-u_i^2})/2}.}
```

Indeed, each sector minimum accumulates only preceding widths and gaps. In the sector itself write the difference of scaled upper projectors as $`(y_i-\pi)\Pi_i+\pi(\Pi_i-\Pi_i^*)`$. The squared overlap with the balanced vector is $(1+2\sqrt{a_i(1-a_i)})/2$. The projector distance is the square root of one minus that overlap. Summing the spectral errors and taking the worst rotation gives the stated bound.

For interval data use a valid lower confidence limit for $p$ above threshold and an upper limit for $\mu T$, holding jointly, with known $r$. The bound can be large for rare levels. It is continuous at the optimum for fixed $D,r,m$. It does not control violations of stationarity, a wrong size prior, a misreported time, finite sampling of work cycles or initial correlations across the cut. [Selection.lean](Selection.lean) verifies scalar steps including strict growth and saturation. The spectral arguments remain on paper.
