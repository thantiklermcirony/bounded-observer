# The observer's experiment

**R250 · What a quiet detector can certify**

[Guide](README.md) · [Return theorem](Return.md) · [Bench simulation](bench.py) · [Finite bounds](bounds.txt) · [Resolution checks](resolution.txt)

## 1 · Start with two steps

Use two visible modes, fresh blocks $K=(I+S_2)/2$ and $`K^*`$, and $D$ hidden modes. Randomise uniformly over step and input port. Send each visible output after the initial crossing to its own blank dump. On a first-step launch the detector counts any visible output after the second crossing. A second-step launch cannot return, so it contributes zero. Include all starts in the denominator. As a more efficient separate design, use only first-step launches and double the predicted return probabilities. Do not mix the denominators.

The nonzero eigenvalues of $`B_0B_0^*`$ and $`A_1^*A_1`$ are $p=(5-\sqrt5)/8$ and $q=(5+\sqrt5)/8$. The unconditional return is $`\mathrm{tr}(A_1^*A_1 B_0B_0^*)/4`$.

* With two hidden dimensions, the squared basis overlaps have the form $(a,1-a)$ and $(1-a,a)$ in their two rows. The trace is $2pq+a(p-q)^2$. Exchanging the axes gives the minimum.
* With three hidden dimensions the support planes intersect in at least a line. The sum of the squared overlaps is at least one and each weight product is at least $p^2$. Share only the weak axis and take the two strong axes mutually orthogonal to attain $p^2$.
* With four hidden dimensions use disjoint supports. The minimum is zero.

| Maximum hidden dimension tested | Minimum return per uniform trial | Fixed independent trials with no returns to reject this maximum at 5% |
|---:|---:|---:|
| 2 | $`5/32=15.625\%`$ | 18 |
| 3 | $`p^2/4\approx2.98411\%`$ | 99 |
| 4 | 0 | No finite count |

The [bench check](bench.txt) evolves the entire small apparatus by a time-independent Hamiltonian. In the first-start branch there are three clock positions. A unitary $U$ on the device followed by a swap of the visible modes with two blank dump modes gives the first edge $E_0$. The second edge $E_1$ applies the next unitary and leaves the dump alone. Couple consecutive clock positions by $-E_j$ and their adjoints. The invariant three-position path has eigenvalues $0,\pm\sqrt2$, transferring the launch to $-E_1 E_0$ at $\pi/\sqrt2$. The result is read at that time. Detection can sum over two visible modes. The late start contributes a known zero to this statistic. The simulation checks the first branch and accounts for the late one by its exact weight.

A longer reversible tester can route each visible output into a distinct empty bank of $W$ paths and propagate earlier banks untouched. The first bank is a miss, all later banks are returns, and the residual hidden branch is a miss. Orthogonal banks preserve the first-detection times. Up to $nW$ extra dump modes suffice per run alongside the device, before counting a clock, routing, launch and terminal readout. Test equipment must not act as an uncounted memory available to the device. This test needs access to the forward maps. Observing an arbitrary static R249 wave at successive laboratory times generally implements a different process.

## 2 · Larger example and statistical meaning

For a fixed device, identical resets, uniform independent settings and an ideal detector, the probability of no returns in $m$ independent trials is $(1-R)^m$. A hypothesised upper capacity $D$ is rejected on silence when $(1-L_D)^m\le 0.05$. This is a one-sided frequentist test. Plan $m$ before acquiring observations. Repeatedly checking and stopping when a result looks compelling needs its own error control.

| Planned trials, all silent | Lower 95% bound on final hidden dimension in the 256-by-269 model |
|---:|---:|
| 5 | 3,458 |
| 100 | 39,896 |
| 1,000 | 51,348 |
| 10,000 | 58,022 |
| 1,000,000 | 64,659 |

These are conditional predictions for prospective experiments. No such sample is reported. The [interval calculation](bounds.py) certifies the adjacent decisions. Its last column also gives a conservative lower count for the R249 layout if the original preparation is retained, all flight layers contain $W$ visible modes, and after flight the full isometric layer dimension persists to layer 2308. It counts the final hidden dimension only from the last flight layer onward.

For example, even with arbitrary hidden rotations, 538 hidden modes give return probability at least 49.31168%. Five independent quiet trials then have probability under 3.35%. The [particular local device](monitor.txt) gives 49.34726% returns in computation. Seeing returns alone gives no upper bound on total space. An arbitrarily large machine can leave extra modes idle.

## 3 · Calibration without measuring phase

The absolute one-step transition probabilities for the clipped pattern determine the singular values. Put input and output ports on opposite sides of the bipartite graph. Its nonzero edges form a path. Starting at one end, choose row and column phases successively to remove every entry phase. No loop can obstruct this. Different steps may use different phases because the lower bound uses only their individual spectra.

For an imperfect calibration let $p_{j,uv}$ be the actual one-step visible probabilities and $p^0_{j,uv}$ the ideal ones. Define

$$
 \epsilon^2=\frac1{nW}\sum_{j,u,v}(\sqrt{p_{j,uv}}-\sqrt{p^0_{j,uv}})^2 .
$$

