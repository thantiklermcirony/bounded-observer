# One source, two answers, no finite limit on the history rank

**R515 · Exact construction and optimal first distinguishing experiment**

[Guide](README.md) · [Moments and transcripts](quadrature.py) · [Reproduction output](quadrature.txt)

Can the observer infer a finite space of all future distinctions just from having a finite set of buttons and outcomes? Here is a classical device with one preparation button and two signs. It passes all four probability tests of [Histories](Histories.md), with a uniform lower bound on the self-mean. Nevertheless, for every $n\ge1$ the following statements hold.

* A comparator with just $n$ hidden labels exactly reproduces every experiment using at most $2n$ fresh source inputs.
* At $2n+1$ inputs a particular comparison separates it from every linear model of dimension at most $n$ matching the earlier laws. The separation is in probability. One observation need not distinguish them.
* There is no finite-dimensional exact linear model for the full process.

This is a threshold for the **constructed process**. It is not a claim about every observer or every finite device.

## 1. An ordinary stochastic table with countably many labels

The labels are $i=0,1,\ldots$ with unit vectors $e_i$. Weight $t$ sums coordinates. Put

```math
\mu_i=2^{1-i},\qquad h_i=(4-2^{1-i})^{-1},\qquad
z_i=\tfrac38\,2^{-i},\qquad p_i=(z_i-z_{i+1})/h_i .
```

The only source draws from $p$. These are positive probabilities with sum one since $\sum_{j=0}^i\mu_j=1/h_i$ and $\sum_i\mu_i z_i=1$. A typical source record is small, but there is no fixed maximum length of a label.

For $i\le j$ define the ignored and signed returns by
$$
N(e_i,e_j)=(e_i+e_j)/2,\qquad J(e_i,e_j)=h_j e_i.
$$
Symmetrize and extend bilinearly. The two branches $(N\pm J)/2$ are positive since $h_j\le1/2$. They have total weight one together. Operationally choose which label to keep fairly. On the lower index report a sign with mean $2h_j$, on the other a fair sign, breaking ties by assigning these roles fairly. No external record of earlier trials is used.

Define $X_i(x)=\sum_{j\ge i}h_jx_j$. Then $X_i(J(x,y))=X_i(x)X_i(y)$ on basis inputs and hence on all absolutely summable records. Also $t(x)=\sum_i\mu_i X_i(x)$, and the $X_i$ separate records by differences. Consequently $J$ is associative and
$$
G(x,y)=\sum_i\mu_i X_i(x)X_i(y).
$$
This gives grouping and the same-source inequality. Reuse is automatic. Every normalized self-mean is at least $1/\sum_i\mu_i=1/4$ by Cauchy–Schwarz. Equivalently all basis pair means are at least one quarter.

## 2. What a sequence of signs measures

We have $X_i(p)=z_i$. With $\nu_i=\mu_i z_i=(3/4)4^{-i}$ the moments are
$$
m_k=t(p^{k+1})=\sum_i\nu_i z_i^k
=\frac{(3/4)(3/8)^k}{1-2^{-(k+2)}}\qquad(k\ge0),
$$
where products are signed returns. Thus $m_k$ is the mean product of all $k$ signs using $k+1$ inputs. The measure $\nu$ places mass $\nu_i$ at $z_i$.

For a fixed tree with $L$ leaves and a complete specified sign path, expand each branch into its ignored and signed terms. Only the term selecting $J$ everywhere can yield $m_{L-1}$. Its coefficient is $2^{1-L}$ times the product of the signs. Each use of $N$ takes a weight of one subtree and propagates the other, splitting the expression into weights of products with fewer leaves. Hence all remaining terms involve only lower moments. This proves the claim by induction, including the total probabilities of paths, without conditioning on a rare path. Choices made after a sign simply select a tree for each path. Discarded signs can be summed out. Independent experiments with a combined leaf budget give forests, whose path probabilities multiply.

The matrix $`H=(m_{i+j})_{0\le i,j<n}`$ is positive definite for every $n$. It integrates the square of a polynomial of degree below $n$, which cannot vanish on every one of the infinitely many distinct nodes unless zero. In a fixed finite linear comparison model let $Lx=J(x,p)$ for the fresh source $p$. A sequential comparison gives $m_k=tL^kp$ if it agrees with the device. Such a table factors through the model space via $tL^i$ and $L^jp$. Thus all sizes cannot fit a fixed finite dimension. This argument uses no associative law for the rival.

## 3. Building a finite rival that agrees through exactly twice its size

