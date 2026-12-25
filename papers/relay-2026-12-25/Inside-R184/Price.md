# Does each step of a perfect transfer cost the same mean energy?

**Daniel John Murray · Bounded Observer · R184 · Sharp energy bounds**

[Guide](README.md) · [Main](Main.md) · [Exact checks](price.py) · [Transcript](price.txt)

A time-independent Hamiltonian moves a state perfectly across $L$ links in time $T$. Must the launch energy above the spectral floor be at least $\pi\hbar L/(2T)$?

**No.** The minimum-bandwidth transfer spends that much when the occupied energies start at the floor. Allowing a wider spectrum changes the optimization. A very small population at high energy can enforce many exact cancellations at small cost in the mean.

Here $L$ counts links between layers $0,\ldots,L$. Set $X=(K-\inf\sigma(K))T/\hbar$ for a bounded self-adjoint block tridiagonal Hamiltonian $K$. Start with a unit vector $\psi$ in layer zero and require $e^{-iX}\psi$ entirely in layer $L$. Optimize over all such systems and layer sizes, allowing arbitrarily large finite bandwidths. The entries below are in units of $\hbar/T$.

| Class | Sharp infimum of the launch mean $\langle X\rangle$ | Attainment |
|---|---|---|
| One link | $\pi/2$ | Yes |
| Scalar path, $L\ge2$ | $\pi$ | Only at $L=2$ |
| General blocks, $L\ge2$ | $`3.07422779<C<3.07422780`$ | Never |

The general infimum already holds with one dimension in every layer except the last, where two suffice. The proof below identifies $C$ by an exact two-variable minimum. The result charges the initial mean alone. It gives no uniform bound on interaction strengths, energy variance or robustness of the required transfer.

## 1. Four sites disprove the proposed price

In units of $\pi\hbar/(4T)$ take the tridiagonal matrix with diagonal $(5,11,11,5)$ and adjacent entries $(\sqrt{15},8,\sqrt{15})$. In units of $\pi\hbar/T$ its reflection-even energies are $1,5$ and the odd energies are $0,2$, by folding the matrix into two blocks of size two. Thus the evolution at $T$ is minus the reflection. The endpoint mean is $5\pi\hbar/(4T)$, below the proposed $3\pi\hbar/(2T)$. The occupied bandwidth rises to $5\pi\hbar/T$.

## 2. The exact moment problem

Let $\mu$ be the spectral probability measure of $X$ at launch. Write

```math
 m_k=\int x^k e^{ix}\,d\mu(x).
```

Since $X^k\psi$ cannot have reached layer $L$ for $`k<L`$, pairing it with the final state gives $m_0=\cdots=m_{L-1}=0$. For an unbounded generator the general lower bound with $L\ge2$ still holds whenever these first two moments vanish. For example, finite mean suffices if the quadratic form has zero pairing between vectors in the two separated end layers. The final state stays in the form domain and its form pairing with the initial state gives $m_1$.

Conversely, any finite positive atomic probability law with these moment zeros yields a block tridiagonal example. On $L^2(\mu)$ let $X$ multiply by $x$ and launch the constant function one. Orthonormalize the monomials by increasing degree. Multiplication by $x$ is tridiagonal by degree and symmetry. Use one vector in each of the first $L$ layers and group all remaining vectors as the last layer. The moment zeros make $e^{-ix}$ orthogonal to every earlier layer. This proves sufficiency and also allows a choice of output direction by a unitary basis change in the last layer.

**Carrying the program.** Tensor this marker with the data space of [Main §2](Main.md). Conjugate the marker generator by the unitary applying the cumulative gate $F_k$ on every vector of layer $k$. A hop from layer $k-1$ to $k$ then carries exactly $G_k$, and a transition within one layer carries the identity. This preserves the marker energy and the completion statistics for every data input. The data energy adds separately when the gates commute with the free data generator. The extra output dimension in the general construction can be ignored when reading the program result.

For one link integrate $x\ge(\pi/2)(1-\cos x)-\sin x$ using $m_0=0$. On $[0,2\pi]$ the derivative of the difference factors as $2\cos(x/2)(\cos(x/2)-(\pi/2)\sin(x/2))$, giving minima at $0,\pi$. Later periods increase the difference. Equal mass at $0,\pi$ attains equality.

## 3. Scalar paths

A diagonal phase change makes a scalar path real. More generally suppose both endpoints are real rays in a basis where $K$ is real. For real representatives $e^{-iX}\psi=e^{i\alpha}\phi$, conjugating and combining the two equations gives $e^{2iX}\psi=e^{-2i\alpha}\psi$. The spectral theorem puts the occupied law on $-\alpha+\pi\mathbb Z$, even without a prior pure-point assumption. Subtract the lowest occupied phase energy, which preserves all moment zeros and can only lower the mean. The occupied $x$ now equal $\pi n$ with $n$ a nonnegative integer.

