# Two integers and no saved timestamps

**Daniel John Murray · Bounded Observer R433 · 30 December 2026 · Written corollary for review**

[Guide](README.md) · [Prediction bound and path sampler](Paths.md) · [Check](walk.py) · [Output](walk.txt)

The first path sampler retains a real weight for each trial until it has been added. A change to the distribution removes even that requirement. Fix $`0<q=2Jh<1`$ and put
$$
 C=\sum_{d=0}^\infty \frac{q^d}{d+1}=\frac{-\log(1-q)}q .
$$

Choose the initial singleton uniformly. Draw the path depth $d$ with probability $q^d/[(d+1)C]$. Use the same anticommuting steps, signs and early stops as in [Paths](Paths.md). On survival, draw the wait with density
$$
 p(t\mid d)=\frac{d+1}{h}(t/h)^d,\qquad 0\le t\le h.
$$
This is the distribution of the **last of $d+1$ independent uniform alarms** started together. It requires no readout of the value of $t$. The state must evolve without being disturbed by earlier alarms.

Record $Y=0$ on a dead path and otherwise the signed measurement $Y=\pm1$. The mean score is $1-C\mathbb EY$. Indeed the joint probability density of depth and delay, multiplied by $C$, is $q^d(t/h)^d/h$. This is precisely the coefficient in the unbiasedness proof of Paths, including the original uniform averaging measure. Thus the same $\bar q$ controls every prediction. The waits are deliberately coupled to the chosen depth, with the required conditional law independent of the system.

A preselected test needs the number $N$ of scheduled trials and the signed sum $S=\sum Y$. Both merge by integer addition. The estimate is $1-CS/N$. If $N$ is fixed in advance the signed sum alone is enough at the end. With a known maximum $`N_*`$, two registers of $`\lceil\log_2(N_*+1)\rceil`$ and $`\lceil\log_2(2N_*+1)\rceil`$ bits suffice. This ignores the temporary work to draw a path, time it, implement the setting and compute the final comparison. The model, normalization, calibration and protocol version must stay associated with the totals. Two observers using different proposals cannot in general add these records.

## The tradeoff

Both $|CY|\le C$ and $\mathbb E(d+1)=1/[(1-q)C]$ hold. The expected number of occupied parity sites and the mean number of uniform alarms are each at most this latter value. At $q=1/2$ we have $C=2\log 2$ and both means are at most $1/\log 2$, about **1.443**. Some settings still involve many sites. Conditional on survival the mean need not obey that bound.

Among schemes using the same path probabilities and compensating each depth-time contribution separately by a nonnegative importance weight, this constant bound is optimal before any early stop is used. For a proposal distribution $p(d,t)$ the required weight is $`q^d(t/h)^d/[h\,p(d,t)]`$. Its mean is $C$, so its supremum is at least $C$. The stated joint distribution makes the weight constant. This is a limited comparison between samplers, with no lower bound on the cost of general physics experiments.

The two-sided range estimate of Paths now applies with $B=C$. Group all depths above $D$ into a single stopped outcome to cap the number of steps. There is no need to sample a very large integer and discard it. The bias is at most $q^{D+1}/[(D+2)(1-q)]$. An error $\beta$ in total variation of the setting and conditional wait law costs at most $2C\beta$ in the score when the actual device is fixed across trials. If alarms are implemented separately with error at most $\gamma$ each, independent of the model, union coupling bounds the waiting contribution by $2\gamma/(1-q)$ using the expected count. Approximate discrete sampling times alone do not approach a continuous distribution in total variation.

## A numerical target

For ten spins, a prediction horizon equal to one window and error at most $0.1$ on normalized trace responses, the sharp conversion in Paths gives $\theta=1/9000$. At $q=1/2$ the conservative sufficient count $8C^2\log(40)/\theta^2$ is about **4.59 billion** ideal trials at 95% confidence. This is still a large number. At depth cap 12 the extra absolute bias is below 0.000018. It must be included separately or the trial count and acceptance threshold adjusted. [The numerical record](walk.txt) gives a capped example.

The score threshold in [R432](../Draft-R432/Pulse.md) and the response tolerance here refer to different statistics. Their raw trial counts do not measure a speedup. Here we allow rare longer parity preparations and a different clock contract. [The same calculation](walk.txt) compares both designs at a common prediction tolerance using their sufficient bounds. None of these counts is laboratory performance.

An implementation can forget nearly all of the history of a test precisely because it has committed to the future question. Keeping the signed total is sufficient for the stated interval. It may be useless if tomorrow's question is which link was wrong.
