# Which marks can survive renewal?

**Daniel John Murray · Bounded Observer R537 · Paper proof and finite circuit**  
[Replay](renew.py) · [Transcript](renew.txt)

A recorder can sometimes keep a bit from two attempts and restore its source exactly. Let another reader save the success count from the very same attempts. Exact restoration can become impossible, even if both readers give back every target state. The count carries no statistical information about the age. What matters is which alternatives the recorder can still bring back together.

## 1. One source, many attempts

Use the three-age family from R536. Let $x_i(r)$ for $i=0,1,2$ be the rows of

```math
 X(r)=\sqrt{1-r}\,I+
 \frac{\sqrt{1+2r}-\sqrt{1-r}}{3}\,\mathbf 1\mathbf 1^\top,
 \qquad -1/2\le r\le1 .
```

These are unit vectors with all off-diagonal inner products $r$. A fixed cyclic permutation advances the age. The squared Fourier amplitudes are $q(r)=((1+2r)/3,(1-r)/3,(1-r)/3)$.

One input is $x_i(s)$, with $s=\pm1/4$. All other accessible registers start in a fixed state independent of $i$. No subsequent access to the age or to the preparation device is allowed. A unitary writes $N$ binary flags with a prescribed law $P(h)$ the same at each age. At the peak, the full flag word $H=h$ is readable in orthogonal sectors. Conditional on it, every success holds $k\ge1$ pure copies of $x_i(2/3)$ in separate registers, jointly a product across all successes. Failure registers can be arbitrary. This covers hidden records, internal controls and purified ancillary states. It presumes a common coherent implementation before any loss of access.

Put $m(h)=\sum_j h_j$, $t=(2/3)^k$, $c=1$ for positive $s$ and $c=-1/2$ for negative $s$, and $\delta=s/c$. Freeze a mark $Z=g(H)$ at the peak. From there until the return test every operation preserves its sectors. The mark could be an inaccessible copy. Everything else may be reclaimed, including the targets. The score is the mean, over the three ages, of the probability that the returned source passes projection onto its original state. A mixed return is allowed.

**Archive and renewal theorem.** The archive is possible exactly when

$$
                     \mathbb E[t^{m(H)}]\ge\delta .
$$

The archive followed by perfect return is possible exactly when, for every occupied mark,

$$
          a_z=\mathbb E[t^{m(H)}\mid Z=z]\ge\delta .
$$

The latter condition allows the data workspace to be returned to blank apart from the mark and its copies. It is an existence criterion over designs. A specific recorder can leave additional obstructions.

For independent flags of success probability $p$ the first condition is $(1-p+pt)^N\ge\delta$. If only the individual rates have to equal $p$, the sharp ceiling becomes $\min(1,(1-\delta)/(1-t^N))$. Indeed $t^m$ lies below the chord through $0,N$ as a function of $m$, and using one common flag for all attempts attains that chord. With $k=3$ the negative source allows $27/38$ for one attempt, $0.416216679$ for each of two independent attempts, and $729/1330$ for two perfectly correlated attempts. Any deterministic mark with at least two occupied values has some occupied sector excluding the all-failure word. In that sector $a_z\le8/27<1/2$. **No such mark can survive exact renewal for this source and target**, however rare the marked event.

## 2. The best possible imperfect return

Suppose the archive is feasible. Write $w_z=\Pr(Z=z)$. Choose $\lambda\in[\delta,1]$ with

$$
 u_z=\min(a_z,\lambda),\qquad \sum_z w_z u_z=\delta .
$$

Continuity gives a solution. The optimum mean return probability is

```math
 \boxed{\displaystyle \sum_z w_z L(u_z)},\qquad
 L(u)=
 \begin{cases}
 1 & u\le\delta,\\[2pt]
 \left(\dfrac{\sqrt{(1+2cu)(1+2s)}
          +2\sqrt{(1-cu)(1-s)}}{3}\right)^2 & u>\delta .
 \end{cases}
```

Thus exact return fails precisely when some $a_z<\delta$. The bound is on the probability of a projector test, without a square root.

**Peak constraint.** For three normalized states let their mean overlap be the average real inner product over the three unordered pairs. It lies in $[-1/2,1]$ by taking the squared norm of their sum and by Cauchy–Schwarz. In word $h$ the pure targets factor out of the joint vector. Their pair overlap is $t^{m(h)}$. The remaining states have arbitrary mean overlap in that interval. Hence within mark $z$ the normalized mean overlap $b_z$ lies in $[-a_z/2,a_z]$. Orthogonal sectors and unitarity give $\sum_z w_z b_z=s$. Frozen marks preserve each $b_z$ through return. Therefore $v_z=b_z/c\le a_z$ and $\sum_z w_z v_z=\delta$. This proves the necessary archive condition.

