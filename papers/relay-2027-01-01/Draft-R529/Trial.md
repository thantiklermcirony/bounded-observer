# Testing a shared history from inside the experiment

**Bounded Observer R529 · Proposed design · No experimental data**  
[Assumptions](Three.md) · [Scoring script](judge.py) · [Synthetic controls](judge.txt) · [Binomial calculations](three.txt) · [Larger tests](trial.txt)

## A fixed test with three readers and 5,600 attempts

Use the same three laboratories, fixed local instruments and an independent fresh copy of the same state each time. The primary decision tests the union of the following possibilities under the model.

* At least one input system has dimension at most four, counting all accessible shared randomness.
* At the specified response question either local reader is blind to the reference bit, with identical conditional local states.
* The response test admits classical local strategies, even allowing shared labels.

Under these assumptions the same 1% rule also tests whether the population additive score $\beta\le0.96$ or the mean squared off-origin response $U\ge0.11$. All requirements must pass together. There is no selection among successful rows after observing them.

### Protocol

Before collecting anything fix the three-bit masks, the query distribution, the number of attempts, the missing-response sign convention and the analysis. Randomize the order, hide the schedule and mask offset, and prevent communication until commitment. The reference sees only its own mask. Check that a mask cannot reveal the comparison type via timing or hardware. Its instrument on that mask must be the same across comparisons. All attempts, including missing detections, count. Each result is one sign at each site.

1. **1,000 additive attempts.** Send the masks $s+t,s,t$ with fresh independent uniform $s,t$ in each attempt. Require no more than **9 negative products** of the three signs.
2. **2,000 pairs of shifted attempts, 4,000 attempts total.** For each pair draw a fresh uniform nonzero offset $v$ from the seven choices. Send $s+t+v,s,t$ twice with new independent masks and independent preparations. Require no more than **1,057 equal products** among the 2,000 pairs. Equality is counted regardless of whether both signs of the products were plus or both minus.
3. **600 response attempts.** The reference receives mask 1. Use the [two-reader rule](Two.md) and require the products in **rows 2 and 3** of the [unknown-prior test](Unknown.md) each to reach at least 100 at the fixed endpoint. Row 1 is diagnostic only. The two readers know the tested mask, their role and their own input. They do not see the reference answer. Do not reselect the active mask.

### Why the familywise false rejection probability is at most 1%

Under $\beta\le0.96$ the negative rate is at least 0.02, so step 1 passes with probability at most 0.004681. Write $U=\mathbb E_{v\ne0}F(v)^2$. Under $U\ge0.11$, the pair coincidence probability $(1+U)/2$ is at least 0.555 by independence. Step 2 then passes with probability at most 0.009165. These are binomial tails.

If the first two population nulls are both false, the [dimension bound](Offset.md) gives

$$
d\ge\frac{8\beta^4}{\beta^2+7U} >
\frac{8(0.96)^4}{(0.96)^2+7(0.11)}>4.
$$

Equivalently a system with $d\le4$ and $\beta>0.96$ must have $7U\ge2\beta^4-\beta^2>0.77$. The arithmetic is in [Budget.trial](Budget.lean). The Fourier decoder would have three-way agreement greater than 84.9346%. At least 0.80934656 of the outcome mass can be selected within unanimous outcomes with conditional word entropy at least 1.5659 bits. This last statement is an existence guarantee. It does not say which trials have the common answer.

For any blind reader or classical response model, at least one of the two required nonnegative products in step 3 has expectation at most one. Its probability of reaching 100 at the fixed endpoint is at most 0.01. Whenever the composite null is true at least one pass requirement is therefore individually controlled at 1% or better. Requiring all of them to pass gives the stated error control. No independence *between* the decision statistics is needed for this implication. Fresh independent preparations and the specified input law, including independent masks conditional on each paired offset, are essential to the calculations.

The explicit uniform-word realization with ideal active responses in [Three](Three.md) has power about **96.37%** under independent attempts. At a 0.5% additive failure rate alone, holding other rates ideal, it falls to about 93.34%.

