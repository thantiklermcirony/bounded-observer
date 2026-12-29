# When random times erase the signal

[R408 target](../Draft-R408/Reserve.md) · [R407 contrast](../Draft-R407/Contrast.md) · [Positive test](Interval.md) · [Hamiltonian calculation](oscillator.py) · [Output](oscillator.txt)

## A fixed size now suffices to hide a difference

The [R409 obstruction](../Draft-R409/Pulse.md) permits coherent interventions in a launch and increases the hidden dimension. Here the dimension is at most **80**. The experiment is narrower. Each fresh independent launch gives one channel call, at a chosen real age. A finite adaptive protocol may retain a quantum reference, have a private random seed, use finitely many classical outcomes per step and adapt times using those outcomes. Assume a finite tree conditional on the seed. No second contact within the same launch is allowed.

Let $\tau=\pi/60$, $t_j=(57+j)\tau$ for $j=0,1,2,3$. Set $a(t)=\cos^2(t/2)$ and $p_j(t) = |\sum_{l=0}^3 e^{-30il(t-t_j)}/4|^2$. For a density matrix $x$, use the channel
$$
 C_t(x)=a(t)x+(1-a(t))(I+r(t,x) Z)/2,
$$
$$
 r=.95p_0(t)+[v+.2\sin(\Omega t)]\sum_{j=1}^3p_j(t)\mathrm{Tr}(\sigma_j x),\qquad
 v=.95/\sqrt2,\quad(\sigma_1,\sigma_2,\sigma_3)=(X,Y,Z).
$$
The reference has $\Omega=0$. For the rivals take $\Omega=\pm120k$, integer $k\ge2$. Every original knot agrees exactly. Append a free qubit in the state $(e^{-i\Omega t},1)/\sqrt2$ to the 40-dimensional construction. Control the active gates by its two $Y$ eigenspaces, using fixed visibilities $v\pm.2$. Both are physical. The idle flag is unchanged. Conjugate the free generator by this fixed controlled unitary, which fixes the launch. Tracing out the extra qubit averages the two gates with weights $(1\pm\sin(\Omega t))/2$. Thus one time-independent Hamiltonian suffices for each rival. Its spectral width is $91+|\Omega|$.

**A full contrast remains.** Use the first knot and the two later readings at $t_1+\delta,t_2+\delta$ with $\delta=\pi/(2\Omega)$. Both shifts stay inside the test interval. The first Bloch length is $s=.95\sin^2(t_0/2)$. The classical bound for the mean of the two matching contrasts is $\sqrt{1-s^2/2}$. The rival achieves
$$
 (v+.2)(\cos(15\delta)\cos(30\delta))^2
 \frac{\sin^2((t_1+\delta)/2)+\sin^2((t_2+\delta)/2)}2.
$$
Each sine squared is at least $\sin^2((t_1-\pi/480)/2)$, and the two cosines are at least $\cos(\pi/32),\cos(\pi/16)$. This beats the bound by over .08. At $k=1$ the positive full shift fails, while half that shift works. [Numbers](timing.txt)

## The missing relation

Remove all calls at multiples of $\tau$ from consideration for this condition. Assume almost surely on every branch **no nonempty even subset of the remaining call times has a signed sum in $\tau\mathbb Z$**, each included time having coefficient $+1$ or $-1$. This holds, for example, for finitely many jointly absolutely continuous times, including fresh continuous jitters with conditional densities at every step.

**Claim.** For any such test, if a single rival is drawn uniformly over both signs and $2\le k\le N$ and used throughout, the accessible output converges in trace distance to the reference output as $N\to\infty$. Thus no test of that class has rejection probability uniformly above its reference rate by a fixed positive margin on every rival.

**Proof.** Fix a seed and a full branch. Its unnormalized output is multilinear in the channel calls, including when references persist. Expand each as the reference plus a fixed linear map times $\sin(\Omega t)$. A term with an odd number of differences cancels by the common sign. Each nonconstant even term is a sum of exponentials with phases $120k\sum_j\pm t_j$ using the selected call times. Their Cesàro averages vanish by the geometric series formula and the assumed exclusion. Knot terms vanish identically. Sum over the finite branches. Conditional output trace distance is bounded by one, so integration over the seed preserves the conclusion by dominated convergence. This concerns the mixture. It does not say every fixed rival approaches the reference in trace distance.

A repeated age can break the exclusion with two calls. If all non-knot pairs avoid both sum and difference congruences the first possible even relation has four terms. A relation alone need not detect anything. [Here is one that works](Interval.md).
