# How much of a clock reading can belong to the relation?

**Daniel John Murray · Bounded Observer · R392 · Written argument and synthetic checks**

[Calculation](clocktest.py) · [Log](clocktest.txt) · [Three schedules](../Draft-R391/Rigidity.md) · [Autonomous reader](../Draft-R390/Inside.md)

Imagine that the object and its reader each keep a perfectly uninformative time record when examined alone. Together they can resolve a half turn without a single error. Can that result be achieved just by correlating two ordinary uncertain clocks? The answer depends on how many energy levels the reader can connect.

We give a finite bound, an exact optimization over scalar populations, and the limiting tradeoff as the apparatus grows. A small model makes the effect observable using just two signs. It also illustrates a danger for the programme. The physical qubit inferred from the records can live **across the object and the reader**. The same records need not identify a qubit on the object alone.

## 1. A relative turn

A qubit $S$ has excitation operator $n=|1\rangle\langle1|$. Let $R$ include the reference, all retained hardware and records accessible at the final reading. There is an additive conserved quantity

$$Q=n\otimes I+I\otimes Q_R.$$

For energy in units of a resonant gap this is the **bare** excitation energy. Any degeneracy is allowed. Let $N$ be the largest number of distinct levels of $Q_R$ in an unbroken chain $a,a+1,\ldots,a+N-1$. A bound on spectral width $W$ gives $N\le 1+\lfloor W\rfloor$. Increasing degeneracy need not extend a chain.

At a specified cut give the joint system any density operator $\rho$. Choose a fair independent bit $b$ and apply $D_b=e^{-i\pi b n}$ to $S$ only. The last signed score is measured by a fixed Hermitian contraction $M$ commuting with $Q$. For example record an earlier sign $s$ in a zero-charge bit and multiply it by a final sign $y$. Include the earlier bit in $R$ and the multiplication in $M$. There must be no side channel from $b$ to the apparatus. Put

```math
V=\tfrac12\mathrm{Tr}\, M(\rho-D_1\rho D_1^\dagger),\qquad
\Pr[sy=(-1)^b]=(1+V)/2
```

for this two-sign implementation. Relabel if necessary to make $V\ge0$. A half turn changes the sign of the off-diagonal qubit blocks, so the statistic ignores any fixed bias.

A relative turn is essential. Waiting under $Q$ alone can never change the expectation of $M$ in **any** state. The challenge needs a relative phase operation or a real detuning, such as a drift $\nu n$ in addition to $Q$. These terms preserve $Q$. In general the reading interaction need not commute with $\nu n$. We do not assume conservation of the detuning term by itself.

## 2. The resource statement

Write $`\mathcal N(\rho)=(\|\rho^{T_S}\|_1-1)/2`$ for the negativity, the total absolute weight of negative eigenvalues after partial transpose. A separable state is positive under partial transpose, abbreviated PPT. For $N\ge2$ put $C_N=\cos(\pi/(N+1))$.

* **Every PPT state gives $V\le C_N$**, with equality possible using a separable state, even one commuting with $Q$. This includes arbitrary classical correlations and hidden degeneracies. For $N=1$, $V=0$ for every state.
* In general $V\le C_N+(C_N+1/(4C_N))\mathcal N(\rho)$. At $N=2$ the least possible negativity is exactly $\max(0,V-1/2)$. Perfect contrast costs $1/2$ in that case.
* Let $E_N(v)$ be the least negativity compatible with contrast at least $v$ under these assumptions, allowing any chain structure up to length $N$. For each fixed $\lambda\ge0$ we obtain

```math
\boxed{\displaystyle
\lim_{N\to\infty} N^2 E_N(1-\lambda^2/N^2)
=\max\{0,\pi^2-\sqrt2\,\pi\lambda\}.}
\tag{1}
```

In particular, at perfect contrast the least negativity decreases as $\pi^2/N^2$. This is a statement about a mixed-state entanglement measure at the specified cut. It gives neither an energy dissipated per measurement nor a price for preparing the apparatus. It takes the split into $S,R$ and the conserved quantity as inputs.

## 3. Exact reduction to one path

Discard coherences between different total charges by averaging simultaneous phase rotations. This preserves $V$ and cannot increase the negativity by convexity and local unitary invariance. A finite spectrum allows a long-time average even when charge differences are incommensurate.

