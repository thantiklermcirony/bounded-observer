# When does a finite sequence of questions force a shared record?

**Bounded Observer R532 · Mathematical draft for review**  
[Finite checks](histories.py)

One observer reads an entire sheet, then another is asked for just one entry. Repeat the experiment with the roles reversed. Could the act of reading have built the sheet?

For a specified class of reversible comparisons there is an exact answer. At $n$ bits, **$n+1$ successive answers are necessary and sufficient in the worst case**. At that depth three readers need 48 fixed question sequences for sixteen bits, or 47 if a particular final mark is known to be sharp. Every shorter experiment can give exactly the expected statistics of a uniform shared word even though the proposed readouts disagree on histories they can themselves generate.

There is no assumed division into three quantum systems. The readers are names for controls. The conclusion is that their questions act interchangeably and commute on the histories reached by those controls. This provides a precise operational sense in which order has ceased to matter. It cannot establish distance, spatial separation, or the prior cause of the word.

## 1. What the history model supplies

Use composable journeys at one boundary, with identity, linear combinations, reversal by $`*`$ and a linear weight satisfying $`W(f^*f)\ge0`$ on all finite combinations. This is the single-traveller part of the [One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/THE_ONE_LAW.md). No use is made of the crowd axiom, trace cyclicity or a finite dimension. Take the inner product $`\langle f,g\rangle=W(f^*g)`$ modulo zero length. Left composition respects this quotient. If $`\|f\|=0`$, Cauchy–Schwarz applied to $f$ and $`a^*af`$ gives $`\|af\|^2=0`$.

Choose a launch history $h$ of norm one. Each port $p=(j,i)$ names one reader $j$ and bit $i$. Its two branches are

$$
K_{p,b}=\tfrac12(I+(-1)^b U_p),\qquad b=0,1 .
$$

Here $U_p$ preserves length. For instance it may be a reversible journey with $`U_p^*U_p=I`$. In the ordinary finite matrix realization this pair can be implemented by splitting between doing nothing and applying $U_p$, then recombining with opposite signs. It need not be a projective measurement. A **sharp** port has $U_p^2=I$, making the two branches complementary orthogonal projections.

Two properties are used throughout,

```math
K_{p,0}+K_{p,1}=I,\qquad
\|K_{p,0}v\|^2+\|K_{p,1}v\|^2=\|v\|^2 .
```

Conversely these properties make $U_p=K_{p,0}-K_{p,1}$ an isometry by the parallelogram identity. They need hold only on the linear span of accessible histories. In particular the first property is a statement about **amplitudes**. It does not follow from conservation of probability.

The probability of a branch sequence is the squared length of its composed history, with the first branch acting on the right. This is a physical interpretation, analogous to the marked return rule in R524. The same launch and ports must apply in every context. The order is supplied, and there are no unaccounted changes to the carrier between questions. Schedule choices are independent of the preparation and every trial counts. A finite run without mistakes cannot establish the required zero population probabilities.

## 2. Exact transfer from two directions

Take $m\ge2$ readers, one named A and another B. Fix the following nonadaptive schedules, with positive probability for each.

1. Ask A for bits $1$ through $n$ in order. Ask one other reader for one entry. Use every other reader and every entry as the final question in a separate schedule.
2. Ask B for bits $1$ through $n$ in order. Ask A for one entry. Use every entry, except that the check of A's last entry can be dropped if port $(A,n)$ is sharp.

Each trial requires only that the last answer agree with its earlier occurrence. No individual port is asked twice on the same trial.

**Theorem.** Zero loss on these $mn$ schedules, or $mn-1$ with the indicated sharp port, is equivalent to a common record on the generated histories. More precisely there are mutually orthogonal vectors $v_x$ indexed by $`x\in\{0,1\}^n`$ with

$$
h=\sum_x v_x,\qquad U_{j,i}v_x=(-1)^{x_i}v_x\quad\text{for all }j,i.
$$

Zero vectors are allowed. The occupied span is exactly $`\mathrm{span}\{v_x\}`$. On it, each reader's port for bit $i$ has the same action, every port is sharp and all commute.

**Proof.** Define $v_x=K_{A,n,x_n}\cdots K_{A,1,x_1}h$, abbreviating the port labels. Summing over the last answer, then the preceding answers, gives $\sum_xv_x=h$ by amplitude addition. The first schedules have loss $`\sum_x\|K_{j,i,1-x_i}v_x\|^2=0`$. Thus on $v_x$ the wrong branch vanishes and the correct branch is the identity. This holds for every reader except A. Distinct vectors are orthogonal because an isometry at B gives them opposite signs at a differing bit.

