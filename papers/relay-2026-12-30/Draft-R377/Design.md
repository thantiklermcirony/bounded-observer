# A test that uses just two recorded signs at a time

**Prospective protocol · All error estimates are conditional mathematical bounds. No hardware data were used.**

[Paper](Arrow.pdf) · [Reversal proof](Path.md) · [Power calculation](power.py) · [Exact bounds](power.txt) · [Independent approximation](split.py) · [Comparison](split.txt) · [Calculator](score.py) · [Synthetic examples](score.txt)

## Fix the comparison in advance

1. The null is any stationary finite reversible classical Markov jump device with **even** hidden states, with every counted channel reversing to a counted channel of the same binary label. Unmarked channels are allowed. See [Path.md](Path.md) for the precise sampling assumptions. Independently verify these properties of the proposed class. Channel reversal does not follow from naming two readings plus and minus.
2. The alternative used to calculate power is the four-site stationary ring. Sites in order are labelled $0,0,1,1$. Step clockwise with probability $9/10$, otherwise anticlockwise, at independent constant-rate Poisson events. Report the new site's label with independent correctness probability $9/10$ on each jump. Start in uniform phase. Even under the null the state count, rates and waiting times need not be known.
3. Select a stationary typical counted event as the start, then retain **4,001 consecutive binary marks**. A randomly chosen time followed by its next event can bias the initial sample. A separate control channel should record microscopic state and transition information, withheld from forecasting. If the intended apparatus cannot justify the start and channel assumptions the error bound cannot be applied as stated.
4. Use a fair first prediction. Thereafter predict the opposite of the penultimate bit with probability $881/1250$. For current bit $i$, next bit $j$ and forecast probability $a$ for one, add $`1_{\{i\ne j\}}-2(j-a)^2`$ to $S$. No fitting, trimming, early termination or replacement of the starting point.
5. **Reject the null at $S\ge200$.** Failure to reject does not establish that the device is reversible. Rejection leaves many nonreversible mechanisms and protocol failures possible. Reveal the independent control channel after scoring to check assumptions.

The independent theoretical error bounds below use a fixed plan. The synthetic output illustrates use of the score. It is not independent evidence for this plan or a fitted physical effect.

## Two estimates of error

With $n=4000$, $s=1/20$, the path log ratio is identically zero under the null. The sharp reference moment in [Path.md](Path.md) at tilt $s/(1+s)$ gives
$$
 \Pr_0(S_n\ge ns)\le e^{-ns^2/[2(1+s)]}<0.00856 .
$$
This choice of tilt simplifies arithmetic. Optimizing it lowers the bound further.

Under the alternative retain the triple of hidden site, penultimate bit and current bit. After startup there are 16 possibilities. From $(x,h,i)$ choose the new site $y$ and new bit $j$ with the stated probabilities and go to $(y,i,j)$. Multiply each transition weight by $\exp(\lambda(s-A))$, with $\lambda=1/12$ and $A$ the score increment. The first step uses a special empty penultimate slot and a fair forecast. The initial site is uniform and the initial mark has the specified error. Summing the resulting weights over all terminal states gives

```math
 \Pr_{\rm ring}(S_n<ns)\le
 \mathbb E_{\rm ring} e^{\lambda(ns-S_n)}<0.001166.
```

Thus the guaranteed power against this specific alternative exceeds 99.88%. This calculation does not estimate a probability that the programme itself is true.

The [integer calculation](power.py) replaces each exponential $e^u$ by the upper bound $(1-u/16384)^{-16384}$, then rounds upward to a multiple of $10^{-24}$. It also rounds every updated state weight upward. All entries are nonnegative. The inequality follows from $-\log(1-v)\ge v$ for $v<1$. The printed numerators certify the bounds without trusting displayed decimal precision. [An independent floating calculation](split.py) uses a dense matrix power and the true exponential. The two estimates agree within 0.1% relative error at both 4,000 and 8,000 transitions. A coarser approximation with divisor 4,096 was conservative but missed that numerical accuracy goal, so the divisor was increased.

## Run the calculator

Run `python -B score.py record.txt` on an ASCII file containing only zeros, ones and optional whitespace. Use 4,001 marks for the planned paper test. No file argument runs the synthetic examples. The calculator cannot check the physical setup or timing of the predictions. The paper rule is displayed for its designated record length, even labels and a single horizon. Its threshold is fixed independently of the other calculator settings.

* The **paired balance test** checks a more general null than even-state reversibility. It allows irreversible hidden currents. The weaker exponential estimate in [Classical.md](Classical.md) applies with unknown unmarked motion. This test can fail to reject on a sequence which rejects the narrower reversible class.
* The **path limit** uses a predeclared mixture of nine tilts. It is a lower confidence limit for the actual path log ratio under [Path.md](Path.md). The reversible comparison permits the stronger estimate even with unmarked dynamics. Negative limits are retained. This same limit is printed whether or not the direct test uses the stronger no-motion assumption.
* `--every` asserts all jumps are counted for the balance test. `--flip` sets the reversal involution to exchange the two labels. `--inspect` spends error over all prefixes of the same run from the fixed start. `--level 0.05` chooses the error level of each reported statistical procedure separately. Choose one target in advance or split the total error budget if making simultaneous claims.

All three calculations describe this model family. Unknown odd hidden degrees of freedom can defeat the interpretation. Local detailed balance and suitable channel resolution are further physical inputs for thermodynamic identification. No part of the protocol assumes spatial geometry.
