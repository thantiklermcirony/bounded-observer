# Reconstructing an encounter without logging its time or place

**Daniel John Murray · R269 · Mathematical draft**

*Dependency from R269. The new launch protocol is in [Delays](Delays.md).*

[Guide](README.md) · Two-tick result (R269, Tomography.md) · Resolution (R269, Resolution.md) · Independent geometry test (R269, Triangle.md) · Calculation (R269, scan.py)

The eight-setting result concerns the initial state of two signals in a very short experiment. Here we ask a different question. Can the same three outcomes tell us the distribution of **where and when** two signals first meet, even if the recorder keeps neither number?

## 1 · What the signal measures

Use the [R267 contact result](Parity.md), included with its [base calculation](Meet.md). The detector removes signals when the gap first reaches zero or one. The settings are two independently calibrated exposures $h,k$. They are held fixed in each large-separation limit. Use a common programmed deadline $DL$ in ticks, with integer rounding, for sites initially at $-L,+L$. No individual arrival tick, position or direction is included in the reported result. The preparation and controls require a length and a shared time step.

Here is the needed extension to preparations. Use the same limiting coins $c_i\in(0,1)$ and limiting free input in every exposure experiment. The directions may be in an arbitrary joint state. Fixed finite offsets on **even** sites relative to the two starting points are also allowed, with coherent amplitudes. All offsets stay bounded while taking the separation limit.

For this extension the sign rule for the companions in [Parity §4](Parity.md) still holds, since every launch site of a given species has the same parity. In the inward-root calculation each contribution carries the finite Fourier polynomial of the input evaluated at its two momenta. Its limiting value agrees on both lifts and all sign choices. Fixed offsets do not affect the cutoff proof, since all sites stay far from detection for any fixed number of steps. The shift does not change the scaled stationary tag. The phase multipliers therefore remain scalar and the [joint free measure](Meet.md) replaces the product of uniform-direction laws. Mixed inputs follow by linearity.

Let $P$ be the unnormalized law of first hits for the wide detector in this limit. The two signs in [Parity](Parity.md) multiply to $(-1)^g$. The unknown tick cancels. Write $a,b$ for the nonnegative phase durations. Scoring a miss zero gives

```math
C(h,k)=\Pr(g=0)-\Pr(g=1)=\int\cos(ha)\cos(kb)\,dP .
```

Here $C(0,0)$ is total hit mass and is available as the sum of the two hit probabilities at any setting. This assumption can fail at finite separation. In the specified limit the two durations obey

$$
a^2=\tau^2-(X+1)^2,\qquad b^2=\tau^2-(X-1)^2,\qquad
(\tau,X)=(t/L,x_2/L).
$$

**Reconstruction.** On the square $[0,D]^2$ all products of cosines at frequencies $i\pi/D,j\pi/D$ determine the duration measure uniquely. Indeed the two basic cosines are one-to-one in their arguments and higher cosine modes generate all polynomials in those two coordinates by the addition formula. Polynomial approximation on a compact rectangle gives all continuous tests. The hit mass also fixes the miss probability.

Subtract and add the two squared duration equations to obtain

$$
X=(b^2-a^2)/4,\qquad \tau=\sqrt{1+X^2+(a^2+b^2)/2}.
$$

This map is one-to-one for physical hits and converts the recovered measure to the full scaled encounter law. No individual tag has been recreated. Inferring these coordinates this way assumes the stated rate law. Independent deadline comparisons (R269, Triangle.md) test its spatial sign without using that inversion.

## 2 · Which reconstructed laws can be produced?

Fix $D>2/(c_1+c_2)$. Let $\mathcal R$ be the image of the closed set of pairs $|u|\le c_1, |v|\le c_2, u-v\ge 2/D$ under

$$
\tau=2/(u-v),\qquad X=(u+v)/(u-v),\qquad
a=\tau\sqrt{1-u^2},\quad b=\tau\sqrt{1-v^2}.
$$

For the closure of the preparable ensemble laws just described the exact conditions on the hit measure are

```math
P\ge0,\qquad \mathrm{supp}\,P\subseteq\mathcal R,\qquad
\int W\,dP\le1,\qquad W=\frac12+\frac{a^2+b^2+4}{8\tau}.
```

**Necessity.** On this compact region the recording weight from [Meet](Meet.md) is strictly positive. Its reciprocal is

$$
1/K=\frac{(1+u)(1-v)}{2(u-v)}=\frac{(\tau+1)^2-X^2}{4\tau}=W .
$$

The integral counts the corresponding incoming probability of the free launch, which is at most one. The constraints are closed under weak convergence, including mass at the deadline.

**Sufficiency in the specified order of limits.** Approximate the finite free measure $W P$ by weighted atoms, each at a strict interior pair. Use the inverse formulas $u=(X+1)/\tau$ and $v=(X-1)/\tau$. For boundary atoms use interior approximations. All boundary points are approachable since the velocity domain is convex with nonempty interior. Put the unused free weight on an outward pair.