The identity $m_0=0$ gives half the weight to odd $n$. The identity $m_1=0$ makes their contribution to the mean equal to the even contribution. Hence $\langle x\rangle\ge\pi$. Equality puts all odd mass at one. For $L\ge3$ the additional $m_2=0$ then forces the even contribution to $n(n-1)$ to vanish, which puts all even mass at zero and contradicts $m_1=0$.

For sharpness use increasing integers $n_0,\ldots,n_L$ starting at zero with alternating parity. Give node $n_i$ weight proportional to $1/\prod_{j\ne i}|n_i-n_j|$. The signed moments through degree $L-1$ vanish by taking the leading coefficient of the Lagrange interpolation formula. The realization in §2 is a scalar path. Starting with $0,1,2$ gives mean $\pi$. Appending a sufficiently large node $M$ of the required parity changes the mean arbitrarily little. After multiplying the new raw weights by $M$, each earlier raw weight acquires the factor $M/(M-n_i)$ and the appended weight is $O(M^{-L})$. Its first moment tends to zero for $L\ge2$. Repeat finitely many times.

## 4. A universal lower bound for blocks

Consider triangles of three phase points $0,a,b$ with

```math
 0<a<\pi<b<a+\pi .
```

Their unique positive probabilities giving $m_0=0$ are proportional in that order to $\sin(b-a),-\sin b,\sin a$. Use expectations in this three-point law to define
$$
 C=\min_{a,b}\left(\mathbb E x+|\mathbb E(xe^{ix})|\right).             \tag{1}
$$
The minimum is interior. The pair $a=2.9813893755$, $b=5.719803139$ gives a value below $3.07422780<\pi$ as certified below. On taking any limit towards the boundary, pass to a subsequence of convergent probabilities. The zero phase moment forces equal mass on opposite phases, possibly splitting the phase at zero between $0$ and $2\pi$. Substitution gives a limiting objective of at least $\pi$. Compactness now gives an interior minimum.

Fix such a minimizer. Write $v=\mathbb E(xe^{ix})$. Its imaginary part is $p_a(a-b)\sin a<0$. Define $e^{i\theta}=-v/|v|$, so $0<\theta<\pi$. Set
$$
 F(x)=x(1-\cos(x-\theta)).
$$
The first variation of (1) equals the first variation of $\mathbb E F(x)$ with $\theta$ held fixed, by differentiating the modulus at the nonzero $v$. Interpolate $F$ at $0,a,b$ by a trigonometric polynomial of degree one. This exists uniquely since the three phase points are distinct. Its value at zero and its expectation give the form
$$
 D(x)=C(1-\cos x)+B\sin x .
$$
The expectation of this fixed polynomial is $C$ for every admissible triangle. Varying $a$ and $b$ separately in $\mathbb E(F-D)$, all derivatives of the weights multiply zeros. Stationarity gives $F'(a)=D'(a)$ and $F'(b)=D'(b)$.

**These contacts give a global inequality.** On $`0<x<2\pi`$ put $t=\cot(x/2)$, $h=\cot(\theta/2)$ and use $`\mathrm{arccot}\,t\in(0,\pi)`$. Division of $F-D$ by $1-\cos x$ gives
$$
 \sin^2(\theta/2)J(t)-C-Bt,\qquad J(t)=2\mathrm{arccot}(t)(t-h)^2 .
$$
Direct differentiation yields

```math
 J'''(t)=4\,\frac{(1-3h^2)t^2-8ht+h^2-3}{(1+t^2)^3}.
```

Thus $J'''$ has at most two real zeros counting multiplicity. The function $J''$ tends to zero at positive infinity. It too has at most two zeros counting multiplicity. Indeed any three would force two zeros of $J'''$ by Rolle's theorem and a further zero beyond the last, since $J''$ returns towards zero without being identically zero.

The displayed difference from a line already has two double zeros from $a,b$. Any extra zero or higher multiplicity would give at least three zeros of its second derivative. It is positive near negative infinity, where $J$ grows quadratically. Consequently it is positive except at those two contacts. At $x=0$ the original functions agree. Each extra period increases $F-D$ by $2\pi(1-\cos(x-\theta))\ge0$.

There are no later equality points. A repeated equality would have to start at one of $0,a,b$ with $\cos(x-\theta)=1$. Only $a$ could equal $\theta$. But then $F(a)=F'(a)=0$ and $D$ has a double zero at $a$ as well as a zero at zero, impossible for a nonzero degree-one trigonometric polynomial.