Then a conservative bound is $R\ge\max(0,L_D^0-2\epsilon)$, where $L_D^0$ uses the ideal clipped data. Here and below test a budget $D\ge W$. Extra unobserved channels are part of the tested capacity.

**Proof.** For $`0<z<1`$ let $g(z)=1-z+z\log z$ and define

$$
 \phi_z(u)=1-\max(u,z)+z\log\max(u,z),\qquad 0\le u\le1 .
$$

For the actual squared singular values $u_i$ of all visible blocks,

$$
 NR\ \ge\ \sum_i \phi_z(u_i)-Dg(z).
$$

To see this, take $t=-\log z$. The function $h(v)=g(z)-f(v)+zv$ for $v>t$, extended by zero below $t$, is convex, with slope zero at the join. The [logarithmic majorization lemma](Return.md) gives $\sum h(x_i)\ge\sum h(b_i)$ by convexity. Equivalently this follows by integrating the prefix bounds for positive parts. Since $f(x)\le g(z)+zx-h(x)$, substitution and equality of log totals give the display. For the ideal data equality with the lower envelope occurs at $z=e^{-\theta}$ since every filled entry is at least $\theta$. This representation also proves monotonicity in $D$, by taking the supremum over $z$ including the zero floor. Zero or unit singular values in actual blocks follow by continuity, perturbing paired singular values of the unitary completion into the open interval and taking limits at fixed $z$.

The derivative of $\phi_z$ lies between $-1$ and zero. For each actual block compare it with the ideal magnitudes bearing the actual entry phases, choosing arbitrary phases at zeros. The path argument preserves the ideal spectrum. The squared differences of corresponding singular values sum to at most the squared Frobenius distance. Indeed expanding the latter reduces this inequality to the real trace product being at most the sorted singular-value dot product. In singular bases bound the paired absolute overlap products by the average of the two squared overlaps. Both overlap-square matrices are doubly stochastic, so rearrangement proves the claim. Squaring singular values costs at most a factor of two in absolute difference. Cauchy–Schwarz over $N$ entries gives the stated $2\epsilon$ bound.

If independent end-to-end calibration guarantees a probability of recording at least $\eta$ for every genuine return, use $\eta\max(0,L_D^0-2\epsilon)$ in the test. This assumes the tester still implements the same monitored evolution. A missed projection that changes later device dynamics needs a new model. Uncertainty in calibration must be incorporated into the error budget. No finite sample here estimates $\epsilon$ or $\eta$.

## 4 · Why the last few dimensions become hard to see

For general clipped width $W$, let the step count grow first at fixed hidden fraction $D/(nW)=1-\delta$ up to integer rounding, then let $W$ grow. The unrestricted lower envelope is attainable in this limit even without the special finite construction.

For each singular direction give it its own $d_i$ slots. For $1\le d_i\le n$ one can flatten its $n$ identical additive losses onto $d_i$ axes. Use the first $d_i$ rows of the unitary Fourier matrix of size $n$, rescale the columns to unit length and multiply each column projection by $b_i$. Their sum is $(nb_i/d_i)I$. The [spectral correspondence](Sharp.md) gives the products. The ideal fractional allocations are $n\min(1,b_i/\theta)$. Rounding to integers summing to $D$ with a minimum of one costs at most $2W$ in total absolute deviation for $D\ge W$. First round down, promote zeros and then adjust by single units in the required direction. The derivative of $`d\,f(nb_i/d)`$ lies in $[0,1]$. Consequently the achievable return is within $2/n$ of the bound. This argument allows arbitrary rotations.

In the continuum of mode indices $u\in(0,1)$ write $b(u)=-2\log\cos(\pi u/2)$ and set $\theta=b(a)$ at the weak fraction $a$. The sums involving only $u\le a$ converge by ordinary Riemann integration. For $0<\delta<1$ the cutoff is unique by monotonicity. The limiting minimum satisfies

```math
 \delta=\int_0^a (1-b(u)/\theta)\,du,\qquad
 R_*=\int_0^a\left[f(b(u))-\frac{b(u)}{\theta} f(\theta)\right]du.
```

Near zero $b(u)=cu^2+O(u^4)$ with $c=\pi^2/4$. Thus $\delta=2a/3+O(a^3)$. The linear terms in $f$ cancel. The leading integral is $`\tfrac12\int_0^a c^2 u^2(a^2-u^2)\,du=c^2a^5/15`$. Hence

```math
 \boxed{\displaystyle R_*=\frac{81\pi^4}{2560}\,\delta^5+O(\delta^7).}
```

At fixed confidence, halving a small missing fraction therefore requires about **32 times as many silent trials** in this limiting experiment. The order of limits matters. This is a property of the clipped spectrum and the chosen settings. It does not predict a universal fifth power in spacetime. [Quadrature check](resolution.txt).

## 5 · How to challenge the model

Predeclare dimensions, the two-step matrices, a reset check, random launch settings and the trial count. Verify the full visible transition table, including the nominally zero entries, and audit all unobserved ports. Include a known returning device as a positive control and independent fresh outputs as a negative control. Report every trial, including immediate visible exits and late starts. A statistically significant deficit of detected returns challenges the joint assumptions on dimension, isolation, calibration, monitoring and reset. Passing the test cannot distinguish the Bounded Observer interpretation from ordinary finite unitary mechanics using the same apparatus.
