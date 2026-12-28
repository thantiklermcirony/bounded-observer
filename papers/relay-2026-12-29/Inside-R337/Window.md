# A two-label version and its timing cost

[Full apparatus](Inside.md) · [Extra ports](Guards.md) · [Rational bounds](bounds.py) · [Simulation](pulse.py)

A short register is possible if we know when to look. We give an explicit internal clock option and count its inconclusive outcomes. The inputs, spatial contacts and four groups of registers remain unchanged.

Take $d=2$, so $J$ simply exchanges the two labels. Increase $\epsilon$ to $10^{-4}$. Let $\theta=\epsilon t/54$. One period now has duration $T_s=54\pi/\epsilon$, about 1.70 million vertex hopping time units. The effective primary mark probability at $R=1$ is $\sin^2\theta$. In this version **every** exchange flips the memory.

## Error estimates

Use the proof of [Inside](Inside.md). With two labels the contact norm is $`\|u\|<1.54`$. Near a resonance the norm outside the retained subspace is below $3.5\epsilon$ by the $1/2$ separation. For the primary it is below $2.23\epsilon$. Each extra port has zero overlap with the top tone, so at equality its entire marked norm is below $3.5\epsilon$.

For a primary and its matching extra port near a lower resonance, the norm of $PV$ is at most $0.41$. Indeed its two nonzero output rows have disjoint input blocks. Their norms are $`\|u\|/9`$ and the length of the projection of $u$ onto that positive face tone. For either contact this second length is at most $\sqrt{6/36}$ by the matched weights. At equality the primary has $`\|PV\|=1/6`$.

Consequently, through the entire first period the amplitude comparison errors are bounded by

$$
\delta_s=54\pi(0.41)(3.5)\epsilon<0.0244,\qquad
\delta_0=54\pi(1/6)(2.23)\epsilon<0.00631
$$

for the matched lower-tone pair and for the primary at equality respectively. These bounds include the effects of all other accessible energies.

For a lower-tone false resonance $p-p'\le4\delta_s+2(3.5\epsilon)^2<0.098$. Applying the arithmetic-geometric mean inequality to $p$ and $1-p'$ bounds the probability that all four groups incorrectly pass by $0.549^8<0.0083$ at every time. Far from the four resonances the energy-residual estimate alone bounds a primary mark by $[(1.54)(10/9)100\epsilon]^2<0.0003$.

At equality, if $|\theta-\pi/2|\le0.04$, the combined error is at most

$$
4[(0.04+\delta_0)^2+(2.23\epsilon)^2]+12(3.5\epsilon)^2<0.0086 .
$$

This interval is 43200 time units wide, centred at about 848230. The shorter period has a cost. Inspecting at a random time over the whole period with the original rule no longer gives the same guarantee.

## Reading the clock from within

Supply a 64-level reference $M=64$ with energies $2m\epsilon/54$ for $m=0,\ldots,M-1$. Its normalized launch amplitudes are

$$
a_m=\sqrt{\frac2{M+1}}\sin\frac{(m+1)\pi}{M+1}.
$$

Choose one common time uniformly in $[0,T_s]$ and read every register together with the reference in its discrete Fourier basis. Keep the binary answer when the clock label is $M/2$, and report **inconclusive** on all other clock labels. This uses no knowledge of $R$. The probability of the central label at phase $\theta$ is

$$
w(\theta)=\frac1M\left|\sum_m (-1)^m a_m e^{-2im\theta}\right|^2 .
$$

Its average is $1/M$ exactly. By orthogonality the conditional mean of $\cos^2\theta$ given that label is $(1-\sum_m a_ma_{m+1})/2$ with zero endpoint extension. The sine recurrence makes the sum $\cos(\pi/(M+1))$. The root-mean-square ideal blank amplitude is therefore $\sin(\pi/130)<0.0242$.

At equality, the same mean-square argument as before bounds the conditional error by $4[(0.0242+\delta_0)^2+(2.23\epsilon)^2]+12(3.5\epsilon)^2<0.0038$. The false-acceptance bounds hold pointwise, hence after conditioning too. This version makes an informative decision on just **one launch in 64 on average**. Repeating until success would require fresh clocks and preparations, independent sampling times and a stopping mechanism. There is no assumption of free repetition.

The finite Fourier reference uses a familiar sine state from [Berry and Wiseman's phase estimation work](https://arxiv.org/abs/quant-ph/0009117). The long-register construction is related to [Vinet and Zhedanov's orthogonal-polynomial method](https://arxiv.org/abs/1110.6474). The derivations here use the specified apparatus and a different decision task. We make no priority claim for these tools.