Use the monic polynomial $P_n$ of degree $n$ orthogonal to lower degrees for $\nu$. It exists since $H$ is positive definite. Its roots $a_0>\cdots>a_{n-1}$ are simple in $(0,z_0)$. Otherwise multiply by the polynomial whose factors are the distinct interior sign-changing roots. That lower-degree polynomial makes the product of constant sign and nonzero on some support points, contradicting orthogonality.

Let $\ell_i$ be the degree-$`n-1`$ Lagrange basis at those roots and $`q_i=\int\ell_i\,d\nu`$. Interpolation integrates degrees below $n$ exactly. Division by $P_n$ gives exactness through degree $2n-1$ by orthogonality. In particular $`q_i=\int \ell_i^2\,d\nu>0`$ and $\sum q_i=1$. This is the [Gaussian quadrature construction](https://dlmf.nist.gov/3.5#v). We need an additional step to turn its weights into physical sign probabilities.

Set

```math
\mu'_i=q_i/a_i,\quad h'_i=\left(\sum_{j\le i}\mu'_j\right)^{-1},
\quad p'_i=(a_i-a_{i+1})/h'_i,\quad a_n=0.
```

These source weights are positive and sum to $\sum q_i=1$. At the largest support point $\ell_0(z_0)\ge1$ by its product representation. Hence $q_0\ge\nu_0$ and $`\mu'_0\ge\nu_0/z_0=2`$. All $`h'_i`$ therefore obey the required upper bound $1/2$. The polynomial $(1-P_n(x)^2/P_n(0)^2)/x$ has degree $2n-1$ and equals $1/x$ at the nodes. Consequently $`\sum\mu'_i\le\int x^{-1}d\nu=4`$. Even the lower self-mean bound is preserved.

Use the same stochastic table on these $n$ labels. Its moments agree through $m_{2n-1}$, hence its entire transcripts agree through $2n$ leaves. The first gap, infinite minus finite, is

```math
E_n=\int P_n(x)^2\,d\nu>0,
```

since subtracting this monic square from $x^{2n}$ leaves an exactly integrated polynomial. This proof only uses the discrete measure defined here.

## 4. A sharp test against all linear rivals of the stated size

At $2n+1$ fresh inputs, for every complete tree and sign path $\sigma$ the difference in probability from the constructed finite rival is exactly
$$
2^{-2n} E_n \prod_{i=1}^{2n}\sigma_i .
$$
The total variation distance is $E_n/2$. Even adaptive pairing cannot improve this. A procedure using fewer inputs, stopping early or leaving several survivors can be completed by arbitrary further joins, then forgetting the new results. Randomizing the strategy cannot increase the bound.

For **any** model of linear dimension at most $n$ matching all earlier transcripts, build the sequential table through size $n+1$. The top-left block $H$ is invertible. Its last column above the corner is $`b=(m_{n+i})_{0\le i<n}`$, already fixed. Rank at most $n$ forces the last corner $b^\top H^{-1}b$, also the value of the constructed rival. See [Cut.corner](Inside.lean). Thus, against all such rivals, success with equal prior weight on the two alternatives is at least $1/2+E_n/4$ by choosing the infinite process on positive sign product in a sequential comparison. The explicit rival proves no strategy can guarantee more at this leaf budget.

| Rival labels | Inputs with complete agreement | First distinguishing count | Difference in expected sign product |
|---:|---:|---:|---:|
| 1 | 2 | 3 | 0.00918367 |
| 2 | 4 | 5 | 0.0000401368 |
| 3 | 6 | 7 | $6.1480\times10^{-8}$ |
| 4 | 8 | 9 | $2.8103\times10^{-11}$ |
| 5 | 10 | 11 | $3.5173\times10^{-15}$ |

The [calculation](quadrature.py) uses rational moment arithmetic and a separate replay with rational approximations to isolated roots. It also checks two closed forms using Cauchy determinants. For clarity, let $`H_j^{(s)}=(m_{s+i+k})_{0\le i,k<j}`$ and take $m_{-1}=4$. The two ratios are $\det H_{n+1}^{(0)}/\det H_n^{(0)}=E_n$ and $`\det H_{n+1}^{(-1)}/\det H_n^{(1)}=4-\sum\mu'_i`$. The first is the last Schur complement. The second eliminates all but the first entry, using the rank-$`n`$ quadrature table with that entry replaced by $`\sum\mu'_i`$. The other entries already agree. Both formulas in the code can be checked by factoring row and column powers of $3/8$ and applying the Cauchy determinant identity to $1/(1-2^{-(s+2+i+k)})$. The two-label gap is exactly $27/672700$ and all 275 ordered histories up to five leaves were checked.

This example separates exact inference from experimental power. Eleven inputs suffice for a nonzero discrepancy with five labels. The best one-trial advantage is then smaller than one part in a quadrillion. Nothing in this calculation gives a feasible experiment for measuring such a difference.