On one reference chain number the levels $0,\ldots,N-1$ after subtracting an offset. Pad shorter chains with zeros. Let $a_j,b_j$ be the probabilities in $|0,j\rangle,|1,j\rangle$ summed within degeneracies. In a fixed total charge block the coherence between $|0,j\rangle$ and $|1,j-1\rangle$ has trace norm $c_j$ for $`1\le j<N`$. Each contribution to $V$ is at most $2c_j$, by the operator norm bound on $M$. Positivity gives $c_j\le\sqrt{a_j b_{j-1}}$. To see this, use the singular vectors of the coherence on each side. Each matched amplitude is bounded by the geometric mean of the two corresponding diagonal entries, then apply Cauchy–Schwarz.

Under partial transpose this coherence connects $|0,j-1\rangle$ with $|1,j\rangle$. Its block contributes at least

```math
f(a_{j-1},b_j,c_j)=
\tfrac12\left[\sqrt{(a_{j-1}-b_j)^2+4c_j^2}-a_{j-1}-b_j\right]_+
\tag{2}
```

to the negativity. Indeed align the two degeneracy bases by a singular value decomposition of the off-diagonal block, pad both to equal size and trace out the degeneracy index. The resulting two-by-two matrix has those diagonal traces and off-diagonal entry $c_j$. Tracing out cannot increase the trace norm of a Hermitian matrix, and preserves its trace. Different $j$ give disjoint partial-transpose blocks.

Sum $a,b,c$ across all chains at corresponding indices. Positivity survives by Cauchy–Schwarz. The lower bound (2) survives by convexity and positive homogeneity, or the triangle inequality for the two-dimensional Euclidean norm. The original problem therefore reduces to

```math
\begin{aligned}
E_N(v)=\min\ &\sum_{j=1}^{N-1} f(a_{j-1},b_j,c_j)\\
\text{subject to }&
a,b,c\ge0,\quad \sum_j(a_j+b_j)=1,\quad
c_j^2\le a_j b_{j-1},\quad 2\sum_{j=1}^{N-1}c_j\ge v .
\end{aligned}
\tag{3}
```

This reduction is exact. One nondegenerate path realizes every feasible point by using those diagonal entries and the real coherences $c_j$ only in their indicated blocks. The terminal sign swaps the two levels in each such block. At the two unmatched endpoints any fixed sign is allowed. Its contrast is exactly $2\sum c_j$. If needed a classical fair first sign can be attached by conjugating this state by $D_1$ for negative sign and recording that sign. The average negativity including the flag is unchanged. This construction permits arbitrary initial joint states.

## 4. A finite lower bound and its sharp case

Let $n_j=f(a_{j-1},b_j,c_j)$ and $p_j=a_j+b_j$. Adding $n_j I$ to the partial-transpose block makes it positive. Hence

$$
c_j^2\le(a_{j-1}+n_j)(b_j+n_j).
$$

Put $u_j=\sin((j+1)\pi/(N+1))$ and $r_j=u_{j-1}/u_j$. Apply the arithmetic-geometric mean inequality to the last bound and the original positivity bound, favouring the index $j$ by the factor $r_j$ in both. Addition gives

$$
4c_j\le r_j p_j+p_{j-1}/r_j+(r_j+1/r_j)n_j.
$$

Sum and use $u_{j-1}+u_{j+1}=2 C_N u_j$, including the zero endpoints $u_{-1}=u_N=0$. All ratios lie between $1/(2C_N)$ and $2C_N$ by the same recurrence. This proves the stated finite bound.

A product of $|+\rangle$ and the normalized reference amplitudes proportional to $u_j$ gives $V=C_N$. Averaging simultaneous rotations makes the state stationary and keeps it separable. At $N=2$, mix this twirled state with the single-excitation Bell state $(|0,1\rangle+|1,0\rangle)/\sqrt2$. They use the same optimal terminal sign. Convexity and the lower bound coincide, giving the exact tradeoff. Lower contrasts are possible by reducing the measured contrast. In particular the separable ceiling is $1/2$ for two levels.

## 5. Why the limiting constant is fixed

### Construction

Take $h=\pi/N$, $0\le\delta\le1/2$ and set

```math
x_j=\frac{\sin((j+\delta)h)}{\sqrt N}\quad(0\le j<N),
\qquad
y_j=\frac{\sin((j-\delta)h)}{\sqrt N}\quad(1\le j\le N).
```

Use $a_j=x_j^2$, $b_{j-1}=y_j^2$, $c_j=x_jy_j$ on the indicated domains of (3). Each squared sine sum is one half by summing the doubled angles. The contrast deficit is