Now apply B's complete sequence to $h=\sum_x v_x$. At every bit its branches simply select terms with the matching bit. Its branch for $x$ therefore returns **the very same vector** $v_x$. The reverse schedules impose the same eigenvalue equations at A. For the optional omitted question, $v_x$ already lies in the range of A's last projection. This proves all equations. Products of the ports acting on $h$ cannot leave this span and the full A sequence reaches every $v_x$. The converse follows by substituting the eigenvalue equations. $\square$

For any later history of these questions, its probability is the sum of $`\|v_x\|^2`$ over the consistent words. This includes adaptive questions, arbitrary changes of reader and arbitrarily many repetitions. A third reader supplies another set of tests. Two suffice here because the protocol allows an entire sequence before the final comparison. R531's single-question comparison per reader is a different experiment.

## 3. A hidden change invisible to every shorter history

The following rivals prove the depth and schedule counts. Use a basis $|S\rangle$ of subsets of $[n]$, start at $|\varnothing\rangle$, and take the ordinary port action to be the reversible flip $`|S\rangle\mapsto |S\triangle\{i\}\rangle`$. Each label $i$ is a bit of the subset. These flips yield the transcript of a uniformly random word read repeatedly. They are a finite model of the weight rule, for example with matrix trace and launch $|\varnothing\rangle\langle\varnothing|$.

Give each of the $mn$ ports a switch $`s_p\in\{0,1\}`$. When it is on, change the sign of the flip **leaving the full subset** $[n]$. This is still unitary. In the sharp variant change the reverse edge too, so the flip **entering** $[n]$ gets the same sign. All operations in this variant remain reflections.

To see exactly what the observer can detect, after reading a set $D$ of distinct labels with consistent answers $x$ the ordinary normalized history is

$$
2^{-|D|/2}\sum_{S\subseteq D}(-1)^{\sum_{i\in S}x_i}|S\rangle .
$$

An old label returns its previous bit and a new one appends a disjoint flipped copy of the support. Until all labels are encountered no changed edge acts. The first step completing the set still has fair outcome probabilities, since the old and newly flipped supports are disjoint. Only in the sharp variant can the resulting vector differ, by the phase $(-1)^{s_r}$ at the full subset, where $r$ is the completing port.

Thus **every transcript through depth $n$ is identical** to the honest one, including adaptive choices. At depth $n+1$ the only potentially informative schedules start with all $n$ labels in some order. Write $r$ for the $`n`$th port and $p$ for the last port. The probability of a wrong last answer, even conditional on each earlier answer string, is

| Model | Loss |
|---|---:|
| Only departure changed | $2^{-n}s_p$ |
| Both directions changed | $2^{1-n}\mathbf1_{s_p\ne s_r}$ |

Indeed the wrong branch is half the difference between the history and the sign-corrected final flip. A sign discrepancy doubles a coefficient of magnitude $2^{-n/2}$. One endpoint differs in the first model and both endpoints differ in the second. If a label is still missing after $n$ steps, the last answer is an ordinary repeat or the first completion, both with the honest law.

### Consequences for the number of schedules

* **General reversible ports.** A schedule can expose only its final port. Fewer than $mn$ fixed schedules of length at most $n+1$ leave a port uncovered. Switch only that port. All recorded statistics are honest, while a sequence completing the labels then using that port reveals disagreement.
* **Sharp ports.** Make a graph with one vertex per port and an edge $r,p$ for each informative schedule. Fewer than $mn-1$ schedules leave it disconnected. Switch on precisely one connected component. All tested transcripts are honest. A schedule crossing to another component reveals the change.

Any revealing sequence rules out a decomposition of the stated kind. These are lower bounds against arbitrary tests of the entire classical answer transcript on fixed schedules. For adaptive scheduling the same argument applies to the union of reachable final ports or edges. A single randomized program can cover many schedules. The bounds do not count programs, coherent controls outside this menu, or protocols allowed longer sequences.

## 4. What the count costs in repetitions

For three readers and sixteen bits, use the schedules of Section 2 uniformly and independently, resetting to the specified launch. In the general family one changed port is exposed on just one schedule. In the sharp family the schedule graph is a tree, so changing one side of a cut across a single edge also affects only one schedule.

