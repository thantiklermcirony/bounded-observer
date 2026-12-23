# When an accumulated reading loses the signal

**R72 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [One-sided repair](../Cone/README.md) · [Original comparison](../../R71/Signal/Robust.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Station.lean) · [Compiler](Lean-log.txt)

A receiver can be sensitive to the right physical variable and still discard the very information it needs. This experiment tests the two-region comparison from R71 on a wave arriving from both sides. We find two exact collisions in the classical scalar reading. That failure motivated the [first-arrival experiment](../Cone/README.md).

## A pair of quiet neighbours helps. Four can defeat this reading.

Use the [64-site equations](../Cone/README.md) with two mirror ramps, $`\phi_i=h\,\mathrm{sgn}(i)\max(0,|i|-b)`$ and seam twist $(64-2b)h$. Take the same uniform radial data, $v\in[5.94,6.06]$ and the same $z$ band. The angle at the center remains zero by reflection. The radial response integrates the entire window instead of extracting the first change. Define

$$
P_R(x)=16(x/R)^4(1-(x/R)^2)^2\quad (|x|\le R),
\qquad P_R(x)=0\quad (|x|>R),
$$
$$
C=\sum_{n=0}^{16} zc_n(h/t_n)[P_{1.3}(u_n)/2-P_{0.65}(u_n)]
$$

where $u_n$ is the central radius. This is a classical measurement functional evaluated at the undriven centers.

| Quiet radius | $q=+1$ | $q=0$ | $q=-1$ | $q=-2$ |
|---|---:|---:|---:|---:|
| 2, enclosures for $10^6C$ | 377–448 | 474–541 | 599–663 | 761–822 |
| 3, enclosures for $10^6C$ | 341–410.3 | 413.1–479 | 505–568 | 623–682 |
| 4, endpoint values rounded | 299.77 → 370.00 | 351.22 → 418.44 | 416.09 → 479.85 | 497.40 → 557.36 |

At $b=4$ both $+1$ and $0$ attain 360 and both $0$ and $-1$ attain 417 by continuity in speed, at each fixed allowed $z$. These are existence statements from strict inequalities at the endpoints. No monotonicity is needed. With either pair at an identical reading a randomized classifier using only that real number has error at least $1/2$ on at least one input. This obstruction is specific to the stated scalar. It places no such bound on a device that reads the full trajectory or its fluctuations.

## Why the numerical enclosure works

The [script](check.py) uses ball arithmetic with 720-bit coefficients and polynomials in $\xi=(v-6)/0.06$. It propagates the degree-127 Taylor jets of the **unclipped** classical updates. Real trajectories stay in the regular chart. The initial data extend homogeneously outside the ramp corner. At tick $n$ the sites $i\ge b+1+n$ still have the helical form up to the seam. This follows by induction because both neighbours of the next unchanged site were previously helical. The code includes a representative in that region, continues angles by constant increments, and reflects across the receiver with odd angular fields and momenta. The two corners do not approach the seam during this run.

### Uniform residual for each step

For fixed $z$ take the exact formal polynomials enclosed by the balls. On $|\xi|\le16$ the sum of absolute coefficients weighted by $16^j$ is checked below 10 for every field, momentum and intermediate polynomial used. One further translated neighbour costs at most $h$. To bound truncation use the **residuals** of the kick equations and the two multiplied drift equations

$$
S(w)^3(J-P)-rL^2 S'(w),\qquad
S(w)^2(\Phi-\phi)-rL .
$$

Radial half-drifts are linear and exact in the jet. All residuals are entire in $\xi$ using the analytic sine, linear and hyperbolic functions, even when the complex continuation would be outside the physical chart. Their first 128 coefficients vanish by formal construction. They are bounded by $10^{28}$ on the disk by $|S|,|S'|\le e^{15}$, the trigonometric factors at angle differences bounded by $e^{22}$, and $B<81$. Cauchy's coefficient estimate and the geometric series bound a residual by $2\cdot10^{28}/16^{128}$ on the real unit interval. This avoids assuming that the full nonlinear solution is analytic on the large disk. Only residuals of polynomials need this property.

For the real comparison, use the slightly enlarged chart $`0.13<u,w<1.55`$, $|\Delta\phi|<0.03$, $|L|<1.21$. Here $S>0.129$, $S<4$, $|S'|\le5$, $|S''|\le8$, $r<0.016$. Division of the two multiplied residuals costs less than $10^3$. For clarity about amplification, in maximum norm the derivatives of $P,L$ with respect to the incoming row have bounds 530 and 5400 from the two link derivatives in [the tangent calculation](../Cone/Quantum.md). Thus the bound for $w$ is 6. For $S'/S^3$ and its derivative use 2400 and $3\cdot10^5$. The bounds for $J,\Phi,U$ are then below $10^6$. Introduce the kick and drift residuals at their own stages. With fixed inputs the error from a common raw residual $\eta$ in $P,L$ propagates first to $w$ by at most $0.008\eta$, then to $J$ by at most

$$
[1+0.016(1.21^2\cdot3\cdot10^5\cdot0.008+2\cdot1.21\cdot2400)+1000]\eta.
$$

The analogous angular bound is below $10^4\eta$ as well. Thus each full step has error at most $10^6$ times the previous row error plus $10^4\eta$. The [Lean bound](Station.lean) and code give less than $10^{-20}$ through 17 steps, covering the retained kicks and intermediate quantities. The real chart checks with $10^{-16}$ padding on the smaller domain ($0.14$ to $1.54$, differences below $0.025$, angular momentum below $1.2$) justify the enlarged-domain induction. Ignore the final unused drift. This is an independent classical model. The clipping in the quantum chapter is unnecessary here.

### Enclosing the reported quantity

For the real unit interval the sum of the absolute omitted coefficients bounds the tail after the twelfth coefficient, separately for each central polynomial and its derivative. On each speed cell the script evaluates the comparison at its midpoint and adds a mean-value bound using the derivative of the **polynomial trajectory's** comparison over the cell. The compact responses are continuously differentiable, with derivative intervals joined to zero on crossings. The resulting bound is widened by $10^{-9}$ in millionths. This covers the true-trajectory error using the pulse-combination Lipschitz bound 33 and total weight below 0.27. There is no derivative assumption on the approximation error. The tangent diagnostics start with component bounds $(1,1,8,2)$ and cover the 16 full updates, excluding the final kick. They do not enter the collision argument.