**Return constraint.** Fix $z$ and let $d_i$ be the three normalized final vectors there, including every hidden system. Write $e_i=(\langle x_i(s)|\otimes I)d_i$ and $`F=\sum_i\|e_i\|^2/3`$. For $F>0$ compare the following unit vectors, with an auxiliary label used only in the proof,

$$
 A=\frac1{\sqrt3}\sum_i |i\rangle d_i,\qquad
 B=\frac1{\sqrt{3F}}\sum_i |i\rangle x_i(s)\otimes e_i .
$$

Their overlap is $\sqrt F$. Project the label onto its uniform vector and the orthogonal complement. For $A$ the first probability is $p=(1+2b_z)/3$. For $B$ it is $q=(1+2s d)/3$, where $d$ is the average real pair overlap of the vectors $e_i/\sqrt F$. Their mean squared norm is one, so $-1/2\le d\le1$ again. Cauchy–Schwarz in the two pieces yields

$$
             F\le (\sqrt{p q}+\sqrt{(1-p)(1-q)})^2 .
$$

For $v_z>\delta$, $p$ lies beyond the allowed interval of $q$ on the side of $q=(1+2s)/3$. This nearest endpoint maximizes the expression, as follows by writing the square roots as cosines and sines in the first quadrant. Otherwise use $F\le1$. This gives $F\le L(v_z)$ even for asymmetric implementations.

**Optimizing across marks.** The second piece of $L$ is concave, being affine in $p$ plus a positive multiple of $\sqrt{p(1-p)}$. It joins the constant piece with derivative zero and decreases thereafter. If $\lambda<1$, a supporting slope at $u_z$ is at least $L'(\lambda)$ when $u_z=a_z<\lambda$. In that case $v_z-u_z\le0$. Otherwise $u_z=\lambda$. Thus in both cases

$$
 L(v_z)-L(u_z)\le L'(\lambda)(v_z-u_z).
$$

The weighted right sides sum to zero. At $\lambda=1$ the constraints force $v_z=a_z$ at every mark. This proves the upper bound.

## 3. Writing in order and returning the source

Here is an attaining construction. At leaf $h$ prescribe a residual qutrit $x_i(r_h)$ with $r_h=c u_{g(h)}/a_{g(h)}$. For any occupied shorter prefix $f$, compute backwards

```math
 r_f=\sum_{b=0,1}\Pr(b\mid f)\,t^b r_{fb}.
```

Omit zero-probability children. All parameters remain in $[-1/2,1]$ and $r_{\varnothing}=s$. At each pulse, controlled by the earlier flags, map the residual and a blank slot to

$$
 \sum_b\sqrt{\Pr(b\mid f)}\ x_i(r_{fb})\otimes |b,b\rangle\otimes Y_{i,b},
 \qquad Y_{i,0}=|0\rangle^{\otimes k},\qquad
 Y_{i,1}=x_i(2/3)^{\otimes k}.
$$

The doubled flag makes either copy separately readable with diagonal statistics. The displayed map on $x_i(r_f)$ and the blank preserves the full three-vector Gram matrix. It therefore extends to a unitary on that finite space, including at rank loss. Each new pulse preserves the earlier flag values and their conditional products. Coherences between different flag words need not be locally preserved.

Copy $g(h)$ reversibly into one or more mark registers. Within each mark run the writing construction backwards, **using the law conditioned on that mark**, with the very same prescribed leaves. Its conditional root is $x_i(c u_z)$. This returns every slot to blank. For $u_z>\delta$ leave this qutrit as the output. Its squared projection is exactly the second piece of $L$. At $u_z=\delta$ the qutrit is already restored. At $u_z<\delta$ use one extra blank qutrit to make

$$
                   x_i(s)\otimes x_i(u_z/\delta).
$$

Again the overlaps agree. That extra qutrit can carry information and must be counted. It is unnecessary in the perfect case. This proves attainability throughout and proves both criteria. For a constant mark, the archive can always be reversed whenever feasible.

## 4. A reader changes the attainable score

Take $N=2$, $k=3$. The flags are independent given the age. Each entry optimizes the whole recorder for the indicated surviving mark.

| Source and per-attempt rate | Nothing | Parity | Count | Both flags |
|---|---:|---:|---:|---:|
| $s=1/4$, $p=1/2$ | 1 | 1 | 0.998983595 | 0.998983595 |
| $s=-1/4$, $p=2/5$ | 1 | 0.995592664 | 0.969068833 | 0.969068833 |

For the positive source the odd sector has $a_z=8/27$ and the even sector has $a_z=(1+(8/27)^2)/2$. Both exceed $1/4$. The count two sector on its own fails. Count and full word always give the same optimum here because the conditional quantity depends only on the count.

