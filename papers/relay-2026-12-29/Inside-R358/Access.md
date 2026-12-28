# The cost of a controllable phase at a single site

**R358 · Working proof · Exact memory under phase control**

[Terminal signs](Delay.md) · [Full intervention bound](../Inside-R357/Cost.md) · [Matrix check](access.py) · [Output](access.txt)

A balanced two-phase signal is launched at the positive site. The microscopic step multiplies its second energy coordinate by a random unit phase with mean $w$. The phase draws are independent. Assume $|w|<1$. Only site operations are permitted. At any boundary between steps an observer may leave the signal alone, reverse the sign of the positive site, or projectively record the site and retain the outcome. The observer can choose future actions using those outcomes. A site reading is always made at the end. The first site is known at launch. Each experiment starts afresh and can last from one to $m$ steps. Let $m\ge1$ be the horizon.

The rival device has a pure launch, one fixed reversible unitary and two complementary site projectors. Every sign, phase and measurement acts on those same two subspaces. Measurements use the ordinary projection rule without unobserved changes after the reading. Count **all** dimensions of the rival, including its two sites. Outside records carry no information back except through the allowed decisions. Exact agreement is required on the probabilities of all allowed instructions.

* **Signs and arbitrary intermediate reads.** A device of total dimension $2^{\lfloor(m+1)/2\rfloor}$ suffices.
* **Add a third phase value.** With identity, sign and a quarter turn of the same site available, the minimum is **exactly $2^m$ total dimensions**. Any third distinct phase works. One fixed reversible update attains the minimum even with arbitrary site phases.

The first number is an upper bound. The comparison does not assume it is a minimum. At twenty steps the first construction uses 1,024 total dimensions. The second task needs exactly 1,048,576. For terminal signs alone 42 dimensions suffice by [the previous construction](Delay.md).

## 1. An isometric shift of the measured directions

For $0\le j,k\le m$ take real unit vectors $x_j$ with Gram matrix

$$
x_j\cdot x_k=\Re w^{|k-j|}.
$$

This matrix is positive definite. For example write $w=r e^{i\theta}$ and start with independent real coordinates $e_j$ in an orthonormal basis. Set $y_0=e_0$ and $y_j=r y_{j-1}+\sqrt{1-r^2}e_j$. Then $x_j=y_j\otimes(\cos j\theta,\sin j\theta)$ give the required Gram matrix, and the newest coordinate proves independence. Take their span of dimension $m+1$. The shift $x_j\mapsto x_{j+1}$ for $`0\le j<m`$ is isometric by the Gram identity. There are two orthogonal extensions to the whole span. Choose determinant plus one.

Represent $x$ by a Hermitian matrix $\Gamma(x)$ linear in real $x$ with

$$
\Gamma(x)\Gamma(y)+\Gamma(y)\Gamma(x)=2(x\cdot y)I .
$$

For $d=\lfloor(m+1)/2\rfloor$ use $d$ qubits. Use $X$ and $Y$ on each qubit preceded by $Z$ on all earlier qubits and followed by identities. If one more direction is needed use $Z$ on every qubit. The matrices square to identity and any two anticommute at exactly one factor. The orthogonal extension above is a product of plane rotations by ordinary elimination. Each coordinate rotation taking $e_i$ toward $e_j$ through angle $t$ is implemented by conjugation with $\cos(t/2)I-\sin(t/2)\Gamma_i\Gamma_j$. This follows by multiplying out the two anticommuting factors. Hence one unitary $V$ realizes

$$
V^{-j}\Gamma(x_0)V^j=\Gamma(x_j).
$$

Read the two spectral projections of $\Gamma(x_0)$ and launch in any unit vector of its positive space. The site sign equals $-\Gamma(x_0)$.

## 2. Every record and every feedback policy

In the initial time frame the measured observable at step $j$ is $\Gamma(x_j)$. Applying a sign there reflects a later direction $y$ to $2(x_j\cdot y)x_j-y$ by the anticommutation relation. A recorded outcome $\sigma=\pm1$ at step $i$ gives a state supported on $P_i^\sigma=(I+\sigma\Gamma(x_i))/2$. Direct multiplication gives

$$
P_i^\sigma \Gamma(y)P_i^\sigma=\sigma(x_i\cdot y)P_i^\sigma .
$$

Thus predictions after any read are independent of the state inside the indicated subspace. Treat the launch as the positive outcome at zero.

