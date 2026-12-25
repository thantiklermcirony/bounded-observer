# Can the observer test linearity itself?

**R161 · A comparison using only forward evolutions**

[Finite derivative test](Short.md) · [Main theorem](README.md) · [Exact replay](echo.py) · [Results](echo.txt)

The law of motion in these papers starts with an affine matrix in a setting label. Assuming this for the unknown device would put a large part of the answer into the premise. There is an independent test. It also identifies an ambiguity that survives every comparison described here.

## 1. The unknown family

Use finite-dimensional Hermitian generators $H(p)$ on one internal space, continuous in additive labels $p\in\Omega$ with $0,e_i\in\Omega$. Switching must preserve the state in a common frame. We no longer assume that $H(p)$ is affine. We still assume unitary evolution with generator fixed during each hold, the ability to repeat a preparation and a common time scale. The domain can be a bounded region. Statements about settings outside the domain require further evidence.

Let $F_0=H(0), F_i=H(e_i)$ be the reference controls. Define on paper

$$
\widehat H(p)=\sum_{j=0}^d \lambda_j(p) F_j,\qquad
\lambda_i=p_i\ (i>0),\qquad \lambda_0=1-\sum_{i=1}^d p_i.
$$

Let $\mathcal U_0$ be the reference controls' joint cyclic sector from the seed. Make two tests, **in this order**.

1. Test the mathematical pencil $\widehat H$ using only the reference controls. This step supplies the coverage result on $\mathcal U_0$.
2. Compare the actual dynamics at other settings against those controls on the certified sector. This determines whether the other settings preserve that sector and have the same dynamics up to an invisible scalar.

## 2. Synthesize derivatives, with three repeat counts

Use the preparation and projection of [Short.md](Short.md) for the reference controls. The squared return for the mathematical pencil would have derivatives $D_2,D_4,D_6$. We show how to determine these without asking the device for $\widehat H$ at any new setting and without negative pulse lengths.

First choose nonnegative $\lambda_j$ summing to one. Use a symmetric cycle $V(t)$. Run through the references in order and back, assigning each occurrence duration $\lambda_j t/2$. Merge the adjacent half holds in the middle. For $m=1,2,4$ measure the derivatives at zero of

$$
S_m(t)=|\langle\phi,V(t/m)^m\phi\rangle|^2 .
$$

At derivative order $q=2,4,6$, interpolate those readings in **squared inverse repeat count** $1/m^2$ and take the polynomial value at zero. This is exact for the specified derivatives.

To prove it, put $Y(t)=V(t)\otimes\overline{V(t)}-I$. It starts in degree one. In the expansion of $(I+Y(t/m))^m$ the coefficient of $t^q$ comes from

$$
\sum_{j=1}^q \frac{\binom mj}{m^q}[t^q]Y(t)^j .
$$

The binomial ratio is a polynomial in $1/m$ of degree at most $q-1$ with constant term zero except for $j=q$, when it is $1/q!$. This identity includes $`m<j`$ with binomial value zero. The only surviving matrix is therefore $Y'(0)^q/q!$. Since $V'(0)=-i\widehat H(p)$, the resulting derivative is exactly the desired one. The polynomial in $1/m$ is even. Indeed the same formal coefficient formula at negative integer $-m$ computes the inverse power of the cycle at $-t/m$, by the negative binomial expansion. Symmetry gives $V(-t/m)=V(t/m)^{-1}$, restoring the original positive count. Equality at every such pair forces polynomial evenness. Thus degree at most five in $1/m$ reduces to degree at most two in $1/m^2$. Three counts suffice. There is no approximation in the repeat count. There is still a derivative limit in time.

Each recovered derivative is a polynomial of total degree at most six in the $d$ independent labels. Values on the simplex grid $p_i=k_i/6$, $k_i\ge0$ integers with $\sum_i k_i\le6$, determine it everywhere. In the basis $\prod_i \binom{6p_i}{j_i}$, $`|j|_1\le6`$, the evaluation matrix ordered by total degree is triangular with diagonal one. This evaluates the desired sum and difference directions by algebra, without physically implementing negative settings. In three dimensions the simplex has 84 nodes. These are pulse fractions using the same four reference generators. For $d=2$ and fixed reference controls use both possible orders of spatial axes in [Short.md](Short.md), with generic durations. Each preparation then uses rest and one spatial axis. Accept any passing order per system and compare the resulting tables in the original labels. The seed can be an eigenvector of at most one spatial line for a law satisfying the test, so at least one prepared axis exposes both signs for its own line. The perpendicular argument handles every other line. This avoids reliance on genericity of the reference pencil when the physical family may itself be nonlinear.

There is a smaller menu. Center the final ray scans at the barycenter $`p_*=(1/(d+1),\ldots,1/(d+1))`$. Use seven distinct signed radii including zero with $|r|\le1/(2(d+1))$. All $`p_*+rn`$ then lie in the simplex, including on pair directions. This needs $1+6d^2$ nodes, 55 in three dimensions. The constant generator in the coefficient calculation becomes $`B'=B+A(p_*)`$. Keep the preparation at the actual reference settings. The spatial identities on the preparation span are unchanged. Since $`\{C_i,A(p_*)\}=2G(e_i,p_*)I+2\ell(p_*)C_i`$ on that span, subtracting it from the new mixed identities recovers the required identities with $B$ and a common center. The rest of the proof uses $B$ exactly as before.

Apply the finite coefficient test to these reconstructed polynomials. On success the reachable sector of the references has the asserted affine law. No operation involving an untested physical setting entered that inference.

## 3. Compare an actual setting without matching absolute phases