**Keep the writer fixed.** Use the positive parity construction above. After writing, intervene by copying the count into an additional protected qutrit. The peak before copying is identical. The actual overlaps for counts zero, one and two are now fixed at $729/1586$, $1/4$ and $64/1586$. The sector bound and conditional inverse in sections 2 and 3 give the exact optimum

$$
                 \frac{L(729/1586)+3}{4}=0.995017148\ldots
$$

The reader can leave every target untouched. Keeping its count prevents the two even alternatives from being combined during restoration. A hidden permanent copy of the full word has the same effect here. Simply restoring the local display does not remove such a copy.

## 5. One closed step, including comparison

A list of $D$ gates $G_j$ below means a single fixed unitary

$$
 U=\sum_{j=0}^{D-1}|j+1\bmod D\rangle\langle j|\otimes G_j
$$

with an internal clock starting at zero. A tick may implement a collective gate. The clock position supplies the schedule. No operator is selected by an outside reader mid-run.

For a concrete launch, a sealed qutrit $R$ and the source $S$ begin blank. A fixed gate prepares $`3^{-1/2}\sum_i|i\rangle_R x_i(s)_S`$. Only launch, comparison and unlaunch may access $R$. During each comparison, a controlled projector $P$ flips a test qubit on passage, by $P\otimes X+(I-P)\otimes I$ where $X$ is the bit flip. The peak test at label $i$ projects the slots onto the span of the four allowed doubled-flag words with their corresponding target or blank products. The return test projects $S$ onto $x_i(s)$. The next tick can undo the test. The peak test passes with certainty here and has no influence on the reset. For an imperfect writer, using the tester as an extra channel from $R$ would violate the theorem. Checking the flag law itself requires ensemble statistics.

**Two blocks with reuse.** Use the positive parity circuit. Allocate two reusable slots of dimension $`2^2\,3^3=108`$ each and two separate pairs of parity bits. Launch once. Each block takes seven ticks, with two writes, peak test and inverse, one fanout to its parity pair and two conditional inverse pulses. After each block $R,S$ have their launch state and both slots are blank. Each parity pair is $(|00\rangle+|11\rangle)/\sqrt2$, independent of the source and of the other pair. Test the final source and undo the test. Use one collective tick to reverse the known preparations of both pairs, then unlaunch. The entire initialization recurs after $1+2\cdot7+2+1+1=19$ steps. The full dimension, including the clock, is

```math
                  19\cdot3^2\cdot2\cdot108^2\cdot4^2=63\,825\,408 .
```

**One intervention switch.** A second schedule puts both choices of the fixed-writer comparison in one dynamics. Add a control bit initialized to either setting, a blank count qutrit and the possible residual qutrit. Use one parity pair. The ten forward ticks are launch, two writes, peak test and inverse, fanout including the optional count, two inverse writing pulses controlled by the retained information, residual conversion or identity, and the source test. At this point the switch selects perfect return or $0.995017148\ldots$ in the same device. Reverse the ten gates in reverse order to reclaim everything once the retention period ends. The full dimension is $`20\cdot 3^2\cdot 2\cdot108^2\cdot4\cdot2\cdot3^2=302\,330\,880`$. These sizes are explicit upper bounds.

**Where fresh space enters.** At a peak with full support, each independently readable exact flag archive needs at least $2^N$ levels by orthogonality. After $B$ renewed blocks, retaining all independent marks with $d$ occupied values requires $d^B$ levels per exact reader, attained by the mark slots. For two readers the construction uses two such stores. Repeating one old mark would fail the joint law. Once all copies are coherently retracted, the cycle can repeat using the same registers. A reader that keeps a separate copy changes this accounting. The cyclic experiment has no permanent log beyond its counted interval.

The proof assumes exact product targets, an isolated source path and access to all unfrozen systems for the attaining circuit. The explicit tests use an orthogonal internal control and designed comparisons. No locality, energy conservation, passive clock origin, irreversible observation or heat cost is derived. A common past could preload the visible statistics. This model supplies a reversible implementation and a specific intervention.

The Gram construction follows the method of [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227). Reversible removal of work records goes back to [Bennett](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html). R524 studied reversible overwrites and cycles. R528 and R529 counted locally readable archives. R536 supplied the three-age transformation task. The calculation here concerns the outcome sectors that must stay separate while restoring one nonorthogonal source. No priority claim is made.

[The script](renew.py) uses rational parameters and real Householder gates on the slots. It checks the conditional vectors, tests and retraction in occupied sectors, without forming the full clock matrix. [The transcript](renew.txt) reports eleven two-pulse runs. The optimization proof is on paper.
