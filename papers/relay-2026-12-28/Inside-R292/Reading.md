# How much of an unobserved experiment survives being observed?

Daniel John Murray · Bounded Observer · R292 · 27 December 2026 UTC · Research draft

[Guide](README.md) · [Try the test](index.html) · [General instruments](Instruments.md) · [Numerical checks](recover.py) · [Trial design](Trial.md)

## Question

Every time a signal passes a checkpoint, someone must ask a question and keep the answer. At the end a lamp is either on or off. What can we discover about the probability that the lamp would have lit if all the checkpoints had been left alone?

The target $p$ is a probability for a different experiment with the same preparation and dynamics. It need not be the outcome that an individual signal secretly carried. The entire argument concerns operational comparisons between ensembles.

## What is supplied

There are $L$ contacts. At contact $i$ the device supplies a register of dimension $m_i\ge2$ and after the reading takes it back. Its private memory is unrestricted. Between contacts the device may apply arbitrary fixed quantum channels to the returned system and memory. It may keep the whole history. It receives no other information about our choices or answers. The question settings are private and the only systems crossing the interface are the specified registers. All outcome branches and trials count.

At every contact the observer must make a binary projective measurement with both ranks at least $r_i$, where $1\le r_i\le m_i/2$. A branch with projector $P$ returns the unnormalized state $P X P$, with identity on any memory or reference. This is the Lüders rule, a substantial assumption on the apparatus. A finer measurement followed by hiding some answers can destroy additional coherence. Settings may depend on earlier classical answers. The observer has no other action or quantum memory across this interface. At minimum the allowed questions include the cyclic permutations of one coordinate subset of size $r_i$. Allowing every orientation does not improve the worst case.

Independent repetitions of one unknown process are assumed for the decision result. The comparison experiment uses the identity channel at each contact, keeping everything else the same. The cost of private controls is assumed available. The theorem prices repetitions for a specified instrument.

## The exact statistical experiment [P]

Define the visibility

$$
 \eta=\prod_{i=1}^L(1-2r_i/m_i).
$$

For every decision or estimation problem whose loss depends on $p$ and the reported decision, the worst-case optimum with $n$ repetitions equals the optimum with $n$ independent signs of mean $\eta(2p-1)$. More precisely, at each $p$ take the worst risk over **all** compatible processes with that $p$. Any decision rule for the signs has a recording protocol with the same risk function. Every recording protocol has a sign-only simulator on one family covering every $p$. This also compares adaptive classical policies. It does not say that every fixed apparatus is equally hard to learn.

### Extract the sign

Choose the small group at random by a private cyclic shift of a fixed set of $r$ basis labels. It suffices that the mean projector is $(r/m)I$. Give the small answer sign $-1$ and its complement sign $+1$. Write $Y=+1$ for lamp on and $-1$ otherwise. Multiply $Y$ by every recorded sign.

The entire argument starts with an identity in any ring of operators.

$$
 (I-P)X(I-P)-PXP=X-PX-XP.
$$

Averaging over the question gives $(1-2r/m) X$. The identity remains true on a system entangled with a hidden memory. By linearity in each contact, summing the signed histories replaces every operation by that scalar times the identity. Thus the recorded product has the claimed expectation and, being a sign, the claimed law. No intermediate reset, no uniform starting population and no stationarity of the internal state were used. The observer can use the same finite list of questions for every process.

### A device that makes every strategy pay the price

At each contact present half of a fresh maximally entangled pair of size $m$ and keep the other half. Store each returned half untouched. Write $\Phi$ for the projector onto the original pair state. On a branch of rank $k$, the outcome probability is $k/m$ and the normalized returned pair has overlap $k/m$ with $\Phi$ in squared magnitude. This follows by taking the expectation of $P\otimes I$ on the original pair. Its mean for $2\Phi-I$ is $2k/m-1$, independent of orientation.

Use the terminal two-outcome measurement with sign observable