Use a new generic preparation $\chi$ made from the $d+1$ reference holds of the [main paper](README.md). The reference law just proved implies that this preparation family spans $\mathcal U_0$. One draw suffices for the exact test below with probability one. Duplicate the state by repeating the known preparation on two independently initialized systems.

Split the real coefficients of

$$
D(p)=H(p)-\sum_j\lambda_j(p)F_j
$$

into positive and negative terms. Apply the positive terms to one copy as successive **forward** holds of lengths equal to their coefficients times $t$. Apply the negative terms to the other with the absolute coefficients. Since the signed coefficients sum to zero, the total durations are equal. Denote the two product evolutions by $U_+(t),U_-(t)$. Compare the final states by measuring their swap. Its expected sign is the squared overlap $Q_p(t)$.

For the two normalized paths, the first derivative of their difference at zero is $-iD(p)\chi$. Projecting one state orthogonally to the other and expanding gives

```math
\lim_{t\downarrow0}\frac{1-Q_p(t)}{t^2}
=\|D(p)\chi\|^2-|\langle\chi,D(p)\chi\rangle|^2 .
```

The right side counts leakage as well as errors inside the sector. Neither the order of holds within an arm nor noncommutation modifies this coefficient. Testing exact overlap at a fixed nonzero duration would generally be wrong even for a perfectly affine device.

Require zero for each tested $p$. For any fixed setting, the right side is nonnegative and real analytic in the reference preparation times. Almost surely a zero for the generic draw means it vanishes for all preparations. Every such prepared vector is then an eigenvector of $D(p)$. Its eigenvalue varies continuously on a connected box and takes values in a finite set, hence is constant. By spanning,

$$
D(p)v=f(p)v\qquad(v\in\mathcal U_0).
$$

The same almost-sure inference holds for countably many specified settings. On a dense set, continuity of the operator and $f(p)=\langle\psi,D(p)\psi\rangle$ extends the conclusion to the domain. Without continuity there is no such extension. For a finite list the claim covers only that list.

On the tested domain (only the tested subfamily in the finite case), it follows that all the actual generators preserve $\mathcal U_0$. The full reachable sector contains the reference sector and is contained in it, so the two coincide. On that sector,

$$
H(p)=f(p)I+\widehat H(p).
$$

The converse follows immediately. The scalar can be arbitrary and continuous, zero at all reference labels. Adding it changes only global phases in the stipulated control sequences. A phase comparison between paths in coherent superposition, or an independent work reference, would add an operation beyond this experiment. The law derived here concerns projective dynamics.

## 4. The cost of this shortcut

With a general ordered first-order cycle the six repeat-count weights at counts one through six would be $(-1,160,-2430,10240,-15625,7776)/120$. Their absolute sum is $4529/15$. With the symmetric cycle at counts one, two and four the weights are $(1,-20,64)/45$. Their absolute sum is only $17/9$. This improves worst-case interpolation error at the price of reversing the order of the holds halfway through each cycle. Precision is required even before the derivative error or simplex extrapolation is considered. [The replay](echo.txt) checks the arithmetic on noncommuting examples. The result is a criterion for exact records. No sample-size or engineering claim follows.

One can evade every finite list of extra settings with a smooth bump vanishing at the tested points and multiplying a nonscalar matrix. An unseen disconnected sector also remains arbitrary. The advance is that the affine part of this candidate is testable from a fixed list of reference operations, with a further explicit test of whether nature uses that interpolation. Quantum controls, common timing, additive labels, appropriate preparation and accessible precision still have to be justified independently.

## 5. What finite clock ticks can certify

A quantitative version needs an additional bound. Suppose after subtracting independent scalar offsets each reference generator has operator norm at most $H$, in common clock units. Fix one choice of fractions and repeat count. The measured function $f=S_m$ is even by time symmetry. Its $`k`$th derivative at any real time has modulus at most $(2H)^k$. Indeed on each of the two copies the hold fractions sum to one. Distributing derivatives over the factors and bounding their norms gives the multinomial expansion with total weight $2H$. This uses exact fractions and instantaneous switches.

For $q=2,4,6$ and spacing $z>0$, approximate the derivative by

$$
D_q(z)=z^{-q}\sum_{j=0}^q (-1)^{q-j}\binom qj f((j-q/2)z).
$$

Use evenness for negative times. If all the probability readings differ from their true values by at most $\epsilon$, the estimate $\widetilde D_q$ satisfies

$$
|\widetilde D_q-f^{(q)}(0)|
\le \frac{q z^2}{24}(2H)^{q+2} + (2/z)^q\epsilon .
$$

To see the first term, integrate each of the $q$ centered first differences. The exact stencil is the average of $f^{(q)}$ over a shift equal in law to a sum of $q$ independent uniforms on $[-z/2,z/2]$. This shift has zero mean and second moment $qz^2/12$. Taylor's bound gives the claim. Absolute binomial weights give the second term, regardless of dependence between reused values. The repeat-count combination multiplies a uniform bound by at most $17/9$. Any further linear coefficient extraction costs its row sum of absolute weights. Ratios and the minimum in the short test still require interval checks, in particular a denominator bounded away from zero.

For instance at $2H=1$, $q=6$, $z=1/10$, even $\epsilon=10^{-6}$ permits a worst-case error of $64.0025$ before combining the three counts. Decreasing the spacing alone can make the bound worse. For $H,\epsilon>0$ the minimum of this bound occurs at $`(2Hz)^{q+2}=12\,2^q\epsilon`$. These are conservative guarantees. They show why a simple direct probability contrast like [the finite example](Tip.md) deserves a separate search.
