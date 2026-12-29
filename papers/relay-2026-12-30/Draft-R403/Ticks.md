# How much memory does a clock need between readings?

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Written theorem**

[Joint histories](History.md) · [Network construction](Loops.md) · [Numerical checks](ticks.py) · [Results](ticks.txt)

A machine given the elapsed time can sample the next readings directly. What if its only way to know that time is to change its own state while nobody is looking?

For one two-station example the exact classical memory requirement is **four times the period in hidden steps**. Two qubits realize the same observed process for every step size. The distinction survives a finite error allowance in a short experiment. It depends on which information reaches the machine between questions.

## 1. The experiment and the resource being counted

Use the two-group case of [History](History.md) with $C(t)=\cos^2 t$ and $T=\pi/2$. Write the four possible pairs of signs in cyclic order as $0,1,2,3$, corresponding to $++,-+,--,+-$. Neighbors differ in one sign. Opposite vertices differ in both. Let $A$ be the stochastic matrix that chooses either neighbor with equal probability.

After the first complete reading, wait for $n$ hidden steps of duration $\Delta>0$ before the next one. Equation (1) of History gives the target transition matrix
$$
 G_n=\cos^2(n\Delta)I+\sin^2(n\Delta)A. \tag{1}
$$
Indeed the product moment of the changes is $\cos^4 t-\sin^4 t=\cos(2t)$. Both signs changing on the same interval has probability zero. A repeat has probability $\cos^2 t$. The conditional law holds after any earlier sequence of complete readings. Assume every initial word has positive probability, as in the maximally mixed two-qubit example.

One quantum realization uses the two signs $Z_1,Z_2$ and the time-independent Hamiltonian
$$
 H=(X_1+Z_1 X_2)/\sqrt2
$$
with Pauli operators. The two summands before normalization anticommute, so $H^2=I$. In the joint sign basis $e^{-itH}=I\cos t-iH\sin t$ gives exactly (1) by squaring entry magnitudes. Each joint reading prepares the corresponding basis state. The Hilbert space dimension is four. Four is also necessary for a fixed immediately repeatable joint read with all words possible. The post-read states for distinct words are perfectly distinguishable and have orthogonal supports. Indeed the effect for one word acts as the identity on its own post-read support and zero on the others, by positivity of the effect and of its complement. This compares persistent state counts with Hilbert space dimension. It does not compare costs of implementing transition amplitudes, readout, thermal supplies or laboratory controls.

**Classical comparison.** Give the apparatus $K$ persistent states, a fixed row-stochastic matrix $P$ for each unread step, and a fixed instrument at a read. It can report a random answer and change its state in any way based on its state and answer. Write $B$ for its $K$ by four matrix of reporting probabilities, and $\alpha_x$ for the hidden distribution just after the first report $x$. Its next-report probabilities must satisfy
$$
 \alpha_x P^n B=G_n(x,\cdot). \tag{2}
$$
The elapsed count $n$ is absent from the instrument. The step and read instructions are distinct. The apparatus has no side channel carrying earlier answers, future settings, the step count or the state of the controller. Count any persistent detector memory inside $K$. Fresh independent randomness is free. The tester may choose future waits using the recorded past. For (2), conditional on $x$, the chosen gap must be independent of the hidden state and its subsequent random steps. In particular no schedule is encoded in the preparation. Both models assume a timing grid with a fixed physical update and an instruction to read. The origin of the grid is a further question.

## 2. Exact cost in discrete steps

**Theorem.** If $\Delta/\pi=p/q$ in lowest terms, the smallest $K$ reproducing every complete-reading history is $4q$. For irrational $\Delta/\pi$, no finite $K$ suffices. For $m$ stations in two nonempty synchronized groups with this same two-group law and all initial words possible, the rational minimum is $2^m q$.

For the upper bound store the last word $x$ and one residue $j$ modulo $q$. An unread step advances $j$ by one. A read samples $G_j(x,\cdot)$, reports $y$ and sets the new state to $(y,0)$. Initializing with residue zero and the desired initial word distribution gives the first read at launch. Conditional on each previous outcome this reproduces the required transition for the actual gap. Multiplying those conditional probabilities proves agreement for all adaptive histories. At $q=1$ the four distinct immediately repeatable answers require four disjoint supports, giving the matching lower bound.

