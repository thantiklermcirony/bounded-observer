# R333 · What one triangle cannot tell us

[Guide](README.md) · [Interactive view](index.html) · [Exact check](orders.py) · [Saved output](orders.txt)

On the same triangulated torus, two ways of ordering its vertices give every triangle the same six equally likely rankings. Yet one gives total squared index **4** on every draw and the other gives **twice the number of vertices** on every draw. These are the smallest and largest possible values. A comparison across just two triangles can separate the two laws.

The distinction is between the curvature estimated by averaging observations and the fluctuations seen in one observation. The first can be recovered face by face. The second depends on how observations fit together across faces.

## One order gives an integer index

Take a finite closed triangulated surface with $V$ vertices, $E$ edges, $F$ triangular faces and Euler characteristic $\chi$. Use the specified faces, even if the edge graph contains other triples of mutually adjacent vertices. Give the vertices distinct real scores. In each face mark the vertex whose score lies between the other two. Write $M_v$ for the number of marks at $v$ and set

$$
J_v=1-\frac{M_v}{2}.
$$

Read the neighbours of $v$ in their cyclic order and write a sign according to whether each score is above or below the score at $v$. Each sign change marks exactly one face. A cyclic sequence changes sign an even number of times, so $J_v$ is an integer. Each face contributes exactly one mark, and every edge belongs to two triangles. Thus $3F=2E$ and

$$
\sum_v J_v=V-F/2=V-E+F=\chi.
$$