In a separate sensitivity calculation, keep the reference fair and introduce a 0.5% conditional loss rate on response branch zero alone. The joint power is then **91.39%**. Requiring row 1 as well would reduce it to **21.47%**, since any branch-zero loss makes that product zero. The [calculation](three.py) sums over the binomial branch-one count $k$ out of 600. Conditional on $k$, the two loss counts are independent binomials with parameters $(600-k,0.005)$ and $(k,(6-3\sqrt3)/12)$. The rule is fixed before data collection.

No trial was observed. These are mathematical properties of a proposed study. Passing does not establish exact uniformity, a private source of randomness, the ideal 8/15/15 dimensions, or simultaneous extraction of a Bell pair and a recorded word below the maximum.

### Replay format

Run `python -B judge.py completed.csv` from a trusted copy with NumPy and SciPy. Supply one scored row per attempt with this header.

~~~text
run,mode,pair,mask,u,v,i,h,ref,left,right
~~~

Use consecutive run numbers from 1. In modes 0 and 1, the columns mask, u and v are the three question labels actually sent (integers 0 to 7). Their XOR gives the hidden offset. Use pair 0 in mode 0 and pair identifiers 1 to 2000 in mode 1, each appearing twice with the same nonzero offset. Set i and h to -1. In mode 2, use pair 0, mask 1, u and v equal to -1, and i and h the independent edge variables kept by the experimenter. Signs are always -1 or 1. The script reports all three natural logarithms, so a zero first product appears as negative infinity. Only rows 2 and 3 enter the response decision. The script checks structure and applies a conservative floating-point margin to the product thresholds. It cannot audit isolation, independent trials, randomized settings or precommitment. Without a file it runs synthetic controls only.

## A larger menu without an exhaustive table of probabilities

The following is a separate prospective dimension test. It is useful for comparing growth with the number $N=2^n$ of masks. Exclude any site of dimension at most $N/2$. Use 460 fresh additive trials with no negative products. If $\beta\le0.98$ the chance of passing is at most $0.99^{460}<0.01$. Otherwise the low-dimension null implies

$$
(N-1)U=NQ-\beta^2\ge2\beta^4-\beta^2>0.8.
$$

Put $\delta=0.8/(N-1)$. Use dyadic thresholds $\tau_j=2^{-j}$ from one down through the first threshold at or below $\delta/4$. At each scale independently draw $m_j=\lceil 7\tau_j/\delta\rceil$ uniform nonzero offsets with replacement. Let $M=\sum m_j$. For each draw make $k_j=\lceil 8\ln(40M)/\tau_j\rceil$ independent attempts at that offset, recording the sample mean of the three-sign product. Pass this part only if the absolute sample mean in every batch is strictly less than $\sqrt{\tau_j}/2$.

For a truly zero response, the two-sided bounded-mean tail per batch is at most $2\exp(-k_j\tau_j/8)\le1/(20M)$. All batches therefore pass with probability at least 95% in the ideal model. At an offset with $X=F(v)^2\ge\tau_j$, the chance of missing it is at most $1/(40M)$ by the corresponding one-sided bound. The finite geometric sum satisfies $\sum_j\tau_j 1_{X\ge\tau_j}\ge X-\tau_{\rm last}$. Under $U\ge\delta$ the expected number of qualifying offsets, counting multiplicity, is at least $7(1-1/4)$. By independence and $1-x\le\exp(-x)$ the probability of missing every qualifying draw is at most $\exp[-(1-1/(40M))7(3/4)]<0.01$. This proves the precommitted design.

The number of attempts is $O(N\log^2 N)$ as the menu grows. The [calculation](trial.py) compares this with estimating $U$ directly by $\lceil8\ln(100)/\delta^2\rceil$ pairs and requiring their mean paired product below $\delta/2$. The same tail bound gives size and ideal failure probability at most 1% for that part. Choose a design in advance. The paired calculation is smaller for short menus. At 16 bits even the multiscale design uses over 1.7 billion attempts. The [hidden hyperplane](Prior.md) explains why a promise of cheap, exhaustive confirmation from a few parity questions would be misleading.
