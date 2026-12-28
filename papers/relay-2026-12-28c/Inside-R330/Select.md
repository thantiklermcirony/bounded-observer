# Which spectral energies can be counted locally?

**R330 · Classification on finite paths · Written proof for review · [Calculation](selectlaw.py) · [Results](selectlaw.txt)**

The [four-arrangement test](Offset.md) cancels every scalar charge inspecting only one of two distant changes. Here it gives an exact classification. A charge allowed to see one neighbour on either side can reproduce every polynomial spectral energy through degree seven. At degree eight, a chain of four sites already detects what that reader misses.

## 1. The question and the threshold

Let $L_n$ be the Laplacian of the path on $n$ vertices. The off-diagonal entries on edges are $-1$, and the diagonal is the degree. Consider

```math
 M=xI+tL_n+\mathrm{diag}(u_1,\ldots,u_n),\qquad
 F=\mathrm{tr}\, f(M)=\sum_{k=1}^n f(\lambda_k(M)).
```

The same real analytic function $f$ on $(0,\infty)$ is used throughout. Take $x>0$, small positive $t$ arbitrarily close to zero and independently variable small real labels $u_i$. Keep $M$ positive definite. Distance is the number of edges along the path.

For a fixed integer $R\ge0$ a local scalar sum means

```math
 F=\sum_{i=1}^n B_i\big((u_j)_{|j-i|\le R}\big).
```

The functions may depend on $n,i,x,t$ and the fixed background graph. Constants are allowed. No function may consult any other labels, even through a fitted parameter. No smoothness of the individual functions is required. We are testing locality in the **variable labels**. Changing the graph or treating edge weights as independently variable labels would change the problem.

**Theorem.** Such sums exist for all lengths, all $x>0$ and all the stated small variations if and only if $f$ is a polynomial of degree at most $4R+3$.

**Necessity.** Set $n=2R+2$. The endpoints are $2R+1$ edges apart. Change only their labels to $a,b$ and form

$$
 \mathcal D F=F(a,b)-F(a,0)-F(0,b)+F(0,0).
$$

Every allowed summand cancels. Put $B=tL_n+aP_1+bP_n$, where $P_i$ projects onto site $i$. By diagonalizing $B$, the Taylor expansion is

```math
 \mathrm{tr}\, f(xI+B)=\sum_{k\ge0}\frac{f^{(k)}(x)}{k!}\mathrm{tr}\, B^k .
```

Each trace term is a sum over rooted closed walks of $k$ steps. A factor $a$ or $b$ requires a stationary step at its own endpoint. A walk using both must also cross every edge in both directions. The shortest possible length is therefore $2+2(n-1)=2n$.

At this length each endpoint has exactly one marked step. Starting with the $a$ step, the walk must travel straight to the other endpoint, take the $b$ step and return. There are exactly $2n$ choices of root in the trace. The unique marked $a$ step distinguishes the rotations, and reversal gives no second walk starting there. The $2n-2$ edge signs multiply to $+1$. Consequently

```math
 [a b\,t^{2n-2}]\,\mathcal D F=\frac{f^{(2n)}(x)}{(2n-1)!}.
```

No higher degree can affect this coefficient because $B$ is homogeneous in the three changes. Vanishing on the small variations forces $f^{(2n)}(x)=0$ for every $x$, proving the bound. Even an open interval of $x$ suffices by analyticity. With independently variable labels a small common change of all labels can itself supply this interval.

**Sufficiency.** Expand each power of $M$ into walks. If a monomial uses labels at two extreme sites distance $d$ apart it needs at least $2d+2$ steps. With at most $4R+3$ steps this forces $d\le2R$. Assign the monomial to the integer part of the midpoint of its extreme marked sites. Every label it uses is within radius $R$ of that vertex. Assign a single-label term to that site and an unmarked term to its root. Background-only excursions need no additional label information. Summing these assignments gives the desired local formula.

## 2. How good can a local approximation be?

At fixed $x$, restrict $0\le t\le\epsilon$ and $|u_i|\le\epsilon$. The best uniform error **per site**, taking all lengths, is of order $\epsilon^{4R+4}$ as $\epsilon$ tends to zero whenever $f^{(4R+4)}(x)\ne0$.

For the upper bound, $`\|L_n\|\le4`$ follows by bounding the sum of squared neighbour differences by four times the squared vector norm. Hence the eigenvalues are within $5\epsilon$ of $x$. Truncating the Taylor expansion at degree $4R+3$ gives a local sum and the claimed uniform order of error after division by $n$. For the lower bound take the path above with $a=b=t=\epsilon$. The four-reading difference has leading term $f^{(2n)}(x)\epsilon^{2n}/(2n-1)!$. At least one of the four errors per site is at least $|\mathcal D F|/(4n)$. A zero derivative at a particular background can suppress this leading test.

For a single square root $f(z)=\sqrt{m^2+v^2z}$ there is also a bound at fixed $t\ge0$. If $`|u_i|\le\delta<x`$ and $v\ne0$, set