Integrating $F\ge D$ against any launch law with $m_0=m_1=0$ proves $\langle X\rangle\ge C$. Equality would require support on $0,a,b$ with the unique triangle probabilities. Their $m_1=v$ is nonzero, proving strictness.

## 5. Sharpness at every finite distance

The minimizing triangle has a nonzero first moment $v$ with phase. To cancel it, add a very high energy of the appropriate phase. Its probability tends to zero but its mean contribution tends to $|v|$. All later cancellations can be made at vanishing additional cost.

Here are the details ensuring **exact** moment zeros. Start with fixed low nodes $0,a,b$ and vary their three weights. The Jacobian of normalization and the two real components of $m_0$ is invertible by noncollinearity. Inductively suppose the current parameters solve normalization and $m_0,\ldots,m_{k-1}=0$ with invertible real Jacobian, while $m_k\ne0$. For $k\ge1$ introduce a new node $Y+\alpha$ of weight $u/Y^k$, with $Y=2\pi N$ large. Its contribution to $m_j$ is
$$
 u e^{i\alpha}(1+\alpha/Y)^j (1/Y)^{k-j},\qquad j\le k.
$$
Its normalization contribution is $u/Y^k$. Regard these expressions as smooth functions of $1/Y$ near zero, evaluating the final solutions only at the allowed integers $N$. At zero the earlier equations are untouched and the new equation is $m_k+u e^{i\alpha}=0$. Choose $u=|m_k|>0$ and the corresponding phase. The enlarged Jacobian is block triangular with an invertible last two-by-two block, since $u>0$.

The implicit function theorem now solves every equation exactly for sufficiently large $N$, keeping positive probabilities and distinct nodes. The next moment has leading term $u e^{i\alpha}Y$ with nonzero limiting coefficient. This permits the next induction step. The mean added tends to $|v|$ for $k=1$ and to zero thereafter. At each step choose the error in the limiting mean as small as desired before proceeding to the next step. Through $k=L-1$ the final law has $L+2$ nodes and mean arbitrarily close to $C$. Section 2 realizes it on the stated layers.

## 6. Numerical certificate and imperfect transfer

The [rational replay](price.py) brackets (1) without trusting a numerical optimizer. It verifies the upper triangle by Taylor bounds. For the lower certificate take $m=3.0742277986128$, $`b_*=-2.727805827668`$ and $`\tan(\theta_*/2)=0.1427596775815`$. The replay proves

```math
 x(1-\cos(x-\theta_*))-m(1-\cos x)-b_*\sin x>-10^{-9}
```

on $[0,7]$, hence on the whole nonnegative axis by the period comparison. It uses degree 48 sine and cosine polynomials with remainder at most $7^{49}/49!$ and adaptive chord bounds with absolute second derivative below 16. Taking the triangle expectation bounds (1) below by $m-10^{-9}$. This certificate uses rational half-angle data independent of the minimizing triangle.

If the final layer instead has probability at least $1-\epsilon$, Cauchy–Schwarz gives $|m_0|\le\sqrt\epsilon$ and $|m_1|\le\sqrt{\epsilon\langle X^2\rangle}$ for $L\ge2$. The same certificate yields

```math
 \langle X\rangle \ge m-10^{-9}
 -\sqrt\epsilon\left(\sqrt{m^2+b_*^2}+\sqrt{\langle X^2\rangle}\right).
```

An upper bound on the second moment makes this useful. The high energies in §5 explain why such control matters.

For comparison, suppose the occupied spectrum has width at most $L\pi$ in these units. Translate it to start at zero, preserving the moment zeros. On $[0,L\pi]$ the function $\sin x\prod_{j=1}^{L-1}(j\pi-x)$ is nonnegative, with zeros precisely at the grid points $k\pi$. Its expectation vanishes by the imaginary moment equations. Thus the law lies on that grid. The probability polynomial $\sum_{k=0}^L p_k z^k$ has a root of order at least $L$ at $-1$ by the real moment equations applied to falling factorials. Normalization forces $((1+z)/2)^L$. The occupied width is therefore exactly $L\pi$ and the mean is halfway across that range. This is the additional constraint behind the linear price.

## Related limits

The one-link calculation belongs to the [Margolus–Levitin bound](https://arxiv.org/abs/quant-ph/9710043). [Levitin and Toffoli](https://arxiv.org/abs/0905.3417) study orthogonalization with both mean and variance constraints. Here extra zeros of the phase moments encode layers that must be traversed. They change the optimization. The argument above and its extensions in [Spread](Spread.md), [Band](Band.md) and [Rigidity](Rigidity.md) stand on their mathematical assumptions. No exhaustive priority claim is intended.