| Rival | Per-trial loss | Trials for at least 99% chance to see one failure |
|---|---:|---:|
| General, one changed port | $2^{-16}/48$ | 14,486,611 |
| Sharp, one changed side | $2^{-15}/47$ | 7,092,402 |

These figures use $(1-p)^T\le0.01$ against those specific rivals. They give no general confidence guarantee for exact commutation. An arbitrarily small phase change can be still harder to see. [The script](histories.py) checks every twist pattern and final pair through three bits, all short histories through two bits and the numerical counts.

## 5. Approximate transfer and an order effect of probability one

Let $e_i$ denote the population loss when A reads the sheet then port $i$ of a different reader B is checked. For the reverse error of any A port write $r_i$. Denote the full B branches by $z_x$ and the A branches by $v_x$ as before. Then

```math
\Delta=\left(\sum_x\|z_x-v_x\|^2\right)^{1/2}
\le\sum_{k=1}^n 2^{(n-k+2)/2}\sqrt{e_k}
\le 2\sqrt{(2^n-1)\sum_k e_k}.
```

The total variation distance of the full sheet distributions is at most $\Delta$ by Cauchy–Schwarz. Moreover the root mean square wrong-branch norm for port $(A,i)$ on A's own completed branches is at most $\sqrt{r_i}+\Delta$ by contraction and the triangle inequality, or zero for the omitted sharp last port.

To prove the bound take $w_a=\sum_{x\text{ extending }a}v_x$ at every prefix $a$. Then $w_{\emptyset}=h$. At step $k$ compare $K_{B,k,b}w_a$ with $w_{ab}$. The difference sums $2^{n-k+1}$ wrong-branch vectors with signs, since correct branch minus identity equals negative wrong branch. Sum squared norms over prefixes of length $k-1$ and both $b$. Cauchy–Schwarz bounds the result by $2^{n-k+2}e_k$. Applying both B branches preserves the sum of squared norms of previous discrepancies. The triangle inequality across levels gives the first bound and Cauchy–Schwarz gives the second.

**An exponential loss of precision can be real.** Use three readers and all the Section 2 schedules. In a word basis take $N=2^n$, $h=N^{-1/2}\sum_x|x\rangle$ and the usual sign operators $Z_i|x\rangle=(-1)^{x_i}|x\rangle$. Keep A and B honest. Change only C's first port to

$$
U_{C,1}=Z_1(I-2P).
$$

For the general model project $P$ onto $h$. For the sharp model project onto the span of $h,Z_1h$, which is invariant under $Z_1$. On A's completed sheet every basis state has squared projection $\mathrm{rank}(P)/N$. Only the A-to-C first-bit comparison can fail, with probability exactly that amount. This attains the two small rates of Section 4 under uniform scheduling.

Now move C's first question to the beginning and follow it by A's first question. **They disagree with probability one.** Indeed $U_{C,1}h=-Z_1h$, so C's branch for $b$ is A's branch for $1-b$. Taking C as the other reader in the transfer estimate, its full-sheet branch for $x$ equals A's branch for the word with first bit flipped. Hence $\Delta^2=2$ while $\sum_i e_i$ is only $1/N$ or $2/N$. This demonstrates the exponential dependence in the branch norm up to constants. It also supplies a cheap extra experimental control against this particular failure. Reverse one pair of reads before committing to the full sheet. Section 3 shows why short comparisons alone still cannot cover every rival.

## 6. The physical boundary

Amplitude addition has real consequences. Drop it and one classical machine can start with empty slots, write a random bit the first time each label is requested and return that bit on every later request, regardless of reader name. Every answer transcript at every depth has the law of a word written before the trial. No stored bit was present in the initial blank machine. The coherent branch sum on that initial history would be supported on written slots, orthogonal to the blank, so it fails the key premise. Keeping the environment that holds an earlier random seed would change the proposed boundary.

Even with the exact premises a single carrier with commuting marks can implement the test. Distinct, spatially separated copies can give exactly the same statistics. Successful transfer certifies interchangeability for the tested operations and their continuations. It supplies no control over an untested way of disturbing another reader. A failed reversal can expose the significance of intervention order. The scheme already uses a sequence of interventions and does not produce a physical clock.

The next comparison must therefore be a deliberate intervention beyond this menu if the claim concerns causal separation. For example a controlled change at A, interleaved with B's reads, can reveal a previously hidden route of influence. A null result constrains that particular change and readout. Geometry, an independent source, and the historical origin of a record require further premises.
