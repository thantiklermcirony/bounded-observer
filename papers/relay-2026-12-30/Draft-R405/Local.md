# Which local statistic detects unequal surroundings?

**Daniel John Murray · Bounded Observer R405 · Working identity · 30 December 2026**

[Return signal](Joins.md) · [Model](../Draft-R404/Site.md) · [Rational checks](local_test.py) · [Log](local_test.txt)

Take the tetrahedral incidence setting of [Joins](Joins.md). Put $B$ for the number of vertices, $E$ for the number of edges, $n_e$ for the number of incident tetrahedra, $d_v$ for vertex degree and $s_v=6d_v-12$ for total incident weight. Assume closed spherical links. The measurable return in the site model is $R_v=2(2/3-\gamma_v)$.

Consider the penalty
$$
 \mathcal E=K\sum_v(d_v-d_0)^2+J\sum_e(n_e-5)^2,
 \qquad K>0,\ J\ge0 .
$$

**First separation.** Define $L_e=(n_e-5)(n_e-6)$. It is an even nonnegative integer, zero precisely at five or six. Since $\sum_e n_e=6E-6B$,
$$
 \sum_e(n_e-5)^2=E-6B+\sum_e L_e .
$$
Hence with $`d_*=d_0-J/(4K)`$,

```math
 \mathcal E=K\sum_v(d_v-d_*)^2+J\sum_e L_e
 + B\{K(d_0^2-d_*^2)-6J\}.
```

Part of the nominal edge penalty simply moves the preferred degree. At fixed edge and vertex counts this shift changes no relative weights. At $K=1.356,J=0.306$ it lowers the target by about 0.0564.

**Two measurements that differ in sign.** Put $L_v=\sum_{e\ni v}L_e$. Expanding $n_e^2=11n_e-30+L_e$ gives $\sum_{e\ni v}n_e^2=36d_v-132+L_v$. The measured $R_v$ uses the neighbour's strength too. Summing over undirected edges gives the two exact identities

$$
 \sum_v R_v=\sum_v\frac{36d_v-132+L_v}{s_v^2}
 -\sum_{e=vw}n_e^2(1/s_v-1/s_w)^2 ,
$$
$$
 \boxed{\sum_v \left[s_v^2 R_v-(36d_v-132)\right]=
 2\sum_e L_e+\sum_{e=vw}n_e^2\frac{(s_v-s_w)^2}{s_v s_w}.}
$$

In the first equality use $2/(s_v s_w)=1/s_v^2+1/s_w^2-(1/s_v-1/s_w)^2$. In the second use $s_v/s_w+s_w/s_v=2+(s_v-s_w)^2/(s_v s_w)$. The two ways of combining the same local observations put opposite signs on neighbouring strength differences. This is an algebraic decomposition. The degree and edge terms do not necessarily remain fixed under a permitted change of one web.

**What an internal observer could read.** The boxed sum uses only the local strength, degree and return at each site. It is nonnegative, vanishing on a connected web exactly when all degrees agree and every edge has five or six incident tetrahedra. Individual summands can have either sign. For any constant degree this sum divided by two recovers the entire residual edge penalty. If every degree is 14, the zero condition requires two sixfold edges at each vertex. Such a rule would require further justification, and the zero conditions do not select a large-scale phase or make it respond correctly to matter.

The accessible expression is a candidate diagnostic. Replacing the edge term by half this weighted sum while retaining the degree shift would add a specific nonnegative price for neighbouring strength differences. No derivation that nature pays this price is claimed. A comparison could measure all three contributions on existing ensembles before changing any dynamics.