$$
 (2p-1)\bigotimes_{i=1}^L(2\Phi_i-I).
$$

This is a Hermitian contraction, hence its effects $(I\pm O)/2$ are valid. All ingredients have finite dimension. Without interventions the lamp probability is exactly $p$. Even for adaptive choices the transcript before the lamp can be simulated using the ranks and private coins with no knowledge of $p$. Conditional on the transcript the lamp sign has mean $b(2p-1)$, where $b$ is the product of the branch factors and $|b|\le\eta$.

If $\eta>0$, keep a supplied sign with probability $(1+b/\eta)/2$ and flip it otherwise. This reproduces the lamp exactly. When $\eta=0$ use a fresh fair sign instead. Repeating conditionally on all earlier experiments proves the claim for the full data, including settings and every recorded answer. The simulation uses the entire transcript of a least-favourable family of physical models.

## How much does it cost?

If any checkpoint forces a perfectly balanced split, $\eta=0$. In the family above every $p$ then gives identical records, even with arbitrary orientations. A two-level register has this problem for every nontrivial sharp binary reading. With three levels a one-against-two question retains one third of the signed signal. Three such readings retain $1/27$.

To distinguish $p=0$ from $p=1$ with equal priors, take the majority of the recovered signs, breaking ties fairly. The likelihood ratio is monotone in the count. Under $p=1$ the count has the binomial law with success probability $(1+\eta)/2$. Symmetry gives the same error under the other hypothesis. An even trial count with fair ties is equivalent to the preceding odd one by deleting one random sign. More observations cannot hurt. The [exact tail sums](recover.txt) therefore certify the smallest trial counts for 95% correct decisions.

| Levels | Smaller group | Required readings per run | Repetitions |
|---:|---:|---:|---:|
| 3 | 1 | 1 | 23 |
| 3 | 1 | 2 | 219 |
| 3 | 1 | 3 | 1,971 |
| 4 | 1 | 3 | 173 |
| 12 | 1 | 4 | 11 |
| 12 | 3 | 4 | 691 |

These counts concern two extreme hypotheses. They are not a confidence interval for an unknown probability. To estimate $p$ when $\eta>0$, use $(1+\bar X/\eta)/2$ for the sample mean $\bar X$ of the product signs. Before clipping, the variance is

$$
 \frac{1-\eta^2(2p-1)^2}{4n\eta^2}.
$$

Even one trial has an exact minimax squared-error answer. For $x=2p-1$, symmetrizing any sign estimator and then removing randomization by convexity reduces it to $aX$. Its risk is $a^2+(1-2a\eta)x^2$. Minimize the maximum of the values at $x=0$ and $x=1$. For $\eta\le1/\sqrt2$ take $a=\eta$ for risk $1-\eta^2$. Above that threshold take $a=1/(2\eta)$ for risk $1/(4\eta^2)$. Divide by four for risk in $p$.

## What changes the answer?

A register with many available labels permits a question about a small fraction of them. The price drops because the intervention has changed. Counting an idle spectator as extra dimensions while restricting the observer to the same old questions would leave the calculation unchanged. The larger register helps only when the specified extra questions are physically available. A detector that reads all fine labels and merely displays two groups violates the branch rule. The [counterexample](Trial.md) gives an inferred probability of one third when the true one is unity.

The result has an elementary connection to multi-path probability sum rules. [Ududec, Barnum and Emerson](https://arxiv.org/abs/0909.4787) discuss determination from lower-order slit experiments. [Takagi and colleagues](https://arxiv.org/abs/2109.04457) study optimal sampling overhead for quantum error mitigation. Here the operational comparison uses both outcomes of compulsory measurements, an arbitrary memory across contacts and a finite-sample converse with private settings. There is no priority claim.

The [next result](Instruments.md) explains how a weaker measurement can leave a permanent ambiguity even when this sharp, unbalanced measurement does not. All claims use ordinary quantum instruments. They do not derive which interface a physical observer can build.
