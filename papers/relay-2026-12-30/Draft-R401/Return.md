# A finite test with no assumed frequency range

**Daniel John Murray · Bounded Observer R401 · 30 December 2026 · Written theorem and proposed test**

[Guide](README.md) · [Shared intermediary](Mediator.md) · [Test script](return_test.py) · [Results](return_test.txt)

Two readers given a common signal can agree when inspected at the right instant. Could they just be independent devices set in motion together? Here is a way to reject a precise version of that explanation using **two probabilities on a single finite interval**. No perfect scheduled visit, long wait or prior lower bound on a frequency difference is required.

## The competing explanation

For each letter both readers start in specified pure blanks. Each has one rank-one correct outcome orthogonal to its blank. Allow arbitrary finite extra local levels. A static common cause may choose any correlated pair of time independent local Hamiltonians. They can depend on the letter but must be drawn independently of the inspection choice, including the time. Once chosen they act separately, with product evolution on the two readers. One inspection is performed per preparation. An ignored auxiliary register in the read generally changes the outcome rank and is outside this comparison.

Choose any $R>0$ in advance. Estimate these quantities from separately prepared runs.

* $p_R$ is the probability both readers answer correctly at a single time uniform on $[0,R]$.
* $r_R$ is the probability both readers are back in their original blanks at time $R$.

The two arms must sample the same preparation and motion distribution. Let
$$
 h=(5/8)^2,\qquad A=\frac{h}{1-(1-h/2)^4}.
$$
Then every such explanation satisfies
$$
 \boxed{\qquad p_R\ \le\ 3/8+\sqrt{A(1-r_R)}.\qquad}
$$
One can also truncate the right side at one. At perfect return $3/8$ is attained by independent synchronized swaps. We make no claim of a sharp curve at imperfect return.

## Proof by aligning each local spectrum to the return

Work first at a fixed choice of motions. Consider one reader with pure blank $b$ and local return probability $r_i$. Let $E_j$ be its energies and $a_j$ their probabilities in $b$. Choose a common phase $\theta$ and integers $k_j$ so that
$$
 E_j R=\theta+2\pi k_j+\delta_j,\qquad
 |\delta_j|\le\pi,\qquad \sum_j a_j\cos\delta_j=\sqrt{r_i}.
$$
Use the argument of $\sum_j a_j e^{iE_jR}$, with an arbitrary phase if this sum vanishes. Replace the energies by $(\theta+2\pi k_j)/R$ in the same eigenspaces. The replacement is a mathematical comparison, with no control applied to the apparatus. All its probabilities have period $R$.

Let $\psi_i(t)$ and $\phi_i(t)$ be the actual and comparison vectors. Denote uniform time averaging on this period by angle brackets. Then

```math
 \left\langle1-|\langle\psi_i(t),\phi_i(t)\rangle|^2\right\rangle
 \le \left\langle\|\psi_i(t)-\phi_i(t)\|^2\right\rangle
 =2\sum_j a_j(1-\mathrm{sinc}\,\delta_j)
 \le 1-\sqrt{r_i}.
```

Here $`\mathrm{sinc}\, x=\sin(x)/x`$, continued at zero. The last inequality uses $2\sin x/x\ge1+\cos x$ for $|x|\le\pi$, equivalent in the interior to $\tan(|x|/2)\ge |x|/2$.

For product states the squared overlaps multiply. Thus their mean infidelity is at most $x=2-\sqrt{r_1}-\sqrt{r_2}$. The absolute difference of probabilities of any one event on two pure states is at most the square root of their infidelity, by diagonalizing the difference of their projectors on their span. Average this inequality and apply Cauchy–Schwarz. The comparison motions are periodic on $R$, so their uniform mean obeys the [independent moment bound](Mediator.md). In this branch the positive excess $`e=(p_R-3/8)_+`$ consequently obeys
$$
 e^2\le\min(x,h),\qquad
 r_R=r_1 r_2\le(1-x/2)^4\le(1-e^2/2)^4.