For each velocity choose an interior momentum and the corresponding eigenvector of the limiting free coin step. Superpose $n$ consecutive even offsets with coefficients $e^{-2ij k_0}/\sqrt n$ for $`0\le j<n`$. Its momentum density is the squared normalized geometric sum. Outside fixed neighbourhoods of $k_0$ modulo $\pi$ the density is $O(1/n)$, so mass concentrates on the two lifts. Shifting by $\pi$ negates the strict shift step, preserving the eigenspace and velocity with the band relabelled. Smooth dependence and the chosen polarization therefore concentrate the velocity at the target. Use products for pairs and classical mixing for the prescribed weights.

Take $L\to\infty$ **first at each fixed preparation**, then grow the widths, then approximate arbitrary measures. At strict interior targets the weighted pushforward is continuous and gives the desired atoms. This establishes precisely the claimed closure. It requires the ability to launch shaped packets. It gives no uniform preparation cost at a specified finite $L$.

The inequalities can reject candidate observations even if a double cosine fit exists. For instance a law with all trials hitting at an interior ray would require $W>1$ units of incoming weight. A model in which the hit location can be chosen freely would miss this test.

## 3 · How many scans are necessary?

**General preparations.** No finite list of fixed exposure ratios suffices, even with unlimited precision at every strength on those lines. Choose a square inside $\mathcal R$ and a small fixed hit mass $\kappa$ below its minimum $K$. For each line direction $(h,k)$ include the two frequency directions $(h,k)$ and $(h,-k)$. For each of these take a small nonzero vector $v_j$ perpendicular to it. Convolve the signed measures $\delta_{v_j}-\delta_{-v_j}$ and translate to the centre of the square. Choose lengths decreasing by a factor of three, with sum small enough to stay inside. Distinct sign combinations give distinct sites by dominance of the first differing length.

The Fourier transform vanishes along every specified direction since one sine factor is zero. The product-to-sum identity now annihilates every requested cosine pair on those lines. The two Jordan parts are nonzero and have equal mass. Normalize each to mass $\kappa$ and add the same miss probability. These are distinct allowed limiting laws with identical reports. The numerical example (R269, scan.txt) uses both axes and the diagonal and finds a difference of 0.0861 away from them. The resolution theorem (R269, Resolution.md) treats finite resources and noisy observations.

**Fixed-site preparations.** The answer changes completely for a point launch at each site and an arbitrary joint direction density. The matrix velocity density in [Meet §5](Meet.md) is diagonal in the basis of the corresponding limiting coin. If $r,s,t$ are the means of the two coin signs and their product, the hit measure is the known uniform-direction hit measure times

```math
1+r\,u/c_1+s\,v/c_2+t\,uv/(c_1c_2).
```

The three coefficients vary over a tetrahedron with nonempty interior. The four basis measures are independent by positivity on an open velocity domain and polynomial independence. The family of all gap differences thus spans the three unknown directions by cosine completeness and the inverse coordinate map. The common total hit mass supplies one nonzero linear functional. Its $r$ coefficient is strictly positive because at fixed $v$ the accepted weight is nondecreasing in $u$ and strictly increasing on its accepted interior. Pair positive and negative first velocities and integrate on the symmetric free distribution. Hence **two suitably chosen settings** supply the other two independent rows. One setting has at most two independent outcomes and cannot recover all three coefficients.

This determines the limiting encounter distribution. Many different microscopic density matrices yield those same three coefficients. The finite two-tick experiment has access to additional interference. There is no contradiction with its eight-setting minimum. For $c_1=0.6,c_2=0.8,D=3$, using $(0,2.5),(2.5,0)$ gives a numerical condition number near 30 for the three unknowns. The calculation (R269, scan.py) tests 1,200 mixtures and one unused setting. The general existence proof is independent of those quadratures.

## 4 · A finite version of the smaller problem

To use only the four coin-sign populations at **finite** separation, prepare a classical mixture of the four product eigenstates, or dephase the joint input in that basis. This operation preserves the limiting law just considered. It can change finite probabilities. Use the two limiting coins of the example above with positive off-diagonals $0.8,0.6$, a deadline of $3L$ ticks and a real stay phase $z=1$. In each arm enable only one stay, with

$$
\alpha=\frac{(8L)^2-25}{(8L)^2+25},\qquad
\gamma=\frac{80L}{(8L)^2+25}.
$$

The other signal shifts at every step. The limiting active exposure is $2.5$. At finite $L$ use the actual response, including the two possibly different total hit rates. Stack normalization, mean hit probability of the two arms, and the signed gap probability in each arm. The resulting four-by-four matrix maps the four populations to the recorded numbers.

The integer calculation (R269, integer.py) uses displacements with the common endpoint phase removed, sums the full tag effects, and inverts this matrix over the rationals. Its log (R269, integer.txt) gives nonzero determinants at $L=1,2,3,4,6,8$. At $L=4$ the inverse predicts all 180 computed tag rows across the two experiments from the three independent reported quantities. No rank claim for every finite separation follows. The finite inverse can also be poorly conditioned, especially at $L=2$. The procedure presumes known apparatus coefficients, and learning ensemble probabilities still takes many runs.