$$
 C=m^2+v^2(x+2t),\qquad q=\frac{v^2(2t+\delta)}{C}<1.
$$

The binomial expansion about $x+2t$ has dimensionless argument at most $q$ in magnitude. Since its coefficients have magnitude at most one, a radius-$`R`$ sum gives error per site at most $`\sqrt C\,q^{4R+4}/(1-q)`$. A local approximation can be accurate even when exact locality is impossible.

## 3. Which combinations cancel?

Take a finite signed sum

$$
 f(z)=P(z)+\sum_i c_i\sqrt{m_i^2+v_i^2z}
$$

with a polynomial $P$. Terms with $v_i=0$ are constant. For every distinct squared ratio $b=m_i^2/v_i^2$ among the remaining terms, put

$$
 w_b=\sum_{i:m_i^2/v_i^2=b} c_i|v_i|.
$$

**Corollary.** Exact locality holds precisely if every $w_b=0$ and $P$ has degree at most $4R+3$. In particular equal total weight across different ratios does not suffice.

Indeed the nonconstant roots sum to $\sum_b w_b\sqrt{z+b}$. If this is a polynomial, choose an integer $k$ above its degree. With $s$ distinct ratios, take derivatives of orders $k$ through $k+s-1$ at any positive $z$. Divide each row by the nonzero derivative coefficient of the square root. The resulting system has unknowns $w_b(z+b)^{1/2-k}$ and Vandermonde nodes $1/(z+b)$. Distinct nodes force all unknowns to vanish. The converse is substitution. This tests scalar energy sums only. The theorem does not identify a particle spectrum.

### For these sums, one fixed coupling suffices

The corollary even holds at **one fixed $t>0$ and one background $x>0$** if the labels range independently over a neighbourhood of zero. Take just $n=2R+2$. A common label shift varies the background $y$ in a small interval about $x$. The mixed derivative in two additional end labels must vanish there. It is analytic for $y>0$, so it vanishes at every positive $y$. Analyticity here follows by expanding each matrix square root about a positive scalar large enough that the binomial expansion converges in norm in a neighbourhood of the matrix.

To see what this implies let $A=tL_n+aP_1+dP_n$ and define

$$
 T_k(b)=[ad]\mathrm{tr}(A+bI)^k.
$$

The walk count gives zero for $k<2n$. For $k\ge2n$, expanding in $bI$ shows that $T_k$ has degree $k-2n$ and leading coefficient $`\binom{k}{2n}\,2n\,t^{2n-2}`$. At large $y$ the contribution of the roots to the mixed derivative is

$$
 \sum_{k\ge2n}\binom{1/2}{k}y^{1/2-k}\sum_b w_b T_k(b).
$$

It tends to zero. The contribution of $P$ is a polynomial in $y$, so must vanish identically. Its highest term would be nonzero by the same walk count if $\deg P\ge2n$. Uniqueness of the convergent power series in $1/y$ after removing $\sqrt y$ now gives $\sum_b w_b T_k(b)=0$ at every order. The first $s$ such polynomials span degrees zero through $s-1$. Interpolating the indicator of each distinct ratio forces every weight to vanish. This argument uses exact equality on an open set of labels. A finite collection of noisy measurements cannot justify the analytic continuation.

## 4. A finite fermion and a separate oscillator comparison

Let $D$ be the edge difference matrix with $D^\ast D=L_n$. For one species take

```math
 Q=\begin{pmatrix}
 \mathrm{diag}\,\sqrt{m^2+v^2(x+u_i)}\\
 |v|\sqrt t\,D
 \end{pmatrix},\qquad
 h=\begin{pmatrix}0&Q^\ast\\Q&0\end{pmatrix}.
```

Then $Q^\ast Q=m^2I+v^2M$. For $v\ne0$ the singular values of $Q$ are positive. Each singular pair gives energies $\pm\sqrt{m^2+v^2\lambda_i(M)}$ and the remaining $n-1$ levels are zero. In the finite noninteracting fermion model at **fixed particle number $n$**, filling the negative levels gives ground energy $`-\mathrm{tr}\,\sqrt{m^2I+v^2 M}`$.

A different model uses harmonic oscillators with these frequencies. Each ladder has levels $(j+1/2)\omega$, $j=0,1,\ldots$. Its ground contribution is half the positive trace. Two such oscillator families cancel one filled fermion family. So does one oscillator family with both $m$ and $|v|$ doubled. This comparison has finitely many modes and **infinite oscillator ladders**. The cancellation concerns ground energies only, under the assumed spectra and conventions. Neither a common physical clock nor the coupling of these terms to gravity has been derived.

Run `python -B selectlaw.py` with NumPy. The checks use exact integer powers, rational square-root series bounds, a separate walk assignment and numerical diagonalizations. For $R=0,\ldots,5$ the equal-weight difference $\sqrt M-\sqrt{3I+M}$ retains a strictly negative mixed trace contrast in the test. All checks are synthetic. No physical observations enter the theorem.