Pull a final test at $k$ back through the chosen signs after the last reading. At each earlier $i$ its dot product with $x_i$ equals the real part of the product of $w$ and $\bar w$ in the independent-clock prediction. To see this inductively, use the earliest sign at $j$ between $i$ and $k$. With only later signs, let $B$ denote the complex phase product from $j$ to $k$ for a fresh positive launch, and put $A=w^{j-i}$. The corresponding product from $i$ without the sign at $j$ is $AB$ or $\bar A B$ according to parity of the later signs. With the extra sign it switches to the other one. Reflection replaces the old dot product by $2\Re A\Re B$ minus the old value, giving exactly the other real part. The base case is the Gram definition. This proves the conditional probabilities for every block of signs between two reads. Multiplication of conditional probabilities proves equality of whole transcripts including adaptive choices.

## 3. Why a third phase forces more space

Let $P_0,P_1$ be the two site projections, labelling home by zero. For each length-$`m`$ binary path $b$, define its branch vector $v_b=P_{b_m}V\cdots P_{b_1}Vv$. If two paths have different final sites their inner product is zero. For two paths $b,c$ with the same final site, record and select their common outcomes at all positions where they agree. At every position where they differ, apply an independently variable phase $z_j$ at home and perform no measurement.

The probability of the selected record is a Laurent polynomial of degrees $-1,0,1$ separately in each $z_j$. It is obtained by summing paths before squaring the norm. Each coefficient is determined by the three values $1,-1,i$ at each position since multiplication by $z_j$ gives a quadratic. The coefficient using the signed difference of the two paths at **every differing position** contains exactly their inner product, with order determined by the chosen convention. Indeed a nonzero exponent fixes both members at a binary site, while matching entries have already been selected by readings. For equal paths the all-read probability gives the diagonal. Thus the entire branch Gram matrix is determined. No superposition of different experiments is required.

In the independent model represent each fresh phase by two unit environment vectors $e,f$ with $\langle e,f\rangle=w$, used on the two energy modes. Their overlap implements exactly the averaged channel. In the site basis, each stay appends $(e+f)/2$ and each change appends $(e-f)/2$ to a fresh environment. These two vectors are independent when $|w|<1$. Every binary path corresponds to a different string of stays and changes starting at home. The $2^m$ tensor products are linearly independent since they are products of basis vectors in their respective two-dimensional spans. Attaching their final site labels preserves independence, for example by applying the functional taking both site basis vectors to one. Hence the measured Gram matrix has rank $2^m$. A pure reversible device reproducing it must have at least that many dimensions.

The reasoning uses a phase with a fixed orientation and the ability to select intervening readouts. Two phase choices alone cannot interpolate three coefficients by this inversion. The number of trial settings and the precision needed to certify a rank are additional resources. The lower bound charges hidden apparatus as part of the model. It assumes the controls themselves do not unobservably reset that apparatus.

## 4. A fixed unitary at the lower bound

Put $a=(e+f)/2$, $b=(e-f)/2$ and $`h=a/\|a\|`$. These vectors obey

```math
\|a\|^2+\|b\|^2=1,\qquad \langle a,b\rangle+\langle b,a\rangle=0.
```

Take just the span $H$ of the $2^m$ independent vectors in section 3. A basis vector consists of a site label followed by $m$ letters $a,b$. The site is the parity of the number of changes $b$. The two site projectors preserve $H$. The letters need not be orthogonal, but their linear independence makes this a basis. Use the launch $|0\rangle\otimes h^{\otimes m}$.

On the subspace of words beginning with $h$, use the same update every time,

$$
|s\rangle\otimes h\otimes\xi\quad\longmapsto\quad
|s\rangle\otimes\xi\otimes a+
|1-s\rangle\otimes\xi\otimes b.
$$

Here $\xi$ is a string of $m-1$ letters with parity $s$, including the empty string for $m=1$. Both outputs belong to $H$. For equal input sites, their inner products are preserved by the sum-of-norms identity. For unequal sites the cross terms cancel by the second identity. The map thus preserves the Gram matrix on a basis of its domain. Complete orthonormal bases to extend it once to a unitary on $H$.

After $k$ calls, every branch still begins with $m-k$ copies of $h$ after the site label. The suffix holds the stay and change letters for the actual path. A gate or site reading multiplies or selects these terms without disturbing the padding. Induction shows that, up to the common unit prefix, the entire state on each selected record is exactly the fresh-environment sum of paths. Every pre-call vector through the horizon lies in the specified domain of the extension. This gives the claimed fixed unitary for the full family of protocols, including feedback.