### A persistent oscillation uses a whole class of states

Take $q\ge2$ or an irrational ratio. Put $\zeta=e^{2i\Delta}$. For each directed neighbor transition $x\to y$, the coefficient
$$
 \lim_{M\to\infty}\frac1M\sum_{n=0}^{M-1}
 \zeta^{-n}G_n(x,y)
$$
is nonzero. It is $-1/8$ for $\zeta\ne\bar\zeta$ and $-1/4$ for $\zeta=-1$, by summing geometric series.

A finite Markov chain eventually enters a closed communicating class with probability one. Indeed from any state outside such classes there is a path to one. Finiteness gives a common positive lower bound on reaching a class within a fixed block of steps. The transient probability therefore falls geometrically in the number of blocks.

Within a closed class, write $R$ for its stochastic matrix and $b$ for the reporting column of $y$ there. If $\zeta$ is absent from the eigenvalues of $R$, the average of $(R/\zeta)^n b$ tends to zero by the geometric sum and boundedness of $R^n$. If the class never emits $y$ the same conclusion holds. Conditioning on the first class, entry state and entry step preserves this conclusion when it holds for every reachable class. One can first truncate entry times and then bound the discarded tail by its probability. Thus some class reachable from $x$ emits $y$ and has eigenvalue $\zeta$.

On a class with $Rv=\zeta v$, choose a component of $v$ of maximal modulus. Equality in the complex triangle inequality forces every positive-probability successor to have that same modulus and value $\zeta$ times the current value. Irreducibility propagates the rule throughout the class. Any directed cycle of length $l$ forces $\zeta^l=1$. The irrational case is impossible. In the rational case even a simple cycle has length at least $q$, so each such class uses at least $q$ states.

### Counting the classes

A class reachable from $x$ cannot emit the opposite word. A positive-probability path to such an emission would contradict (1). Also the class must be able to emit $x$. Once entered, it can still be occupied at a later multiple of $q$, when the answer is $x$ with certainty.

Consequently a class reachable from several initial words must be able to emit each of them, and no two of them can be opposite. It is shared by at most two adjacent words. If shared by $x,y$, the only answers allowed from both are $x,y$ themselves. Thus it can witness at most the two directed transitions $x\to y$ and $y\to x$. A class reached from a single initial word can witness at most its two outgoing neighbor transitions.

Eight directed neighbor transitions require at least four such classes. The resulting lower bound $4q$ counts positive classical states. In the $m$-station case, within-group relative signs are conserved. The $2^m$ possible answers separate into $2^{m-2}$ disjoint squares under group flips. Classes reached from different squares cannot be shared because the allowed output sets are disjoint. Sum the bound over squares and use the same residue construction on the full words.

For even $q$ there is also a minimum-size implementation with shared classes. Make one $q$-cycle for each edge joining $x$ to $y$. At phase $j$ report $x$ with probability $\cos^2(j\Delta)$ and $y$ otherwise. Put the starting phase for $x$ at zero and for $y$ at $q/2$. Since $p$ is odd, that shift exchanges sine and cosine squares. After every report choose either incident cycle with equal probability and set the starting phase for that endpoint. Thus even the smallest exact classical memory need not have a unique arrangement.

### A rational quantum step with no finite exact classical simulator

Choose $\cos\Delta=1/3$ with $0<\Delta<\pi$. The entire quantum update then has rational real and imaginary parts,
$$
 U=\frac{I-2i(X_1+Z_1 X_2)}{3}.
$$
If $\Delta/\pi$ were rational there would be an integer $k>0$ with $2\cos(k\Delta)=2$. But $2\cos(k\Delta)$ is a monic polynomial with integer coefficients in $2\cos\Delta$ for $k\ge1$, by the recurrence $S_0=2$, $S_1=z$, $S_{k+1}=zS_k-S_{k-1}$. The rational root $2/3$ of $S_k(z)-2$ would have to be an integer. Thus the obstruction for irrational step ratios already occurs for this simple rational matrix.

