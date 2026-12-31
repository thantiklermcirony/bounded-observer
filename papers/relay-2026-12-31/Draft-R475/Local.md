# Two separate readings have a different cost

**R475 · [Guide](README.md) · [General tradeoff](Order.md) · [Calculation](order.py) · [Transcript](order.txt)**

Can two ordinary single cells, read individually, replace the [joint exchange test](Main.md)? The following answer concerns **stationary total reflection** with one propagating channel and independent initial detector states. The finite ring can have transient amplitudes and the singlet preparation is correlated. Neither satisfies all the assumptions of this separate result.

## The cost for one cell in front

Use a free lead and the positive spin sector. The leftmost detector has one signed cell with settings $+$ and $-$ and the [same cosine](Root.md) $2/3$. After it may come an arbitrary finite lossless second detector and a binary source terminating in total reflection. There is no extra scatterer before the first detector. Free propagation before it is allowed.

Write $E=2\sin(k/2)$, $`0<k<\pi`$, $B=4/3$, $d=\sqrt5/3$, $L=7/3-E^2$. The travelling basis is $Q=(v,\bar v)$ with $v=(1,-E/2+i\cos(k/2))^t$. To compare the two left settings at fixed termination, use the relative transfer $C=T_+^{-1}T_-$. The reason for the order is that the reflection map takes an **output** reflection and works back to the input. By direct multiplication,

```math
 C=\frac1{B^2}
 \begin{pmatrix}L+(E+d)^2&-2dL\\-2d&L+(E-d)^2\end{pmatrix}.
```

The first diagonal entry of $Q^{-1}CQ$ is
$$
 \alpha=\frac{13}{8}-\frac{i\sqrt5}{4\cos(k/2)},\qquad
 |\alpha|^2=\frac{169}{64}+\frac{5}{16\cos^2(k/2)}.
$$
One check uses $`\mathrm{tr}\,C=2\mathrm{Re}\,\alpha`$ and $\mathrm{tr}(T_0 C)=2\mathrm{Re}(e^{ik}\alpha)$. Exchanging the settings conjugates this entry. An empty lead before the detector changes only the reference angle.

In the notation of [the two-reader theorem](Order.md), $K=(|\alpha|+\sqrt{|\alpha|^2-1})^2$, so $(K+1)^2=4K|\alpha|^2$. Throughout $`0<k\le\pi/2`$ we have $|\alpha|^2\le209/64$. Consequently $K<11$ and

```math
 \boxed{\min(P_L,P_R)\ <\ 121/122\ \approx 99.1803\%.}
```

Indeed $K^2/(1+K^2)$ is increasing. The constant can be improved by inserting the exact expression for $K$. The same uniform ceiling holds for a mixture supported in the indicated band when the orthogonal outgoing frequencies are discarded, by the convexity argument in [section 5](Order.md). The bound controls the worse **marginal** success. The probability of both being right is no greater.

## Why the ceiling is conditional

A block of sites controlled as one logical detector can implement a larger change of the reflection phase. [The explicit five-site blocks](Order.md) already attain about 99.8467% each at one frequency, with additional control of the source and mirror phases. Near the band edge the single-cell estimate itself is no longer uniform. No universal upper bound below one is claimed for all apparatus sizes, frequencies or detector preparations.

The detector in [the finite experiment](Finite.md) is an entangled pair before scattering. It stores **one** answer in a joint observable. It gives almost no information to either individual cell. That is consistent with the serial bound, which prices two independent local readings. A separate reader that measures the pair and then writes the result to two new registers would supply further couplings, fresh memory and time.

The [numerical checks](order.txt) sample the transfer identity, pure and mixed product preparations, the limiting tradeoff and the explicit block design. [Selected Lean statements](Relation.lean) cover scalar steps in the proof. The transfer reduction and optimization over detector states are written arguments.