$$
D=1-2\sum_j c_j=2(1-1/N)\sin^2(\delta h).
$$

The difference $c_j-\sqrt{a_{j-1}b_j}$ is the same at every link,
$[\sin^2((1-\delta)h)-\sin^2(\delta h)]/N$.
This follows by multiplying the sines. Reducing the coherence to the geometric mean makes the partial-transpose block positive. The operator norm of that change is just the difference. Hence

$$
\sum_j n_j\le (1-1/N)[\sin^2((1-\delta)h)-\sin^2(\delta h)].
$$

Choosing $`\delta=\min\{1/2,\lambda/(\sqrt2\pi)\}`$ gives $D\le\lambda^2/N^2$ and the upper half of (1).

### Lower bound

For any feasible arrays write $x_j=\sqrt{a_j}$ and $y_j=\sqrt{b_{j-1}}$ with the same index ranges. For $`1\le j<N`$ put $w_j=x_j^2+y_j^2$. With $D=1-2\sum c_j$ we have

$$
D=x_0^2+y_N^2+\sum_{j=1}^{N-1}(w_j-2c_j)
\ \ge\ x_0^2+y_N^2+\sum_{j=1}^{N-1}(x_j-y_j)^2 .
$$

Take any real $s_0,\ldots,s_N$ in $[-1,1]$ and $u>0$. The norm in (2) is at least its projection onto the unit vector with components $-s_j,\sqrt{1-s_j^2}$. Therefore

$$
n_j\ge c_j\sqrt{1-s_j^2}
-\tfrac12[(1+s_j)a_{j-1}+(1-s_j)b_j].
$$

Sum and replace $c_j$ by $w_j/2$ at cost at most $(w_j-2c_j)/2$ per term. For interior weights the imbalance term is
$(y_j^2-x_j^2)(s_{j-1}+s_{j+1})/4$.
Its absolute value is bounded by
$u(x_j-y_j)^2/2+w_j(s_{j-1}+s_{j+1})^2/(16u)$
using $(x_j+y_j)^2\le2w_j$. Including the harmless extra nonpositive endpoint penalties for the missing $s_0,s_N$ terms gives

$$
\sum_j n_j\ge \sum_{j=1}^{N-1} w_j L_j
-\tfrac12(1+u+\max_j|s_j|)D,
$$

$$
 L_j=\frac{\sqrt{1-s_j^2}-1}{2}
+\frac{s_{j-1}-s_{j+1}}4-\frac{(s_{j-1}+s_{j+1})^2}{16u}.
\tag{4}
$$

This is already a family of finite bounds. For an asymptotically sharp one fix $`0<k<1`$, let $u=k/(1-k)$, $B=N^{3/5}/2$ and $r=\pi/(N+2B)$. Choose

$$
s_j=2kr\cot((j+B)r).
$$

For sufficiently large $N$ these have absolute value $O(B^{-1})$. The first three derivatives of this expression as a function of the index have orders $O(B^{-2}), O(B^{-3}), O(B^{-4})$ uniformly. This follows by differentiating and bounding the distance to either pole below by $Br$ in angle. Write $z=(j+B)r$. Taylor expansion of (4) gives, uniformly in the interior,

$$
L_j=kr^2+(k-k^2-k^2/u)r^2\cot^2 z+O(B^{-4})
=kr^2+o(N^{-2}).
$$

Indeed the first term in (4) is $-s_j^2/4+O(B^{-4})$, the second is $kr^2\csc^2 z+O(B^{-4})$, and the squared sum in the last term equals $4s_j^2+O(B^{-4})$. Since $\sum w_j\ge1-D$ and $D\le\lambda^2/N^2$, the lower limit of $N^2 E_N$ at the specified contrasts is at least

$$
 k\pi^2-\frac{\lambda^2}{2(1-k)} .
$$

For $0<\lambda<\pi/\sqrt2$ take $k=1-\lambda/(\sqrt2\pi)$. For zero take the supremum as $k$ increases to one. Above the threshold nonnegativity suffices. This proves (1).

## 6. An observer inside the experiment