One can compute the probabilities using integers alone. Starting at $(a_0,b_0)=(1,0)$, set $(a_{n+1},b_{n+1})=(a_n-4b_n,b_n+2a_n)$. Then $3^n U^n=a_n I-i b_n(X_1+Z_1 X_2)$ and $a_n^2+2b_n^2=9^n$. The repeat probability is $a_n^2/9^n$. The classical arithmetic in this formula uses integers of growing length. The four-dimensional quantum comparison assumes exact coherent updates across arbitrary waits. A finite experiment cannot certify that assumption indefinitely.

**Finite exact version.** For the two-sign experiment a $K$-state machine matching all entries at gaps $0$ through $K+1$ would match forever. Its entries obey the recurrence from the characteristic polynomial of $P$ by Cayley–Hamilton. The target entries are combinations of powers of $1,\zeta,\bar\zeta$. Both recurrences have root $1$ because $P$ is stochastic. Their least common multiple has degree at most $K+2$, so that many consecutive initial zeros of each difference force all later zeros. Thus for rational step ratio testing through gap $4q$ suffices to exclude every $K\le4q-1$. For the rational matrix above, testing through gap $K+1$ excludes any specified bound $K$. This argument concerns exact probabilities.

## 3. Three waits with a finite error margin

Set $q=2$. Use gaps $0,1,2$ or, if consecutive reads at zero wait are unavailable, $2,3,4$. The targets in order are $I,A,I$. For every conditional row require total variation error at most $\epsilon$. Total variation here is the maximum absolute probability difference over all subsets of the four answers.

**Claim.** With $K\le7$ at least one of the twelve rows must have error at least

```math
 \epsilon_*=\frac{1-1/\sqrt2}{4}=0.0732233\ldots . \tag{3}
```

This is a guaranteed obstruction. We do not claim the optimal error for seven states.

### Two ways of grouping the rows

Let $V$ have rows $\alpha_x$ for gaps starting at zero, or $\alpha_x P^2$ for gaps starting at two. Stack the candidate tables and compare with the target,

```math
 \begin{pmatrix}V\\VP\end{pmatrix}
 \begin{pmatrix}B&PB\end{pmatrix}
 \quad\hbox{and}\quad
 \begin{pmatrix}I&A\\A&I\end{pmatrix}. \tag{4}
```

Each row of the left matrix is a probability mixture over the same $K$ pairs of decoder distributions. The two halves of a row describe two different waits. The ordinary rank of the right matrix is six, from the ranks of $I+A$ and $I-A$. Nonnegativity supplies a stronger restriction.

One group of four target rows allows only even labels in the first decoder and odd labels in the second. These are the top rows for words $0,2$ and bottom rows for words $1,3$. The other four have the opposite convention. Fix a group. For every hidden state let $X$ be the difference between its first decoder's probabilities of the two allowed labels, in increasing order. Define $Y$ similarly for the second decoder. Let $d_0,d_1$ be the two probabilities of disallowed parity. These definitions extend linearly to mixtures. The four target rows project to the corners $(1,0),(-1,0),(0,1),(0,-1)$.

Assign a hidden state to this group if $d_0+d_1<1$. Under exchange of the groups the sum becomes $2-d_0-d_1$, so no state belongs to both.

### A required region inside each group

Take any coefficients $a,b$ with $\max(|a|,|b|)=1$. Choose the target corner maximizing $aX+bY$. For the actual row approximating that corner,
$$
 aX+bY-d_0-d_1\ \ge\ 1-4\epsilon . \tag{5}
$$
For example, at $(1,0)$ the first decoder has at least $1-\epsilon$ on its designated label, hence $X\ge1-2\epsilon+d_0$. In the second decoder the smaller allowed probability is at least $1/2-\epsilon$ and the two sum to $1-d_1$. Thus $|Y|\le2\epsilon-d_1$. This proves (5). The other corners exchange the coordinates or their signs.

Any unassigned state contributes at most $2-2(d_0+d_1)\le0$ to the left side of (5), because $|X|\le1-d_0$ and $|Y|\le1-d_1$. For $\epsilon<1/4$ some assigned state must therefore achieve $aX+bY\ge1-4\epsilon$. This holds in every direction. The convex hull of each group's assigned points contains the diamond
$$
 |X|+|Y|\le r,\qquad r=1-4\epsilon .
