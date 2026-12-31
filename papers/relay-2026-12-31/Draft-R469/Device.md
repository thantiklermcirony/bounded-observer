# A 125-label test of the R468 example

**Question.** Can a finite set of arrivals rule out *every* smooth two-state step with winding different from one, given a specified cost cap? Here is one sufficient test with a positive tolerance. The example uses [a known normalized lattice model](../Draft-R468/Pair.md) with a single positively oriented preimage of the north pole. It does not require that an unknown device follows this model.

## Decision rule

1. Independently warrant the [cubic cap](Main.md) $B\le0.8$ for the unknown smooth $SU(2)$ step on the infinite cover. Use the same orientation and common phase reference as the model.
2. Measure the 125 complex four-vector coefficients $u_n$ for $`\|n\|_\infty\le2`$. The function **template** in [template.py](template.py) gives the exact integers. Divide by $10^8$. Its first component is real. Multiply the other three by $i$. The ten rows correspond to sorted absolute indices. Permute the last three components with the indices, then reverse the corresponding sign for each negative index.
3. Require the whole simultaneous uncertainty region of **each vector** to lie within Euclidean distance $10^{-4}$ of its prescribed value. On a pass report degree $+1$ at the coverage level of the simultaneous procedure, conditional on the apparatus and cap. On a miss report inconclusive.

The 125 labels include conjugate partners, leaving 63 representatives. They count displacement labels, not preparations. Free overall sign can be fixed by convention if consistently applied, since the antipodal map on $S^3$ preserves degree. Unknown setting-dependent phase, postselection, aliasing and hidden labels can invalidate this test. Measuring populations alone is insufficient for this rule.

## Proof of the rule

Write $g=A/|A|$ for the [degree-one reference](../Draft-R468/Pair.md), $P$ for the unknown low block and $P_0$ for the template polynomial. Put $\rho=7/50$, $R=3$, $m=m_3$. The [integer checks](template.txt), justified below, give

```math
 E(P)>0.741,\qquad \|P-g\|_\infty<0.12,\qquad
 \|A_{\rho,\infty}P-g\|_\infty<0.15.
```

The last operator is the full stereographic average. Set $\delta=0.059$. Orthogonality gives $E(u-P)\le\delta$.

**All intermediate scales are safe.** The standard deviation of $g(x+tz)$ under the truncated average is at most $3t$. Indeed each coordinate derivative has length at most one, hence its distance from $g(x)$ is at most $`\sqrt3\,t|z|`$ and $\mathbb E_\nu|z|^2\le3$. The low block thus has standard deviation at most $3t+0.12$. By [the lemma](Averages.md), for $`0<t\le\rho`$ the total standard deviation is at most
$$
 Q=3\rho+0.12+\sqrt{(2\pi/(3m)+2\rho^2 R^2)\delta}<0.93.
$$
The norm of the *full* average is at least $m\sqrt{1-Q^2}-(1-m)>0.29$, using $m>0.947$. Normalization along this path preserves degree.

**The final average lies in the right class.** At $t=\rho$, the unobserved part of the full average has uniform norm at most $\sqrt{\delta W}$ by weighted Cauchy–Schwarz, with

```math
 W=\sum_{\|n\|_\infty>2} (1+\rho|n|)^2e^{-2\rho|n|}/|n|^3<11.4 .
```

Therefore its full output differs from $g$ by less than $0.15+\sqrt{0.059\cdot11.4}<0.971$. The straight path to $g$ avoids zero. This certifies degree one. Every degree-zero finite translation product from R468 must fail at least one requirement.

## How to audit the small numerical bounds

[template.py](template.py) uses integer inequalities and rational arithmetic. Square roots in bounding coefficient norms are bracketed by integer square roots. To obtain the lower energy subtract $10^{-4}$ from each template norm, use its positive part, square and multiply by a lower bound for $|n|^3$. To bound $W$, count labels by squared radius up to max coordinate 48. Round each radius down to the nearest thousandth in the decreasing positive summand and use the degree-24 positive Taylor sum below the denominator exponential. The remaining max-norm shells use $26j^2$ sites, $e^{0.28}>1.32$ by the first four terms and ratio at most $(50/49)^2/1.32$.

