# Reading the patch with a finite number of ticks

**R465 · Daniel John Murray · Written calculation for review**

[Patch theorem](First.md) · [Test program](energy.py) · [Transcript](energy.txt)

A direct stiffness meter can be replaced by an integer-tick amplitude experiment. Assume the twisted positive vertex stiffness $`L_\theta=C_\theta^*C_\theta`$ has all frequencies in $[0,\Omega]$ for a known $\Omega<\pi$ uniformly over the twists used. The vertex-edge generator is the block matrix with lower block $C_\theta$, upper block $`C_\theta^*`$ and zeros on the diagonal. A normalized patch launch $f$ has vertex return amplitude
$$
 a_\ell=\langle f,\cos(\ell\sqrt{L_\theta}) f\rangle.
$$
Use a stationary orthogonal reference under the same step, including its phase, or an explicitly calibrated coherent reference. Recombining plus and minus superpositions as in [R464](../Draft-R464/Finite.md) gives a score in $[-1,1]$ with mean $a_\ell$. A spatially constant dark state need not survive twisting. The reference must actually be supplied. The $d$ internal labels are sampled uniformly.

## A random schedule of bounded length

Given an integer cap $J\ge1$, define
$$
 b_j=\frac{2\cdot4^j}{j^2\binom{2j}{j}},\qquad q=\sin^2(\Omega/2).
$$
Choose $j=1,\ldots,J$ with respective probabilities $b_j/\pi^2$. With the remaining probability output zero immediately. Conditional on $j$, draw $k$ from a fair binomial with $2j$ tosses and use $\ell=|k-j|$ ticks. Return $\pi^2(-1)^\ell$ times the score. At $\ell=0$ the score is one. Use the same protocol at zero twist and subtract the two readings on independent launches.

To verify the rule, write $y=\sin^2(\omega/2)$. The power series
$$
 \omega^2=4\arcsin^2\sqrt y=\sum_{j\ge1} b_j y^j,\qquad 0\le\omega\le\pi,
$$
follows by substituting $g(x)=4\arcsin^2 x$ in $(1-x^2)g''-xg'=8$ with $g(0)=g'(0)=0$. The initial coefficient is four and $b_{j+1}/b_j=2j^2/((j+1)(2j+1))$. Nonnegative coefficients and continuity up to one imply $\sum b_j=\pi^2$. The binomial formula gives
$$
 y^j=4^{-j}\sum_{k=0}^{2j}\binom{2j}{k}(-1)^{k-j}\cos((k-j)\omega).
$$
Thus the expected reading at each twist equals the truncated power series averaged over the launch spectral measure. The true mean energy exceeds this expectation by between zero and $\pi^2 q^{J+1}$. Both errors have the same sign, so **the difference has bias at most $\pi^2 q^{J+1}$**, with no factor two.

For $n$ independent pairs the reported differences are in $[-2\pi^2,2\pi^2]$. With probability at least $1-\beta$ their sample mean is within
$$
 \pi^2 q^{J+1}+2\pi^2\sqrt{2\log(2/\beta)/n}
$$
of the desired contrast by Hoeffding. This also applies to its uniform twist mean if the twist is independently randomized per pair. If the two schedules and outcomes are independent across both settings, applying the bound directly to all $2n$ scores improves the sampling term by a factor of $1/\sqrt2$. This schedule assumes the experimenter can choose and stop a finite number of uses. It prices at most $2J$ ticks per pair. It does not give an autonomous random controller for free.

Without a frequency promise, even a single scalar frequency and its alias $2\pi-\omega$ cannot be separated by these readings. With a band promise the protocol approximates the **values** of the contrast. The invisible long-link example in [First](First.md) still blocks a uniform acoustic guarantee from finitely accurate values. The remaining problem is access to the winding moment or some independently justified tail control.