$$
Indeed the maximum of $aX+bY$ on this diamond is $r$ under the chosen normalization. If any point of the diamond lay outside the hull, separation by a line would contradict the directional bound.

At most seven states give one group with at most three assigned points. Any triangle in the square $[-1,1]^2$ has area at most two. Its doubled signed area is affine in each vertex separately, so a maximum absolute value is attained with the vertices at corners of the square. Any parallelogram in a triangle has at most half the triangle's area, as proved below. The diamond has area $2r^2$, forcing $2r^2\le1$ and proving (3).

**Area detail.** Map a nondegenerate triangle affinely to the standard simplex in three barycentric coordinates. Use its first two coordinates for ordinary area, so the triangle's area is $1/2$. Write the parallelogram vertices as $z\pm u\pm v$ with independent signs. Nonnegativity gives $z_i\ge |u_i|+|v_i|$. Put $U=\sum_i|u_i|$, $V=\sum_i|v_i|$, so $U+V\le1$. The coordinates of $u$ sum to zero, so $u$ is $U/2$ times a convex combination of vectors $e_i-e_j$ by distributing its positive mass against its negative mass. Likewise for $v$. If either is zero the result is immediate. In the first two coordinates the six possible differences are the two coordinate unit vectors and $(1,-1)$ together with their negatives. Every pair has determinant of absolute value at most one. By bilinearity the parallelogram has area $4|\det(u,v)|\le UV\le1/4$, as required.

### One possible trial design

Use 3,200 independent samples for each initial word and gap, for 38,400 conditional transitions in total. Keep the preparation, conditional distribution of hidden states given the first word and readout instrument fixed. For example, use independent launches and an independent gap choice, collecting each cell until full. Count the cost of any extra launches separately. Accept the target comparison if all twelve empirical rows are within $0.04$ total variation of the target.

* If (1) holds exactly, the probability of missing the target is at most $12\cdot14\exp(-2\cdot3200\cdot0.04^2)<0.0061$. For each of the fourteen nontrivial subsets use a one-sided tail. The complementary subset covers the other direction.
* For any fixed seven-state or smaller model, some row and subset exceed their target by at least $`\epsilon_*`$. The probability of passing is at most $`\exp(-2\cdot3200\cdot(\epsilon_*-0.04)^2)<0.00086`$.

For each subset the bounds follow by the exponential Markov inequality. A centered binary indicator has log moment generating function with zero value and slope at zero and second derivative at most $1/4$, since that derivative is the variance under exponential reweighting. Summing over independent trials and optimizing gives $\exp(-2N\eta^2)$ for a specified one-sided deviation $\eta$ of a sample mean from $N$ trials. The design assumes the stated independence and common apparatus across cells. The numerical levels describe these ideal alternatives only.

## 4. Continuous classical time with a rate cap

Now let the hidden state move under a fixed finite continuous-time Markov generator $Q$ with exit rates at most $\lambda>0$. Waiting is independent of this motion conditional on the previous report. No observation of intervening jumps is supplied to the instrument. The matrix $R=I+Q/\lambda$ is stochastic. Expanding the exponential gives
$$
 e^{Qt}=\sum_{k\ge0}e^{-\lambda t}\frac{(\lambda t)^k}{k!}R^k .
$$
For each initial word the repeat probability is a Poisson average of a fixed sequence $a_k\in[0,1]$, obtained by applying (2) with $P=R$ and reading the repeat column. Immediate repeatability requires $a_0=1$. Conversely any such sequence constant beyond a finite index is implemented by a rate-$`\lambda`$ counter stopped at that index. Store the previous word. At count $k$ repeat with probability $a_k$, otherwise flip one group uniformly, then restart the counter with the new word. On a bounded time interval the Poisson tail is uniformly small for large cutoffs. Truncation therefore approximates the curve from any sequence in $[0,1]$ with $a_0=1$. Conversely, from any convergent family of such curves take a subsequence on which every coefficient converges by successive extraction and diagonal selection. The same tail bound gives its limiting Poisson series. This characterizes the uniform closure of the possible repeat curves when no state bound is imposed.