$$
The first inequality on the right is the arithmetic–geometric mean inequality. The function $1-(1-u/2)^4$ is concave on $[0,h]$ and zero at the origin. Its chord proves $e^2\le A(1-r_R)$. Average over branches, using convexity of squared positive excess. The same argument permits random letters with the same distribution in both arms. This completes the proof.

## A decisive comparison within the model

Use $R=2T$ and the shared mixed intermediary of [the previous paper](Mediator.md). It returns both readers to the blank exactly and achieves $p_R=0.47625$ at $j=9$. An independent synchronized pair with local success $\sin^2 t$ achieves about $0.49130$ if stopped at $R=2\pi/3$. Its joint blank return is only $1/16$. **Dropping the second measurement would reverse the apparent comparison.**

For $p_R=0.47625$ a joint return strictly above $1-(0.47625-3/8)^2/A$ suffices at the level of exact probabilities. If the actual launch differs from the stipulated launch by at most $\epsilon$ in mean trace distance, retaining the same conditional motions, add $\epsilon$ to the right side and use $1-r_R+\epsilon$ inside the root. This follows from contraction for event probabilities. Additional timing or detector uncertainties need justified probability allowances of their own. The test does not infer a preparation error from the return statistic.

## A counterexample if two states count as the same answer

The specified blank and correct effects must resolve individual states on the full evolving local space in the comparison model. Even one extra accepted state can defeat this test. Give each independent reader a blank vector with equal components on three energy levels $0,2\pi/R,4\pi/R$. For one letter, call its entire two-dimensional orthogonal complement correct. For several letters use disjoint pairs orthogonal to the common blank and a separate three-dimensional motion selected by the letter. No reader couples to the other.

Both return perfectly. At $u=2\pi t/R$ the local blank probability is $b(u)=|1+e^{iu}+e^{2iu}|^2/9$. Its first two means are $1/3$ and $19/81$, the latter from squaring the coefficients $1,2,3,2,1$ of the amplitude polynomial squared and dividing their sum of squares by 81. The joint success mean is therefore
$
 \mathbb E(1-b)^2=46/81\approx0.568,
$
above even the shared example. A rank-one return alone cannot repair an unresolved answer. The experimental meaning of the detector rank has to be justified separately.

## A sample plan that can fail

An illustrative design for a future test uses 4,000 independent trials in each arm, with letters drawn independently from the same fixed distribution, and with the apparatus, $R$ and outcome definitions fixed beforehand. Count all trials, including wrong answers and blanks. Use only one decision, with no early stopping. Reject the independent model only when **at least 1,850 trials answer correctly in both readers and at most 12 return trials miss the double blank**.

The following calculation is exact for independent, identically distributed trials within each arm and no further measurement error. Let $B(n,v)$ denote a binomial count.

* If $r_R\ge0.994$, the theorem gives $p_R<0.439$. The chance of rejection is at most $\Pr[B(4000,0.439)\ge1850]$, about $0.001468$.
* If $r_R<0.994$, the chance is at most $\Pr[B(4000,0.006)\le12]$, about $0.005299$.

The cases exhaust the alternatives. The larger tail is below $0.006$. The [script](return_test.py) verifies both inequalities with integers and calculates the probability of passing the rule for specified alternatives. At $p_R=0.47625$ it is about 96.1% with perfect return, 89.9% with $r_R=0.998$, but only 3.7% with $r_R=0.995$. This rapid loss of power is a practical limit. These probabilities assume independent arms. This is a design calculation, with no data collected or preregistration claimed.

Rejection would rule out a static mixture of independent finite motions with these ranks, preparations and sampling conditions. A communicating classical apparatus, a shared time varying controller or simply an unobserved higher rank could also explain excess agreement. Failure to reject does not establish independence. No claim about consciousness, new particles or a unique physical substrate follows.