Take $S$ and $R$ to be two resonant qubits. Restrict to total excitation one with ordered basis $|0,1\rangle,|1,0\rangle$. Prepare the uniform mixture on that subspace. This calibration state is **separable**. Read the exchange sign on that subspace by its two projectors. Both outcomes are fair and the unread state is unchanged. Conditional on the first sign the state is a Bell state. Neither reduced qubit carries its phase. The last reading of the same sign after a relative half turn reverses the first with certainty. Without the turn it repeats with certainty. The first stored sign must be counted in $R$ at the cut. Ignoring it would wrongly suggest the intermediate state was separable.

The three Pauli signs on this sector, extended diagonally by signs on unused states, all commute with $Q$. Their ordinary Lüders updates and any relative phase waits implement the full history table of one qubit by isometric conjugation. Axis names can be permuted to identify the relative rotation axis with the $Y$ in [R391](../Draft-R391/Rigidity.md). No amount of such data alone establishes that the inferred qubit resides entirely on the first physical carrier. This fully relational realization has a different interface from three commuting fake probes. Its logical signs genuinely fail to commute.

For this model the marginal state on $S,R$ averaged over retained sign histories returns to the initial mixture after every question. Fresh memories are still required. The spent record may remain correlated with the system. The argument neither resets the classical record for free nor supplies a source of fresh low-entropy memory.

## 7. Finite clock and a prospective decision

In the ideal protocol the relative turn can come from **one of two unknown constant drifts**, $\nu n$ with $\nu=0$ or $\pi$, chosen independently with equal prior probabilities on each trial. Put the two readings at times 1 and 2. The calibration state commutes with $n$ before the first reading, so the drift then carries no information about the chosen case. The ideal state just after the first reading is independent of the choice, and the next unit interval implements the desired relative phase. These conditions must hold in any rival to which the contrast bound is applied. An earlier dependence of the first reading on the choice is a loophole.

Use the [R390 autonomous construction](../Draft-R390/Inside.md) with the same clock and memory in both cases. The bare term $Q$ commutes with each gate, with the drift and with the dressed clock generator. Thus $Q$ is conserved exactly and can be factored out of the error analysis. The entire device also has a single constant total Hamiltonian per drift choice. Relative timing is supplied by its prepared packet. Use two blank bits, two controlled sign-copy gates, final inspections between $F=3$ and $L=4$, dimension $d=16384$ for the clock and at most three rounding-program labels. The source width bound is $\pi$ and the timing margin is one. The [analytic calculation](clocktest.txt) substitutes these numbers into R390 equation (5) and gives total variation error below $0.019$ for the whole inspected sign history. This guarantee permits repeated final inspections. It is an upper-bound construction with no locality guarantee. The dimension and initialized state of the clock are additional resources. Its generator is distinct from the conserved bare charge. Charge-neutral hardware adds degeneracy to $Q_R$ and no extra step in $N$.

For a comparison, require the same uniform error allowance relative to each rival's ideal protocol. If its ideal state at the cut is PPT, $N\le2$ and the ideal terminal sign respects the conserved charge, its observed success probability is at most $0.769$. The encoded model above gives at least $0.981$. In 64 independent freshly prepared trials classify as high contrast at **59 or more** correct signs. The two binomial error bounds are respectively below 0.126% and 0.138%. [Exact sums](clocktest.py) · [Output](clocktest.txt).

This tests a restricted device class. It applies to the ideal interface within the stated implementation allowance. It does not reconstruct an exact state inside a continuously running clock. Changing the charge allocation, introducing an uncounted resonant reference, letting the drift enter elsewhere, or enlarging the implementation error can change the conclusion. Calibration of clocks, independence of the challenge and preparation of the apparatus remain physical inputs.

## Checks and related work

The [script](clocktest.py) checks the scalar reduction on explicit states, the limiting upper and lower estimates at finite sizes, the two-qubit history equivalence, the R390 error expression and binomial tails. It uses matrices for small devices and analytic formulas for the large reference chains and the timing bound. No laboratory data, machine proof of the asymptotic argument or independent review are claimed.

The sine spectrum and the cosine bound in the independent measurement-battery problem are established in [Navascués and Popescu, equations 33–34](https://arxiv.org/pdf/1211.2101#page=16). See also [Dowling and collaborators on internal phase references](https://arxiv.org/abs/quant-ph/0606128), [Vidal and Werner on negativity](https://arxiv.org/abs/quant-ph/0102117) and [Ozawa on measurement and conservation](https://arxiv.org/abs/quant-ph/0112154). The question studied here allows correlations at the intermediate cut and asks how much partial-transpose negativity a given contrast forces as the reference grows. No priority claim is made.