The unrestricted experiment in [R357](../Inside-R357/Cost.md) allows removal of the signal and injection of fresh states. It counts hidden dimensions separately. The current experiment always starts at the same site and can only change a site phase or read a site. It counts total dimensions. One cannot remove the current signal here without changing the task.

## 5. How much error can destroy this conclusion?

Write $N=2^m$ and $\ell=(1-|w|)/2$. The two-letter Gram matrix of $a,b$ has eigenvalues $(1\pm |w|)/2$ (expand the two identities above and the cross term). The full branch Gram matrix is its $m$-fold tensor power with cross-parity entries set to zero, up to a permutation. Each parity block is a principal submatrix. Thus the smallest eigenvalue is at least $\ell^m$.

Suppose each selected joint probability differs from the target by at most $\epsilon$. A read at an agreed site is used as an **unconditional joint event**, without division by the chance of the earlier selection. A differing site requires extraction of a nonconstant Laurent coefficient. For values at $1,-1,i$ the three absolute weights for either such coefficient are $\sqrt{2}/4,\sqrt{2}/4,1/2$. For example if $F(z)=A+Bz+Cz^{-1}$, then

$$
B=\frac{F(1)-F(-1)}4+\frac{F(i)-(F(1)+F(-1))/2}{2i}.
$$

Set $\kappa=(1+\sqrt{2})/2$. A pair differing in $d$ places therefore has entry error at most $\kappa^d\epsilon$. Cross-site final entries are exactly zero. Summing across the $2^{m-1}$ entries in each same-site row gives at most $(1+\kappa)^{m-1}\epsilon$ by the binomial theorem. A Hermitian error matrix has operator norm at most this maximum absolute row sum. Consequently

$$
\epsilon<\ell^m/(1+\kappa)^{m-1}
\quad\Longrightarrow\quad D\ge 2^m.
$$

There is also a graded statement. If the rival dimension $`D<N`$, the Gram error has squared Frobenius norm at least $(N-D)\ell^{2m}$ by acting on an orthonormal basis of the rival Gram kernel. Summing the squared entry bounds gives

$$
D\ \ge\ N\left[1-\frac{(1+\kappa^2)^{m-1}\epsilon^2}{\ell^{2m}}\right].
$$

These are sufficient guarantees. They can be very conservative. With $w=0$ at 20 steps, even the first guarantee requires errors below about $3\times10^{-13}$ per selected probability. This is why an exact memory cost is a different question from a practical laboratory test. Choosing the three cube roots of unity instead gives $\kappa=1$ by the normalized three-point Fourier formula. That choice changes the available switches.

## 6. A lower bound for signs and reads

Let $C_i=V^{-i}(P_0-P_1)V^i$ and let $v$ be the launch. Measure at times $`i<j`$ only and multiply the two recorded signs of the outcomes. The expected product is $\langle v,(C_iC_j+C_jC_i)v\rangle/2$ by expanding the projections. This also works for $i=0$ since the launch is at home. In the independent model each first outcome starts a fresh block with the corresponding sign, so the product has expectation $\Re(w^{j-i})$. The real inner products of $C_i v$ therefore reproduce the positive definite matrix of section 1. Realifying a complex $D$-dimensional space gives $2D$ real dimensions. Each $C_i v$ is real-orthogonal to $iv$ since $C_i$ is Hermitian and $\langle v,C_i v\rangle$ is real. Hence $m+1\le 2D-1$ and $D\ge\lceil(m+2)/2\rceil$. This uses no phase gates.

## Checks and limits

[The numerical check](access.py) constructs the Clifford rotation, the compressed unitary and an independent density-matrix prediction. It also reconstructs the full complex branch matrix using only the indicated probabilities. The [saved output](access.txt) covers 22,344 transcripts at small horizons and 5,456 matrix entries including structural zeros. The 20-step numbers follow by proof. No million-dimensional simulation, hardware observation or full Lean formalization is claimed.

[The two-step test](Quarter.md) and [the calibration study](Reference.md) give a short-horizon alternative.

**Open.** Characterize the least dimension under signs and intermediate reads alone. Determine the best finite-error protocol. A microscopic theory must also account for how the observer acquires a phase reference, delivers a gate and maintains its memory.