For uniform comparison also use the polynomial $P_2$ with coefficients $`(1-\rho^2|n|^2/2)(P_0)_n`$. Evaluate $P_0-g$ and $P_2-g$ on a 128-per-period grid. Reflection symmetry reduces this to $65^3$ vertices. The code bounds their norms by $0.094$ and $0.110$. The sine and cosine table uses Machin's formula for $\pi$ with alternating arctangent bounds and Taylor at arguments in $[0,\pi/2]$, rounded to $10^{-9}$ with total error below $10^{-9}$ per component. Rounding each target coordinate at scale $10^8$, integer-bracketing the length and dividing gives normalized vector error below $10^{-6}$ since $|A|\ge1$. For each polynomial, coefficient rounding costs at most $125\cdot 2/(2\cdot10^8)$ in vector norm. Root errors cost less than $8\cdot10^{-9}$ by the checked absolute coefficient sums, with final vector rounding at most $10^{-8}$. The grid tests reserve $5\cdot10^{-6}$ in total. The square root calls supply guesses whose integer brackets are verified.

In each coordinate the template second derivative has norm below three by summation, also for $P_2$. For $g$ the bound is four. Differentiate $g'=(I-gg^\mathsf T)A'/|A|$ using $|A|\ge1$ and $|A'|=|A''|=1$. Linear interpolation in one direction costs at most the second derivative bound times the squared mesh width divided by eight. Apply in three directions using sup-norm contraction. The additional error is below $3\cdot7(\pi/64)^2/8<0.0064$. For both averages the input allowance contributes at most $0.0125$. Finally $0\le (1+x)e^{-x}-(1-x^2/2)\le x^3/3$ for $x\ge0$ by integrating $x(1-e^{-x})$. The template's $`\sum |n|^3 |(P_0)_n|`$ is below 17, so replacing the quadratic approximation costs at most $17\rho^3/3$. These bounds imply the two uniform comparisons.

## Does any actual step meet the requirements?

Yes. The separate [integer Fourier calculation](example.py) with [saved output](example.txt) verifies that the mathematical example $g$ meets them. This part verifies nonemptiness of the test and is independent of the implication above.

* Use $X=(13-|A|^2)/12\in[-1,1]$. The Legendre generating function gives $g=(A/3)\sum_{j\ge0}(2/3)^j P_j(X)$. Here $P_j$ denotes the Legendre polynomial, unrelated to the low block. Its absolute value is at most one by the spherical addition formula on the two-sphere, or by averaging $(x+i\sqrt{1-x^2}\cos\theta)^j$. The reference identity for $|A|^2$ makes $X$ of degree at most one in each angle. Term $j$ has max frequency $j+1$. Through $j=62$ a 128 grid has no alias. The tail in the square root of cubic energy is bounded by $\sum_{j\ge63}(5/3)(2/3)^j(\sqrt3(j+1))^{3/2}<10^{-7}$, using ratio below $0.7$. The same bound holds after folding onto the grid by discrete Parseval and the grid frequency maximum. The uniform tail is smaller still.
* The normalized radix-two Fourier transform starts from the bracketed grid above, with input vector error below $10^{-6}$. Complex values are integer pairs in units of $10^{-9}$. Each butterfly uses an approximate unit root and rounds the two averaged outputs to nearest. The true butterfly has norm $1/\sqrt2$ on unweighted arrays. For the root error, relative operator perturbation is below $2\cdot10^{-9}$ since its two coordinates have that joint error bound. Each stage contributes at most $4096/(2\cdot10^9)$ in raw array norm from output rounding, counting four complex components over $128^3$ sites. After $k$ stages measure errors in raw norm times $2^{(k-21)/2}$, so the true operation is isometric. In these units the input norm is at most $1+10^{-6}$. The 21 root perturbations together cost below $10^{-7}$ since every intermediate scaled norm stays below two by induction. The rounding series is below $4\cdot4096/(2\cdot10^9)$ by geometric summation. Total final array error is below $2\cdot10^{-5}$. Checked component ranges keep products in signed 64-bit range. Per-component squared sums fit by the norm bound. Larger weighted sums use unrestricted integers.
* For the computed array $v$ the code gives $E(v)<0.793$, $\sum |n|^6|v_n|^2<16$, and maximum block discrepancy below $10^{-6}$. Array error $\epsilon=2\cdot10^{-5}$ adds at most $8\epsilon+111^3\epsilon^2$ to the cost by Cauchy–Schwarz and the maximum grid radius. This gives a folded cost below $0.794$. Undoing the two Legendre tails in the square root of cost gives the asserted cap. The low block discrepancy including both tails is below $10^{-4}$.

[Main result](Main.md) · [Test limitations](Interface.md) · [Checks](README.md)
