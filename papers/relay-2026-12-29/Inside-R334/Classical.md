# The exact cost of both records

**R334 · Classification for $t\ge512$** · [Guide](README.md) · [Protocol](Threshold.md) · [Full score](Loss.md) · [Finite test](Witness.md)

Two questions are possible after the handoff. How many possible messages does a classical sender need to reproduce all eight distributions? Allow input-independent shared randomness and a publicly specified scale. Each trial carries one message, with no other information path. The two records are the binary answer and the unedited three-label outcome.

Let $S=(2-u-v+w+z)/4$ be the binary success probability in [the angular family](Threshold.md), with $0\le I\le1$. The following is a result for those tables. An arbitrary device with the same average score can require a different number of messages.

| Range | Minimum symbols for yes or no | Minimum symbols for the original outcome |
|---|---:|---:|
| $S\le 3/4$ | 2 | 3 |
| $`3/4<S\le7/8`$ | 3 | 3 |
| $`7/8<S`$ | 4 | 4 |

The lower bounds are short. With one symbol the output cannot depend on the input, whereas $z>v$. With two or three symbols the sender can represent at most two or three of the four requested answer pairs perfectly at a fixed seed. Each other pair costs at least one error among eight questions, giving $3/4$ and $7/8$. Averaging cannot improve them. The full outcome also faces the [38-point inequality](Loss.md), which always excludes two symbols. Four suffice by sending both bits and drawing from the corresponding row. A full simulation also gives a binary one by merging labels.

The challenge is sufficiency. For $I\le1/2$ the [binary](Threshold.md) and [three-label](Loss.md) codes already prove the first row. We now handle the rest, including both score equalities.

## Margins for the high side

Take $I>1/2$. The distributions for question A, in order N, O, C as in the [full score](Loss.md), are

$$
(u,o,1-u-o),\quad (v,(1-v)/2,(1-v)/2),\quad
(w,r,1-w-r),\quad (z,(1-z)/2,(1-z)/2).
$$

Question B exchanges the two middle rows in relative labels. We have

$$
u\le1/3,\quad r\le o\le v\le1/512,\quad w\ge1/2,\quad z\ge3/5,\quad u+z<1.
$$

Indeed the sign of $\cos(\pi u)-1/2$ is positive. The O share is smaller on 10 than on 00 by shrinking the named neighbour. Also $o=P(t,1,1/t)\le P(t,1,1)=v$ by rescaling and monotonicity. The bounds on $v,z$ follow from [the uniform estimates](Loss.md) since $\alpha>2/3$ and $2/3-1/16>3/5$. The numerator of the cosine of $\pi w$ is $t^{-2}+I(t+1/t-t^2)<0$. Finally,

$$
\cos(\pi u)+\cos(\pi z)=\frac{(1+I)(1+t)}{t^2+1+2It}>0.
$$

## Two symbols when the binary score allows them

Assume $S\le3/4$. Put $d=w-v$, so $d\le1+u-z$. If $d\le2u$, we have $d\le2u<2(1-z)$ and $z\ge u$. Both diagonal rows obey $d\le p+r'\le2-d$ and $|p-r'|\le d$ for the row $(p,r')$. The cross rows obey these inequalities as in [the original two-branch construction](Threshold.md). That code suffices.

If $d>2u$, draw one of four codebooks. Each contains only two possible strings of answers to the two questions.

| Answer strings | Probability of this codebook |
|---|---:|
| 01, 10 | $2u$ |
| 00, 10 | $d-2u$ |
| 00, 01 | $d-2u$ |
| 00, 11 | $A=1-2d+2u$ |

The masses sum to one and $A\ge2z-1>v$. To produce a diagonal row split the first branch equally. In each remaining branch choose its second string with a common probability between zero and one. Both marginals then vary together from $u$ to $1+u-d$, covering $u$ and $z$. For the row $(w,v)$ choose 10 whenever available, 00 in the third branch and 11 with conditional probability $v/A$ in the last. This gives $(d+v,v)$ as required. Exchange questions for the other cross row.

## Three symbols whenever the score allows them

Assume $S\le7/8$. Write

$$
b=1-z+v,\qquad a=1/2-b,\qquad m=\min(a,u),\qquad j=\min(r,a-m).
$$

All are nonnegative by the margins. Choose a pair of inputs to receive the same message. Each other input gets a separate message. These are joint masses of the pair and its common answer under question A.

| Merged inputs | N | O | C | Pair probability |
|---|---:|---:|---:|---:|
| 00 and 01 | 0 | 0 | $a$ | $a$ |
| 00 and 10 | $m$ | $j$ | $a-m-j$ | $a$ |
| 01 and 11 | $v$ | $(1-z)/2$ | $(1-z)/2$ | $b$ |
| 10 and 11 | $b$ | 0 | 0 | $b$ |

For B exchange the input names 01 and 10, preserving pair probabilities. For each input and question the sum already assigned is at most the target, component by component.

* **00.** The N and O bounds follow from $m\le u$ and $j\le r\le o$. For C, if $m=a$, demand is $a\le1/2\le1-u-o$. Otherwise demand is $2a-u-j\le1-u-o$ since $2b\ge o$.
* **01.** The only extra requirement is $a+(1-z)/2\le(1-v)/2$, which reduces to $z-v\le1$.
* **10.** Named mass $m+b\le1/2\le w$ and O mass $j\le r$. For C, the score condition says $a-u\le1-w$. Hence $a-m-j=\max(0,a-u-r)\le1-w-r$.
* **11.** The named mass is $v+b\le z$ because $z-v\ge1/2$. The other two are exact.

The pair probabilities sum to one. On a singleton branch sample from the residual vector divided by its total mass, omitting cases of zero mass. Both answers can be prepared before the question arrives. This completes the classification.

[Lean verification of the high-side reservation inequalities](Merge.lean) · [Axiom report](Merge-log.txt) · [Exact examples](messages.py) · [Output](messages.txt)

## Reading the result

Within these hypotheses two classical resource transitions occur, at exactly 75% and 87.5% mean recovery. At or below the first transition a reader keeping the raw labels can rule out an entire class of two-symbol explanations invisible to a reader keeping only yes or no. Above the second transition both records cost four symbols. The observer can change the inference by changing the recording rule alone, with no change in the underlying experiment. The cost concerns a family of distributions across alternative questions. A single realized label need never take more than three values.
