# From port excursions to a Gaussian field

**R574 · An exact law at fixed port time.** There are two different statements here. An ideal continuous clock gives a classical distributional identity between the walk and a pinned Gaussian field. Even without that clock, a discrete observer can recover the covariance and stationary mass ratios from probabilities of simple excursion events. Neither statement supplies the signs of a Gaussian sample on a single walk.

## 1. The graph, clock and theorem

Use a finite connected graph with symmetric nonnegative weights $w_{ij}$, including allowed holds $w_{ii}$. Count each diagonal term once in $m_i=\sum_j w_{ij}$. Fix the common unit by $m_o=1$ at the port. Write $P_{ij}=w_{ij}/m_i$, $L=\mathrm{diag}(m)-W$, $I$ for the nonport sites, and

```math
 A=L_{II},\qquad G=A^{-1},\qquad b=(w_{io})_{i\in I}=A\mathbf1 .
```

Pinning makes $A$ positive definite by connectivity and the edge energy formula. The walk starts at $o$. At every epoch, including a hold, wait an independent exponential time of mean one before the next transition. Define

```math
 \ell_i(s)=\frac{1}{m_i}\int_0^s \mathbf1_{\{X_r=i\}}\,dr,\qquad
 \tau_t=\inf\{s:\ell_o(s)>t\}.
```

For each fixed $t>0$ take a centered Gaussian field $\eta$ with $\eta_o=0$ and covariance $G$ on $I$, independent of the walk. Then jointly over all sites,

```math
 \boxed{\displaystyle
 \left(\ell_i(\tau_t)+\tfrac12\eta_i^2\right)_i
 \ \stackrel{\rm law}{=}\
 \left(\tfrac12(\eta_i+\sqrt{2t})^2\right)_i .}
\tag{1}
```

