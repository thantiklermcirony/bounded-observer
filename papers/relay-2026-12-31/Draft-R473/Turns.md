# The first time a reader can test the whole turn

**Daniel John Murray · R473 · [Guide](README.md) · [Lean statements](Profile.lean) · [Counts](turns.txt)**

A clock may change locally without making a net turn. What can the reader infer when even the magnitudes of **all** phase changes are known? The [finite field construction](Field.md) implements this question with a nonzero or zero overlap index. This section uses only the path and phase rules of [the local experiment](Local.md).

## The promise

The clock has constant phase outside a known strip of $w=2m$ edges starting at distance $d$. Inside the strip each phase increment is either $+\lambda$ or $-\lambda$ with $\lambda=2\pi/w$. It ends at the original phase modulo $2\pi$. Use $w$ divisible by eight and at least 64. Assume $N>2(d+2w+2)$ sites so the strip cannot be approached more quickly from behind within the tests. The reader may start with no calibration of the common phase.

The signed sum in units of $\lambda$ lies between $-w$ and $w$ and must be divisible by $w$. The only possible winding numbers are $+1,0,-1$. Either all signs agree or exactly $m$ of each occur. Every unsigned edge cost $1-\cos\lambda$ is identical on the strip under all three alternatives. All such costs vanish elsewhere.

**The first query budget permitting a success guarantee strictly above one half for deciding whether there is a net turn, uniformly over the promised class, is**
$$
 \boxed{q=d+m+2.}
$$
This is a threshold for a nonzero advantage. No claim of optimal accuracy above the threshold is needed.

### Why earlier information is insufficient

Compare all positive signs with $m$ positive followed by $m$ negative. These agree through the vertex at depth $m$. Sampling the first different phase costs at least $d+m+1$ moves and one clock call. With fewer queries these two systems have the same output law for every allowed strategy, even with calibration and arbitrary memory. A reader facing equally likely copies cannot do better than guessing. This also rules out a better worst-case guarantee.

### Two comparisons suffice

Choose $j=0$ or $1$ fairly. Along a single route ending at depth $m+j$, make exactly one clock call in a superposition of two histories. One calls at depth $j$, the other at depth $m+j$. All final positions coincide. Recombine the histories and call the symmetric output bright. If $c_j$ of these $m$ increments are negative, its probability is

$$
 \left|\frac{1+e^{i\lambda(m-2c_j)}}{2}\right|^2
 =\sin^2(\pi c_j/m).
$$

The two full turns are always dark. With zero winding at least one window contains both signs. Indeed the windows overlap in $m-1$ increments. If both were constant their union would have $m+1$ identical signs, impossible for a balanced word. Therefore the bright probability, after the fair choice, is at least
$$
 a=\tfrac12\sin^2(\pi/m).
$$
It is exactly this for the example used in the lower bound. The initial phase cancels. A positive result proves zero winding under the promise and ideal apparatus. A dark result remains ambiguous.

On bright declare zero. On dark declare a turn with probability $1/(2-a)$, otherwise zero. At both full turns the success is $1/(2-a)$. For a zero turn of bright probability $b\ge a$ the success is $1-(1-b)/(2-a)\ge1/(2-a)>1/2$. This gives the stated threshold, even against an adversarial choice of the hidden profile.

For $d=40$, $w=128$ the first possible budget is **106**. The worst bright probability for this experiment is $0.001203818332$ and the one-shot success guarantee is $0.500301135839$. With independent fresh attempts, declaring zero if any trial is bright and a turn otherwise makes the ideal worst error at most $(1-a)^r$ after $r$ trials. This uses fresh launches. False bright events would require a different design.

[The counting program](turns.py) enumerates small words directly. For larger sizes it partitions a word into successive groups of lengths $1,m-1,1,m-1$. For negative counts $u,v,s,m-u-v-s$ in these groups, the two counts are $u+v,v+s$. The class size is $\binom{m-1}v\binom{m-1}{m-u-v-s}$. The 254 possible classes at width 128 account for all $\binom{128}{64}$ balanced words. Only four words attain the minimum in this example. [The formal file](Profile.lean) checks the elementary count and decision inequalities, including the two overlapping windows. It also checks a separate first-disagreement criterion for a known orientation.

## A fixed pair has a calculable accuracy curve

For the two profiles used in the impossibility proof, first remove the known shape of the returning profile from both hypotheses. The unknown constant phase can remain. On accessible sites the difference begins at $d'=d+m$ and rises at twice the former rate. Up to the first perfect tests the reader sees a strip of effective width $w'=w/2$. Both the upper bound and witnesses in [Local](Local.md) apply. A known common position-dependent phase is a local operation, and on the witnessing paths even a final adjustment of the control phase suffices.

| Query budget with $d=40$, $w=128$ | Calibrated success | Unknown-phase success |
|---|---:|---:|
| 105 | 50% | 50% |
| 106 | 54.90% | 52.45% |
| 112 | 100% | 85.36% |
| 116 | 100% | 100% |

These last two perfect times apply to this specified pair. Choosing one fixed alternative makes a different experiment from recognizing all balanced sign arrangements. If the promises are removed entirely, a remote alteration can again defeat the inference.