At $T$ the ideal repeat probability is zero and at $2T$ it is one. If both errors are at most $\epsilon$, then
$$
 \epsilon\ \ge\
 \frac{1-\mathrm{TV}(\mathrm{Pois}(\lambda T),\mathrm{Pois}(2\lambda T))}{2}.
$$
Indeed the difference of averages of a function in $[0,1]$ is at most the total variation distance. The bound is strictly positive at every finite rate. Immediate repeatability also gives $\epsilon\ge e^{-\lambda T}$ from the no-jump term at $T$.

### A sharp version for these two waits

Write $g_k,h_k$ for the respective Poisson masses and assume $a_0=1$. The two errors are $F=\sum_k g_k a_k$ and $G=1-\sum_k h_k a_k$. For the counter realization the full row errors equal these repeat errors, since the two one-group flips have equal probabilities. Thus the exact minimum of $\max(F,G)$ over finite apparatuses with arbitrary state count is attained as follows.

* If $g_0+h_0\ge1$, set all $a_k=0$ for $k\ge1$. Then $G\le F=g_0$, which attains the no-jump bound.
* Otherwise choose $j\ge1$ such that
$$
 \sum_{k>j}(g_k+h_k)\le 1-g_0-h_0
 \le\sum_{k\ge j}(g_k+h_k).
$$
Set $a_k=0$ for $`1\le k<j`$, $a_k=1$ for $k>j$, and choose the unique $a_j\in[0,1]$ making $F=G$. This minimizes the positive weighted sum $h_j F+g_j G$, since $h_k/g_k=e^{-\lambda T}2^k$ is increasing. Equality of the two errors therefore proves optimality for their maximum as well.

Both solutions are eventually constant, so both use a finite counter. For example the [calculation](ticks.py) gives these values for the two waits.

| Rate budget $\lambda T$ | Lower bound from total variation | Exact optimum rounded |
|---:|---:|---:|
| 1 | 0.335123 | 0.485874 |
| 4 | 0.203053 | 0.213719 |
| 16 | 0.048828 | 0.049177 |
| 32 | 0.009481 | 0.009588 |

A rate bound can thus constrain a classical rival even when its number of states is unrestricted.

### What happens over many periods?

Every finite continuous-time Markov chain converges in distribution from each initial law. To see this, take the expansion above with a rate strictly larger than all exit rates. On each closed class $R$ now has a positive diagonal. Some common power is strictly positive there by irreducibility and the ability to wait at each state. Its rows share a positive common mass, hence multiplication contracts total variation by a factor strictly below one. The powers converge on each class. Condition on the first class entered as before, and then use the fact that the Poisson count escapes every finite set as $t$ grows.

Thus the largest repeat error over all $t\ge0$ is at least $1/2$, by following the two subsequences of perfect repeats and perfect changes. This lower bound on the supremum is attained with exit rate two. More generally, take a cyclic counter of $L\ge3$ phases advancing at rate $\lambda_L=2/\sin(2\pi/L)$, with $a_k=\cos^2(\pi k/L)$ at phase $k\bmod L$. Summing the Poisson series gives
$$
 f_L(t)=\tfrac12\left(1+e^{-2t\tan(\pi/L)}\cos(2t)\right).
$$
The maximum error in the sense of a supremum is $1/2$ for every $L$, including $L=4$ with rate two. On each fixed finite time interval these same models approach the ideal uniformly as $L$ and the corresponding rates grow. The full conditional record can be sampled by the same reset rule. For a fixed number of reads one can couple each step up to the first discrepancy and sum the conditional error bounds.

## 5. Boundary of the comparison

[R376](../Draft-R376/Read.md) gives an invasive four-state simulator for a damped single sign. [R390](../Draft-R390/Alias.md) shows how changing access to internal ticks can expose hidden timing aliases. Here the undamped two-group law and the forbidden opposite answer control the state count. In particular assigning the wait as an input to a classical sampler removes the period cost. A continuously valued deterministic classical phase that advances at unit speed modulo $\pi$ and restarts at each read also gives the exact law by (1). Such a phase has infinitely many possible internal states.

The comparison isolates assumptions about memory, autonomous motion between reads and access to timing. A closed physical account must also supply the read instructions, the clock mechanism, the random or quantum resources for the readout and the record of the answers. No experimental data enter these bounds.