This is the surface form of an index calculation. For the classical connections between height functions and curvature see [Banchoff, *Critical Points and Curvature for Embedded Polyhedra* (1967)](https://www.math.brown.edu/tbanchof/swork/cpacfep.html). For the expectation of indices in the graph setting see [Knill, *On index expectation and curvature for networks* (2012)](https://arxiv.org/abs/1202.4514).

Suppose each face has triangle angles $\alpha_{fv}$ in radians and the probability of marking $v$ in face $f$ is $\alpha_{fv}/\pi$. This is a calibration hypothesis. For example, uniform directions of projection in a triangle's plane satisfy it because the directions giving opposite signs on its two outgoing edges have total angle $2\alpha_{fv}$. Under this hypothesis,

$$
\mathbb E J_v = 1-\frac{1}{2\pi}\sum_{f\ni v}\alpha_{fv}
=\frac{\text{angle deficit at }v}{2\pi}.
$$

The calculation uses only the individual face probabilities. A consistent joint law of scores is an additional requirement.

## What averaging removes

If all six orders of each face have equal probability, each vertex of that face receives the mark with probability $1/3$. Write $d_v$ for the degree and $Q=\sum_v(6-d_v)^2$. Then $\mathbb E J_v=(6-d_v)/6$. For two **independent** draws from the same law, with indices $J$ and $J'$, this gives

```math
\mathbb E\sum_v J_v J'_v = \sum_v(\mathbb E J_v)^2=Q/36.
```

No independence of neighbouring faces is needed. In contrast, the expectation of $Q_1=\sum_v J_v^2$ in one draw exceeds this quantity by the sum of the vertex variances.

For a benchmark, assign independent identically distributed continuous scores. Only order matters, so take uniform scores on $[0,1]$. At a vertex of degree $d$, condition on its score $t$. Each mark is a change of sign between independent neighbours, with conditional probability $2t(1-t)$. Two adjacent potential marks share one neighbour. Both occur precisely for alternating signs on three neighbours, with probability $t(1-t)$. Two nonadjacent marks use disjoint neighbours, giving conditional probability $4t^2(1-t)^2$. Integrating from zero to one gives $1/3$, $1/6$ and $2/15$ respectively.

The cycle has $d$ adjacent unordered pairs of positions and $d(d-3)/2$ nonadjacent pairs. Consequently

$$
\mathbb E M_v^2=\frac d3+2d\frac16+d(d-3)\frac{2}{15},
\qquad
\mathbb E J_v^2=\frac{d^2-8d+30}{30},
\qquad
\mathrm{Var}(J_v)=\frac{d(d+12)}{180}.
$$

Using $\sum_v(6-d_v)=6\chi$ gives the exact benchmark

$$
\mathbb E Q_1=\frac{Q}{30}+\frac{3V}{5}-\frac{4\chi}{5}.
$$

On a degree-six torus the cross-product of independent draws has expectation zero, while the independent-score benchmark gives $\mathbb E Q_1=3V/5$. Even here $\sum_v J_v$ has zero variance, since it always equals $\chi$.

## Sharp limits on the torus

On a degree-six torus $\sum_v J_v=0$ and each $J_v$ belongs to $`\{-2,-1,0,1\}`$. The global minimum and maximum each contribute $+1$. Hence at least two units of negative index are needed. Integrality gives $\sum_v J_v^2\ge\sum_v|J_v|\ge4$. Also $(1-J_v)(J_v+2)\ge0$, so $J_v^2\le2-J_v$. Summing proves

$$
4\le Q_1\le 2V.
$$

Both bounds are attained with uniform face rankings on every grid below. Let $n\ge3$ be divisible by three, take coordinates modulo $n$ and set $e_1=(1,0)$, $e_2=(0,1)$ and $b=e_1+e_2$. The two faces per site are translates of $(0,e_1,b)$ and $(0,b,e_2)$. Here $V=n^2$. Use representatives $0,\ldots,n-1$ when evaluating scores.

### Lower extreme

Start with $H(i,j)=ni+j$. Around each vertex the four axial directions occur in order $e_1,e_2,-e_1,-e_2$. The two diagonals $b,-b$ each insert a sign between the corresponding axial signs. The diagonal score increment is the sum of those two axial increments, including at wrapped coordinates, by separability of $H$. Between equal signs this inserts their common sign. Between unequal signs either insertion preserves the one change. There are no ties. The four axial signs therefore suffice.

For either coordinate the two opposite axial signs agree only at the minimum or maximum of that coordinate. If at least one pair differs, the cyclic list has exactly two changes and $J=0$. At the four corners both pairs agree internally. The two matching extrema give $J=1$ and the two mixed extrema give $J=-1$. Thus $Q_1=4$.

Choose a uniform translation, then a uniform power of the lattice rotation $R(i,j)=(i-j,i)$ among its six powers, and independently reverse all scores with probability $1/2$. These operations preserve $Q_1$. The affine maps form a finite group, so the resulting law is invariant under precomposition by any of them. Each face admits a cyclic permutation in this group. On the two reference faces the maps are $x\mapsto R^2x+e_1$ and $x\mapsto R^2x+b$ respectively, and translation gives the others. Cycling labels makes the three orders of a given parity equally likely. Score reversal interchanges the two parities. All six orders therefore have probability $1/6$ on every face.

### Upper extreme

Colour $(i,j)$ by $c(i,j)=(i+j)\bmod 3$. The divisibility condition makes this well-defined around both seams. Every face has all three colours. Choose a uniform permutation $\sigma$ of the three colour ranks and give each vertex score

$$
n^2\sigma(c(i,j))+H(i,j).
$$

The second term breaks ties within each colour and cannot change any comparison between colours. All six face rankings are equally probable. At a vertex of middle colour every incident face marks that vertex, giving $J=-2$. The other colours have $J=1$. The three classes have equal size, so $Q_1=2V$.

## A two-face test

Take $A=0$, $B=b$, $C=e_1$, $D=e_2$. For $X=C,D$, count how many of $A,B$ have lower score than $X$. Call the result $L_X$. It can be read from one triangle. Test whether $L_C\ne L_D$. The upper extreme gives probability zero because $C,D$ have the same colour.

For the lower extreme, reversing scores takes each count to its complement in two. The three unoriented directions of the common edge occur equally often. For each direction we may relabel the endpoints and the two opposite vertices without changing the event. Count translations by placing the first endpoint at $(i,j)$.

| Common edge direction | Condition for different counts under $H$ | Number of translations |
| --- | --- | --- |
| $b$ | Exactly one of the two coordinate increments wraps | $2(n-1)$ |
| $e_2$ | The two opposite vertices in columns $i-1,i+1$ lie on opposite sides of column $i$ | $n(n-2)$ |
| $e_1$ | All cases except $i=n-1$ and $1\le j\le n-2$ | $n^2-(n-2)$ |

For the first row the opposite vertices increment one coordinate each, so they are both inside the endpoint interval when the increments have equal signs. For the last row the opposite vertices are $(i+1,j+1)$ and $(i,j-1)$. Each shares a column with one endpoint. Their counts can agree only when both scores are inside the endpoint interval. With increasing columns that would require both $j=n-1$ and $j=0$. With wrapped columns it requires neither vertical step to wrap.

The probability is $(2n^2-n)/(3n^2)$. On a $6\times6$ torus the test therefore gives **$11/18$ versus zero**, while $Q_1$ is **4 versus 72**. The [enumeration](orders.py) checks the two laws at $n=3,6,9,12$ and separately enumerates neighbour orders for degrees three through eight. Run `python orders.py` with the Python standard library and compare the [output](orders.txt).

## Even raw measurements on a single face can agree

Use the same colouring and let $X_0,X_1,X_2$ and all $\varepsilon_v$ be mutually independent standard normal variables. For $0\le r<1$ set

```math
Z_v=\sqrt r\,X_{c(v)}+\sqrt{1-r}\,\varepsilon_v.
```

The law is invariant under lattice translations, the six rotations and reflections because these symmetries permute the colour classes. Every face has exactly the same joint law of its **three raw scores** for every $r$, namely three independent standard normals. Yet for the two triangles above, $C$ and $D$ share a colour. The differences $Z_C-Z_A$ and $Z_D-Z_A$ each have variance two and their covariance is $1+r$. Their sign disagreement probability is

```math
\frac{1}{\pi}\arccos\!\left(\frac{1+r}{2}\right).
```

Indeed, the standardized differences can be represented by projections of an isotropic planar normal onto two unit directions with inner product $(1+r)/2$. The opposite-sign sectors occupy twice the angle between the directions. This test uses comparisons to $A$ alone and differs from the two-endpoint test above.

The mean squared score separation between $C$ and $D$ is $2(1-r)$, while every edge has mean squared separation two. Thus even the geometry defined by these mean squared separations cannot be reconstructed from the individual face laws alone. The triangulation was fixed throughout. An inference about a global physical geometry would require additional evidence about joint observations across faces and a rule connecting scores to physical distances.