This is the generalized second Ray–Knight theorem of [Eisenbaum, Kaspi, Marcus, Rosen and Shi](https://doi.org/10.1214/aop/1019160507). See also [Ding, Lee and Peres, Theorem 1.14](https://arxiv.org/pdf/1004.4371#page=10) for the graph formulation. The argument below fixes the clock, diagonal and normalization conventions used here. No priority claim is made.

## 2. Direct proof using one excursion

An excursion includes the transition out of $o$ and ends at the next discrete visit to $o$. A port hold gives an empty excursion. Let $N_i$ count visits to site $i\in I$ during one excursion, including repeated visits from holds. Conditional on the visited sites, each such visit contributes an independent exponential time divided by $m_i$. Its transform at $\lambda_i\ge0$ is $z_i=m_i/(m_i+\lambda_i)$. Set $\Lambda=\mathrm{diag}(\lambda_i)$ and

$$
 H(\lambda)=1-\mathbb E_o\prod_{i\in I}z_i^{N_i}.
$$

Viewed in port time, completed port epochs occur as a rate-one Poisson process. Its count through $t$ is independent of the attached excursions, including their nonport clock readings. The incomplete port epoch contributes no nonport time. Thus

$$
 \mathbb E_o e^{-\sum_{i\in I}\lambda_i\ell_i(\tau_t)}
 =\exp[-tH(\lambda)] .
\tag{2}
$$

Let $f_i$ be the transform starting at $i$ up to first reaching $o$, including the initial visit to $i$. First-step conditioning gives $f_i=z_i(P_{io}+\sum_{j\in I}P_{ij}f_j)$. Therefore $(A+\Lambda)f=b$ and

$$
 H=1-w_{oo}-b^\top f
 =\mathbf1^\top A\mathbf1-b^\top(A+\Lambda)^{-1}b
 =\mathbf1^\top\Lambda(\mathrm{Id}+G\Lambda)^{-1}\mathbf1 .
\tag{3}
$$

Here $\mathrm{Id}$ denotes the identity matrix. For the Gaussian field, completing the square in the exponent with precision $A+\Lambda$ yields, for a scalar $c$,

```math
 \mathbb E\exp[-(\eta+c\mathbf1)^\top\Lambda(\eta+c\mathbf1)/2]
 =\sqrt{\frac{\det A}{\det(A+\Lambda)}}\,
 \exp[-c^2 H/2] .
```

Indeed shifting the integration variable by $c\mathbf1$ leaves the linear term $c b$ and constant term $-c^2\mathbf1^\top A\mathbf1/2$. Set $c=\sqrt{2t}$ and compare with $c=0$ times (2). Independence on the left of (1) and uniqueness of the joint Laplace transform give the result. At the port both sides equal $t$.

Expanding (3) at zero gives $\mathbb E\ell_i(\tau_t)=t$ and $\mathrm{Cov}(\ell_i(\tau_t),\ell_j(\tau_t))=2tG_{ij}$. Identity (1) contains the full joint law at that fixed $t$. The auxiliary independent field on the left cannot be subtracted from both sides of an equality in law.

## 3. What can be read without a continuous clock?

At each visit to $i$ mark it independently with probability $1-z_i$. Keep only the bit saying whether **any** mark occurred before the return. Its success probability is $H$. A dyadic choice of $z_i$ requires finitely many independent fair bits per visit. A compulsory mark, $z_i=0$, is the hard-hit limit. Ignore sites with $z_i=1$. For the active set $J$, equation (3) reads

```math
 H=\mathbf1^\top\left[G_{JJ}
       +\mathrm{diag}_{i\in J}\frac{z_i}{m_i(1-z_i)}\right]^{-1}\mathbf1 .
\tag{4}
```

Indeed on $J$, $f=\mathbf1-G\Lambda f$ gives this linear system for the active coordinates of $\Lambda f$. Continuity gives compulsory marks. An empty active set gives $H=0$. A fixed mark probability selects a parameter depending on the site mass. Setting a desired normalized $\lambda_i$ in advance generally requires knowing $m_i$.

**One site.** Let $h_i$ be the probability of hitting $i$ in one excursion, $c_i$ the probability of at least one fair mark at $i$ and $a_i$ the probability of exactly one visit there. Then

$$
 G_{ii}=1/h_i,\qquad
 m_i=(1/c_i-1/h_i)^{-1}=h_i^2/a_i .
\tag{5}
$$

The first two formulas are (4). For the last, differentiating the single-site transform at zero gives $\mathbb E N_i=m_i$. Conditional on a first hit, $N_i$ is geometric on the positive integers by the Markov property at each visit. Its probability of stopping after a given visit is $h_i/m_i$. Thus $a_i=h_i^2/m_i$. Even the fair coin is optional. The exactly-one test only needs to distinguish zero, one and two-or-more visits.

**Two sites.** Let $h$ denote the probability of hitting $i$ or $j$ in one excursion, including a hit on both. Put $a=1/h_i$, $b'=1/h_j$, $g=G_{ij}$. Equation (4) gives

$$
 h=\frac{a+b'-2g}{ab'-g^2},\qquad
 \boxed{\displaystyle G_{ij}=\frac{1-\sqrt{(h/h_i-1)(h/h_j-1)}}{h}.}
\tag{6}
$$

To fix the sign, $G_{ij}$ is the expected normalized occupation of $j$ from $i$ until hitting $o$, since $(\mathrm{Id}-P_{II})^{-1}\mathrm{diag}(1/m_i)=G$. First hitting $j$ and using symmetry give $0\le g\le\min(a,b')$. Therefore $1-hg=(a-g)(b'-g)/(ab'-g^2)\ge0$. Squaring gives the radicand in (6). Nested hit events can make it zero. If both sites are marked independently with probability $1/2$ per visit, replace $h_i,h_j,h$ by the corresponding mark probabilities. The two diagonal entries in (4) increase by $1/m_i,1/m_j$, leaving $g$ unchanged, so the same root works.

## 4. The reconstruction and its limits

Given all site identities and the population probabilities in (5)–(6), invert $G$ to recover $A$. Then $w_{ij}=-A_{ij}$ for distinct nonport sites, $w_{ii}=m_i-A_{ii}$, $`w_{io}=(A\mathbf1)_i`$ and $w_{oo}=1-\mathbf1^\top A\mathbf1$. This also recovers the pinned Gaussian contrast variance $G_{ii}+G_{jj}-2G_{ij}$ in port units.

This is an identification statement. Finite data can miss rare visits, and in general neither clock time nor visits per excursion have a fixed cap. A skipped self-transition changes the meaning of a visit count. Partial site access only determines the corresponding covariance submatrix and visible masses by this argument. Parallel edges contribute their sum. No winding labels, absolute conductance scale, physical measurement coupling or time evolution of a signed Gaussian field follow from these probabilities.

## 5. Exact checks

Run `python localtime.py` with the Python standard library. The [script](localtime.py) solves the direct mark recursion and (4) on four networks for all survival probabilities in $`\{0,1/4,1/2,3/4,1\}`$ at each site. [Results](localtime.txt) cover 780 gate settings. For the 340 finite-parameter settings the determinant ratio and Laplace exponent from Gaussian completion agree exactly in rational arithmetic. The script recovers the full normalized weights, checks the square-root sign for both hard and fair marks, and separately solves the probability of exactly one visit. The examples include equal leaves, nested targets, cross links and holds.

For a concrete failed shortcut take $w_{oi}=1$, $w_{ii}=2$ and $w_{oo}=0$. The number of visits to $i$ before return is geometric with success probability $1/3$. At $\lambda_i=1$ the normalized exponential survival per visit is $3/4$, giving $H=1/2$. Omitting division by $m_i=3$ gives survival $1/2$ and $H=3/4$. The clock normalization changes a measurable probability.
