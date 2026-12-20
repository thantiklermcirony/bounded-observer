# What survives a measurement error?

[Joint calculation](JointLaw.md) · [Rank and residual calculation](JointLaw.py) · [Output](JointLaw.txt) · [A finite optical test](MatterLight.md)

Choosing the right directions can matter more than increasing precision. We quantify this for a local derivative of the stress. The estimates are sufficient, with no claim of optimal constants.

## 1. A missing direction

Take the six signed axes in one matter frame. As a trial perturbation set just one component $P^{11}=F_{01}^2/2$. On either first-axis null wave the increment of $F_{01}$ vanishes by transversality. On the other four directions $k_1=0$. Thus all six pass (7) in [JointLaw](JointLaw.md) for this contribution. At $k=(3,1,2,2)$, choose $a=(0,2,-1,0)$. Then $`k_1(k\wedge a)_{01}=6`$. The resulting derivative test on the change along the $F_{01}$ axis is six. The exact elimination with only the six directions leaves ten dimensions in the symmetric pure-field Hessian, compared with one after the oblique test.

This is an explicitly frame-dependent tensor assignment used to test the finite linear measurements. It is excluded by complete covariance, which is a separate condition. It would be incorrect to claim that a six-direction survey cannot distinguish any covariant pair of full theories. The loss here concerns recovering the local Hessian **from the sampled equations alone**.

## 2. Absolute error on the differentiated tests

Use fixed dimensionless units and the coordinates of section 3 in [JointLaw](JointLaw.md). For the oblique direction take the two spatial polarizations constructed in [the script](JointLaw.py). Choose the first index $a$ attaining maximum absolute spatial momentum. For each of the other indices $b$ use component $k_a$ at $b$, component $-k_b$ at $a$ and zero elsewhere. The axial construction is the same. These integer normalizations are part of the bound.

**[P]** Let $Z$ be the actual Hessian of $P$ in the 26 coordinates at a point. Suppose every scalar row of (5) and (7) applied to **each derivative column** of $Z$ is bounded in absolute value by $\epsilon$. The rows are fixed when taking the derivative. Let $z$ be the component of $\partial^2_{F_{23}}P^{33}$. Then

```math
 \| Z-z D^2 S\|_{\max}\le 738\epsilon . \tag{1}
```

This measures individual coordinate errors in a fixed matter frame. It does not turn an uncertainty on a wave speed into an uncertainty on a stress derivative without an intervening experiment.

**Proof.** For a matrix $A$, keep track of the exact coefficients of each pivot row in the original rows during elimination. After removing every other pivot from that row the pivot variable is a linear combination of free coordinates plus a residual. The residual is at most the sum of absolute original-row coefficients times the assumed error. Thus keeping the free coordinates unchanged projects a trial vector to the kernel. The largest row sum of the free-coordinate kernel reconstruction, including the free entries themselves, bounds its amplification. Function $`\,\mathrm{factor}\,`$ computes both numbers over rational fractions.

| System | Worst residual coefficient | Free-coordinate amplification |
|---|---:|---:|
| Curvature, 200 columns | 18 | 2 |
| Field, 60 columns | 125/8 | 1 |
| Mixed symmetry, 416 columns | 10 | 1 |

Order the columns by input coordinate, then output slot. Use the probe order of the script. The first projection changes each Hessian entry by at most $18\epsilon$. By symmetry of the initial Hessian the mixed-derivative equations now have residual at most $36\epsilon$. Restoring symmetry changes each free coordinate by at most $360\epsilon$ in the second projection, hence each reconstructed entry by at most $720\epsilon$. The final free coefficient is index 415 beginning at zero, the stated $F_{23},F_{23},33$ entry. It stays unchanged by both projections and equals one for $D^2 S$. The total error proves (1). The coefficient $z$ corresponds to $-c$ in the source convention of the main paper.

## 3. A single strength over a finite box

A different fitted $z$ at every point need not mean a different physical law. Here is a bound on the response itself with one common coefficient. Suppose (1) holds throughout the box $[-L,L]^{26}$ in the input increments around one background. Put $b=738\epsilon$ and $f=P^{00}$. Choose a field coordinate $r$ and set $c_0=(\partial_r f(L e_r)-\partial_r f(0))/L$. Let $S_0$ be the field stress evaluated on field **increments**. The affine part at the center is unrestricted in this estimate.

**[P]** Throughout the box, for each output,

```math
 |P(x)-P(0)-DP(0)x-c_0 S_0(x)|\le 10192\, b L^2 .
```

To prove it, the off-diagonal second derivatives of $f$ are at most $b$ in magnitude, and two pure field second derivatives differ by at most $2b$. Define $d_i(t)=\partial_i f(t e_i)-\partial_i f(0)$ for a field slot $i$. Compare the integrals of $\partial_{ii} f$ and $\partial_{jj} f$ over the oriented rectangle from $0$ to $t$ in $i$ and $0$ to $L$ in another field slot $j$. Replacing the first integral by $L d_i(t)$ costs at most $bL^2$ by the two side shifts of size at most $b|s|$ at height $s$. Replacing the second by $t d_j(L)$ costs at most $bt^2$. The integral difference costs at most $2bL|t|$. Thus $|d_i(t)-t d_j(L)/L|\le4bL$. Using one intermediate index when $i=r$ gives the common bound $|d_i(t)-t c_0|\le8bL$.

Shift the line of integration in the other 25 slots. The two endpoint slope errors total at most $50bL$. Hence on such an axis leg from coordinate zero to $t$ the integral of $z$ differs from $t c_0$ by at most $59bL$, including the possible difference between $z$ and $\partial_{ii} f$. For the gradient of any output subtract the quadratic with coefficient $c_0$. Each entry of $D^2 S$ has magnitude at most one in this convention by direct expansion. Along six field legs the gradient error is at most $6\cdot60bL$. Along twenty curvature legs it is at most $20bL$, since those columns of $D^2 S$ vanish. This is below $392bL$. Integrating the resulting gradient estimate along at most 26 legs proves the displayed conservative bound.

**[H] A finite comparison.** With independent absolute ceilings on the differentiated tests, (1) can be checked at the measured point. A lower confidence bound on a residual component larger than $738\epsilon$, including uncertainty in $z$ and in units, rejects the simultaneous row-error and derivative assumptions. For an entire box, a finite mesh requires a separate bound on variation between probes, for example a Lipschitz bound for every measured row times the covering radius. Without it the box conclusion is unavailable. No apparatus precision has been established.
