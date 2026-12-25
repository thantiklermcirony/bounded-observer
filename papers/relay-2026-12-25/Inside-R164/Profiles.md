# How many controls reveal a hidden interaction?

**R164 · Two calibrated profiles on a known register of spinors**

[Overview](README.md) · [Verification](Checks.md) · [Exchange](Exchange.md) · [Replay](profiles.py) · [Results](profiles.txt)

Two spins can exchange their states while every collective control commutes with the exchange. A relative control can expose it. Here we ask how much of an arbitrary interaction can remain hidden when there are many spins. The answer depends on which sites the controls distinguish and which preparations the experimenter can repeat.

Three results use the same two control profiles.

* **Find the independently moving groups.** For a fixed device with $n$ spins, $n^2+n+2$ exact probabilities suffice almost surely. Each measurement compares two moving copies. The number of repetitions needed to estimate each probability is a separate question.
* **Identify the drift.** Two profiles suffice to determine an arbitrary time-independent Hermitian drift up to one scalar. One profile cannot give this guarantee. Recovering all the coefficients is more demanding than finding independent groups.
* **Bound what could be hidden.** A different order comparison gives a finite-error bound on the size of the drift relative to the zero-drift model. The strength and duration of the controls enter the bound.

These are conditional results in a specified finite quantum model. We use elementary matrix, representation and response arguments and make no claim of priority for the methods. There are no laboratory data here.

## 1. What is supplied

Assume a known full carrier of $n\ge1$ labelled two-level systems, dimension $D=2^n$. Use units with $\hbar=1$ and a fixed calibrated frequency as one unit. Write $X_j,Y_j,Z_j$ for the Pauli operators at site $j$. The unknown drift $K$ can include arbitrary local terms and interactions of any order. Three settings are available,

$$
K,\qquad K+F,\qquad K+R,\qquad
F=\sum_{j=1}^n X_j,\quad R=\sum_{j=1}^n j Z_j .
$$

Thus the controls added to the drift are a common field and a field with a calibrated gradient. We assume exact addition in the same frame under switches. We do not assume that the drift can be turned off. The gradient is a significant resource. Its largest site coefficient is $n$ and its spectral half-width is $n(n+1)/2$. Rescaling it to fit a power budget changes the estimates below.

Two independent identical copies can be prepared in the same specified pure product state. The sites must be independently preparable even though the dynamics only needs two added profiles. Both copies run for the same elapsed time and the final swap expectation is accessible. For pure outputs this is their squared overlap. One trial returns $+1$ or $-1$. The probability of the negative result is half the deficit of the expectation from one.

For $A=F$ or $R$, run one copy at baseline for time $s+u$. On the other run baseline for time $s$ and then add $A$ for time $u$. Record

$$
p_A(s,u,\psi)=
|\langle\psi|e^{i(s+u)K}e^{-iu(K+A)}e^{-isK}|\psi\rangle|^2.
\tag{1}
$$

Throughout, a probability $p_A$ denotes the pure-state transition probability, recovered as one minus twice the negative swap frequency in the large-sample limit. The inverse in this formula comes from the inner product. Both physical paths are forward. Unknown environment factors, varying generators within a hold, a switch that resets a state, or access to only a restricted sector can invalidate the inference.

## 2. A short experiment for independently moving groups

Choose two pure states at each site, labelled 0 and 1. For a subset $T$ let $\psi_T$ use choice 1 at those sites and choice 0 elsewhere. Draw the choices and two positive durations $s,u$ jointly with a density on open sets of the product of Bloch spheres and times. Make the draw independently of a fixed device and keep it for all the readings. For each profile use the empty set, each singleton and each pair. Abbreviate the probabilities in (1) by $p_A(T)$.

For every pair $j,k$ compute

```math
d_A(j,k)=p_A(\varnothing)p_A(\{j,k\})-p_A(\{j\})p_A(\{k\}).
\tag{2}
```

Join the two sites if either profile gives a nonzero value. Read the connected components of this graph, retaining isolated vertices.

**Claim.** Almost surely these components give the finest partition into groups on which $K$ is a sum of separate drifts. There are $2(1+n+\binom n2)=n^2+n+2$ probabilities, even if the drift includes many-body terms. An edge in this finite comparison need not be a direct interaction. The six-site [example](profiles.txt) includes an extra edge through an intermediate spin.

Expand $K$ in Pauli strings. The support of a string consists of its nonidentity sites. The true groups are the connected components obtained by joining every pair contained together in the support of any nonzero coefficient. Indeed the strings form a basis, so a partition permits a sum of separate drifts exactly when every nonscalar string stays within one part.

Across distinct true groups all three evolutions act by tensor products. Equation (1) factors into a product of probabilities on those groups. Therefore (2) vanishes whenever $j,k$ are in distinct groups. This direction needs no genericity. To prove that the experiment misses no true group we first establish what the short-time response measures.

### 2.1 The first response that depends on the drift

Put $A_K(s)=e^{isK}Ae^{-isK}$ and $B_A=i[K,A]$. For fixed $s$,

```math
p_A(s,u,\psi)=1-u^2\mathrm{Var}_\psi A_K(s)+O(u^3).
```

Indeed the relative unitary has derivative $-i A_K(s)$ at $u=0$. Project its action on $\psi$ perpendicular to $\psi$ and square the norm to get the loss of overlap. Thus the following response is linear in the drift,

$$
g_A(\psi)=-\tfrac12\partial_s\partial_u^2 p_A(0,0,\psi)
=\langle AB_A+B_A A\rangle_\psi
 -2\langle A\rangle_\psi\langle B_A\rangle_\psi .
\tag{3}
$$

Consequently $-\tfrac12\partial_s\partial_u^2 d_A(j,k)$ at zero is the mixed difference of $g_A$ for the two changed sites. No first-order term in $u$ occurs. These derivatives prove a statement about the finite comparison. They do not have to be estimated for (2).

### 2.2 A profile does not lose the support of its commutator

Let $K_T$ be the sum of the terms supported on exactly $T$, so $K=\sum_T K_T$. More generally let $A=\sum_j a_j\cdot\sigma_j$ with real three-vectors $a_j$. The commutator $B_{A,T}=i[K_T,A]$ belongs to the same support space since a nonzero one-site Pauli commutator is traceless at that site. Let $r_j$ be the unit Bloch vector specifying a local pure preparation. Put $b_T(r)=\langle B_{A,T}\rangle$. This function is multilinear, of degree one in each variable indexed by $T$ and independent of the others.

The contribution of $T$ to (3) is

$$
2\sum_{j\in T}
\big[a_j-(a_j\cdot r_j)r_j\big]\cdot\nabla_{r_j} b_T(r).
\tag{4}
$$

This follows by using $`\{a\cdot\sigma,b\cdot\sigma\}=2(a\cdot b)I`$ at the affected site. Contributions from outside $T$ cancel in the covariance. Derivatives here apply to the multilinear polynomial before its restriction to the spheres.

Under independent uniform unit vectors decompose each site into constants, linear functions and traceless quadratics. These three spaces are mutually orthogonal by sign symmetry and the second moments of a sphere. Project (3) onto traceless quadratics at $j$, linear functions at all sites of $`T\setminus\{j\}`$ and constants outside $T$. Write this projection as $Q_{T,j}g_A$. Only the $j$ summand of (4) for this exact $T$ survives. For clarity, expand

```math
b_T(r)=\sum_\ell (b_\ell\cdot r_j)
\prod_{i\in T\setminus\{j\}} r_{i,\ell_i},
```

where $\ell_i$ takes the three coordinate values. In the projection the coefficient of each such product is

$$
-2\left[(a_j\cdot r_j)(b_\ell\cdot r_j)-\frac{a_j\cdot b_\ell}{3}\right].
$$

With $m=|T|$ the mean square is therefore

```math
\|Q_{T,j}g_A\|_{L^2}^2
=\frac{4}{3^{m-1}}\sum_\ell
\left(\frac{|a_j|^2 |b_\ell|^2}{15}+
\frac{(a_j\cdot b_\ell)^2}{45}\right).
\tag{5}
```

For example the second moment of a coordinate is $1/3$, its fourth moment $1/5$ by the uniform height on a two-sphere, and that of the product of squares of distinct coordinates $1/15$ by expanding $(\sum r_i^2)^2$. Odd powers vanish under reflection. Those identities give (5).

### 2.3 Why two profiles suffice

Write $`\mathrm{ad}_R H=[R,H]`$. The identities

```math
\mathrm{ad}_R^{2k}F=4^k\sum_{j=1}^n j^{2k}X_j,\qquad 0\le k<n
```

isolate every $X_j$ by Vandermonde inversion, since the $j^2$ are distinct. Commuting with $R$ gives each $Y_j$ and then each $Z_j$. A matrix commuting with both profiles therefore commutes with every Pauli string and is scalar.

In particular for any nonzero $K_T$ with $T$ nonempty, at least one of $B_{F,T},B_{R,T}$ is nonzero. Both profiles have a nonzero vector at every site. By (5) at least one response has a nonzero component involving every site of $T$. If $j,k\in T$, its mixed difference in the two sites cannot vanish identically. Otherwise fixing one reference choice at each of $j,k$ would express the function as a sum of terms each omitting one of those two variables, whose projection onto the displayed component is zero.

This proves that (2) is a nonzero real analytic function of the chosen states and times for at least one profile whenever $j,k$ occur together in some term. The zero set of a nonidentically-zero real analytic function on this connected parameter space has measure zero. This fact follows locally by covering its zeros by regular level sets of derivatives of first lower order than a nonvanishing derivative. Analyticity rules out an infinite order zero. There are only finitely many pairs. This proves the claim in Section 2.

The mixed differences of (3) themselves give the exact graph of which pairs occur together in a term, almost surely. Equation (5) additionally gives an ideal test for the presence of each specific support $T$. These stronger conclusions need more accurate information than the finite-time component test. A finite-time graph can miss a sufficiently weak coupling within measurement error. If each probability is known within $\epsilon$ and clipped to $[0,1]$, the error in (2) is at most $4\epsilon$ by telescoping the products. Only a violation beyond that allowance establishes a connection. Small estimated determinants cannot establish exact separation.

## 3. Exact identification and its limits

**Two-profile inverse.** If all the probabilities (1) of two drifts $K,K'$ agree for both profiles, then $K'-K$ is scalar. Indeed (3) vanishes for their difference. Section 2.3 and (5) exclude every nonempty support. Conversely any scalar shift cancels. One added profile cannot guarantee this result. Compare the zero drift with any nonscalar drift commuting with that profile. It contributes only a common final unitary to every path. This minimality refers to fixed added Hamiltonians, a baseline and equal-time comparisons. It does not count the preparation and joint measurement apparatus as free physical resources.

There is a finite linear inversion if (3) can be read exactly. Evaluate it on product choices and for both profiles. As a linear functional of the coefficients its rows span the entire dual of the traceless drift space, by the preceding injectivity. Choose a spanning list of rows from the known controls. For a $k$-dimensional linear family modulo scalars, $k$ such independent scalar rows suffice. No experiment in this paragraph identifies a Hamiltonian without a calibrated scale of the time readings.

### 3.1 Finitely many generic times and preparations, with no derivatives

For the same $k$-dimensional linear family choose $m=2k+1$ generic triples $(s,u,\psi)$ with a joint density across all draws and measure both profiles at each. With probability one this menu separates **all** distinct members simultaneously modulo the scalar. This is a sufficient count. For an unrestricted drift $k=4^n-1$. For terms of order at most $r$ take

$$
k=\sum_{j=1}^r 3^j {n\choose j}.
$$

These numbers concern probabilities known exactly, not shots. The theorem does not provide an efficient or stable nonlinear search.

Here is why fitting after the experiment is legitimate for this statement. Represent each drift by $k$ real coefficients. For every distinct pair of coefficient vectors at least one profile has a nonidentically-zero analytic difference $f$ of the probabilities as a function of the experimental variables. Use local charts with $q$ real coordinates per triple. Fix the separating profile and consider the pairs and draws for which all $m$ differences vanish. At each zero for a fixed pair, choose a nonzero derivative in the experimental coordinates of lowest total order. Its predecessor, obtained by removing one differentiation, vanishes there and has a nonzero partial derivative in the removed coordinate. Do this at all $m$ draws. The $m$ predecessor equations have independent gradients in their separate trial coordinates, even while the pair parameters are allowed to vary.

For each choice of derivatives the regular locus of these equations has dimension $2k+mq-m$ by the implicit function theorem. These loci cover the incidence set in countably many charts. Their projections to the $mq$ draw coordinates have measure zero when $m>2k$, since a smooth image of smaller dimension has zero ambient volume, as seen by covering compact chart pieces by small cubes. Take the union over the two profiles. No uncountable union of individual probability-zero exceptions is being used.

### 3.2 Which drifts are indistinguishable with a restricted set of profiles?

Let $\mathcal A$ be any fixed finite list of calibrated one-body sums. For the experiment (1) using every product input and all positive times,

$$
K'\sim K
\quad\Longleftrightarrow\quad
[K'-K,e^{isK}Ae^{-isK}]=0
\quad\text{for every }A\in\mathcal A,\ s\in\mathbb R .
\tag{6}
$$

The same condition makes **every** matched-time switched comparison agree. Thus the hidden operators commute with the entire moving family. A nonzero drift may make a static ambiguity observable.

**Proof.** Equality in (1) implies equality of the product-state variances of $A_K(s)$ and $A_{K'}(s)$ for every $s$ by analyticity. Suppose their Taylor expansions first differ at order $l\ge1$ by a Hermitian coefficient $B$. Subtract the variances at that order to obtain

$$
\langle AB+BA\rangle_\psi-2\langle A\rangle_\psi\langle B\rangle_\psi=0.
$$

For each eigenprojection $P_\lambda$ of $A$ one has $P_\lambda B P_\lambda=0$. Indeed both evolving matrices are annihilated by the same polynomial $P(x)=\prod_{\lambda\ {\rm distinct}}(x-\lambda)$. At the first differing order all lower terms cancel, and compressing the difference to the eigenspace gives $P'(\lambda)P_\lambda B P_\lambda=0$.

Now consider the mathematical curve of normalized vectors $`e^{tA}\psi/\|e^{tA}\psi\|`$. It stays a product because $A$ is a sum of one-body terms. The covariance equation is the derivative of the expectation of $B$ on this curve at any time. That expectation is constant. As $t$ increases without bound the curve tends to a normalized component in one eigenspace of $A$, where the expectation is zero. Thus $B$ has zero expectation in every product state. One-site pure projectors span all one-site Hermitian matrices, so their tensor products span the full Hermitian space. This forces $B=0$, a contradiction. The positive curve is only a proof device. No filtering operation is assumed.

The evolving controls must therefore agree. Differentiating gives (6). Conversely under (6) the same curve solves both evolution equations with the same initial condition. In the interaction picture of each baseline, the switched propagators now solve the same equation for each path. Returning to the laboratory multiplies the outputs of all arms by a common final unitary, preserving every overlap.

## 4. Counting hidden dynamics

At zero drift, (6) reduces to the ordinary commutant of the added profiles, the space of matrices that commute with all of them. This is also an upper bound on the ambiguity at any other drift.

### 4.1 Collective controls with relative tags

Suppose all three collective axes are given together with $R_\mu=\sum_j a_{\mu j} Z_j$. Group sites into classes with identical vectors $`(a_{\mu j})_\mu`$. The controls generate exactly independent collective rotations of those classes. To see this, denote by $X(f)$ the sum with weights $f_j$ and similarly for $Y,Z$. The identity

$$
[X(f),Y(g)]=2i Z(fg)
$$

uses pointwise products. Collective commutators rotate the components. Thus all polynomial functions of the tags occur as weights. For each class one can interpolate its indicator, for example by taking a product of linear factors separating its tag from each of the other distinct tags. Conversely no bracket can separate sites with identical tags.

For class sizes $m_c$ the real dimension of the Hermitian commutant is

$$
\boxed{\prod_c \frac{1}{m_c+1}{2m_c\choose m_c}.}
\tag{7}
$$

Subtract one for the physically invisible scalar. To prove the count, for a class of size $m$ the collective $Z$ has weight $m-2j$ with multiplicity $\binom mj$. The collective operators obey the ordinary angular momentum commutators in Pauli units. More explicitly the raising and lowering matrices $E=(X+iY)/2$ and $E^\dagger$ for the collective axes obey $[Z,E]=2E$ and $[E,E^\dagger]=Z$. Starting with a highest eigenvector of weight $h$, the squared norm ratio of the $`k`$th lowering step is $k(h-k+1)$ by moving the raising operator through the lowering operators. Taking orthogonal complements decomposes the space into strings $h,h-2,\ldots,-h$. Hence the number of copies of the string beginning at $m-2j$, for $0\le j\le\lfloor m/2\rfloor$, is $\binom mj-\binom m{j-1}$, with missing binomial entries zero.

Commuting operators must preserve each space of highest vectors of a given weight and act identically down its strings. An arbitrary matrix on the multiplicity space is allowed. Thus the dimension is the sum of the squares of these multiplicities. Doubling the sum by antisymmetry of the binomial differences gives $2\binom{2m}m-2\binom{2m}{m-1}$ by convolution. Independent classes multiply the dimensions since the commutation conditions apply separately to the tensor factors.

For two indistinguishable spins (7) gives precisely the span of the identity and site exchange. A single scalar tag with distinct values eliminates the entire nonscalar commutant. If all tags are binary, $\lceil\log_2 n\rceil$ profiles are necessary and sufficient in addition to the collective axes.

### 4.2 Arbitrary one-body profiles

More generally let $v_{\mu j}\in\mathbb R^3$ be the vector at site $j$ in the added control $\mu$. For sites where the vectors have rank at least two, form classes by **proper rotations**. Two sites are in the same class if a single rotation takes every labelled vector at one site to its counterpart at the other. Equivalently their Gram tables coincide and all corresponding oriented triple products agree. The Gram tables define an isometry of the spans. A missing perpendicular direction allows either extension of orientation. In full rank the triple products fix that orientation.

Here is a proof of the classification. Identify commutators of skew-Hermitian one-site terms with cross products, up to a common normalization. A rank-at-least-two site sees the whole simple three-dimensional rotation algebra, since two independent vectors and their cross product span it. The generated real Lie algebra of skew-Hermitian controls lies in a direct sum of such one-site algebras. It has a positive invariant inner product given by minus the trace of the product. Orthogonal complements of ideals are ideals by invariance, and complementary ideals commute. Splitting off minimal ideals recursively therefore gives simple nonabelian ideals and central lines. At each full site the images of these ideals are commuting ideals in a simple algebra. Exactly one is nonzero and maps isomorphically onto the full site. Two sites receiving the same ideal are related by a cross-product automorphism, which is a proper rotation. Indeed the bracket determines the dot product by the trace of the product of the cross-product maps, and preserving cross products fixes orientation. Conversely the stated rotation relation on the generators persists under every bracket, so equivalent sites cannot receive different ideals. Rotating local bases therefore leaves precisely the independent collective classes of Section 4.1.

On rank-zero and rank-one sites choose local axes making the profiles diagonal, with signed coefficients $a_{\mu j}$. Only central generators act here. Their joint eigenvalues are the vectors

```math
e=\sum_{j\ {\rm low\ rank}} s_j (a_{\mu j})_\mu,\qquad s_j\in\{-1,1\}.
```

The projected generators on these sites are available separately because the nonabelian ideals already realize the full-site components and vanish on every abelian projection. For the multiplicity $n_e$ of each charge vector, the commutant dimension gains a factor $\sum_e n_e^2$, with the empty register contributing one. Thus the full dimension is this factor times (7) over the higher-rank classes.

Universal identification at all drifts requires and suffices that every site have rank at least two and that no two sites be equivalent. In particular the common $X$ field with a single $Z$ gradient works exactly when its coefficients are all nonzero and their **absolute values** are distinct. With only these two axes opposite signs of the same magnitude are related by a half-turn about $X$. With all three collective axes the site frames are already locked, and signed tag values can distinguish them.


## 5. How large could a missed interaction be?

Use the normalized trace $\tau(H)=\mathrm{tr}(H)/D$ and normalized Hilbert–Schmidt norm $`\|H\|_2^2=\tau(H^\dagger H)`$. This is the sum of squared Pauli coefficients. For the profiles $F,R$ in the specified frequency units,

```math
\|K-\tau(K)I\|_2^2
\ \le\ \frac52\left(\|[F,K]\|_2^2+\|[R,K]\|_2^2\right).
\tag{8}
```

The constant does not require a lower bound on an unknown coupling. It uses integer gradient spacing and is not claimed optimal. The commutators in (8) have to be related to observations. We give two ways to do this below.

**Proof.** Each commutator preserves every exact support space. Work on one nonempty support $T$ of size $m$ and put $`f=\|[F,K_T]\|_2`$, $`r=\|[R,K_T]\|_2`$. Decompose $K_T=\sum_h D_h$ into orthogonal eigenspaces of $`\mathrm{ad}_R`$ with eigenvalues $2h$, $h$ integer. This follows by using $`I,Z,\sqrt2\,\sigma^\pm`$ as an orthonormal one-site matrix basis, where $\sigma^\pm=(X\pm iY)/2$. Thus

```math
\sum_h (2h)^2\|D_h\|_2^2=r^2,\qquad
\|K_T-D_0\|_2\le r/2 .
```

For $w=\pm j$ with $j\in T$, write $L_w$ for commutation with $\sigma_j^\pm$. These maps shift $h$ to $h+w$. Each has operator norm $\sqrt 2$ on the Hilbert–Schmidt space, as the one-site basis shows by direct commutation. Let $P_s$ be projection onto frequency $s$, meaning eigenvalue $2s$. For each $`s\in\{\pm j:j\in T\}`$,

$$
P_s[F,K_T]=L_s D_0+
\sum_{w\ne s} L_w D_{s-w},
$$

where $w$ runs through the same signed indices. The norm of the last sum is at most $`\sqrt2\,r`$ by Cauchy–Schwarz, because the nonzero differences $s-w$ in a single row are distinct and $\sum_{h\ne0}(2h)^{-2}\le1$ by integral comparison. Meanwhile

```math
\sum_s\|L_s D_0\|_2^2
=\frac12\sum_{j\in T}\left(\|[X_j,D_0]\|_2^2+
\|[Y_j,D_0]\|_2^2\right)\ \ge\ 2m\|D_0\|_2^2 .
```

Indeed the quadratic form on each active site is diagonal in the Pauli basis with weights $2,2,4$ on $X,Y,Z$. For $m=1$ only $Z$ has zero frequency, improving $2m$ to $4$. The triangle inequality in the direct sum of the $2m$ rows now gives

```math
\max(2,\sqrt{2m})\|D_0\|_2\le f+2\sqrt m\,r ,
\qquad
\|D_0\|_2\le f/2+\sqrt2\,r.
```

Adding the squared off-frequency bound yields

```math
\|K_T\|_2^2\le r^2/4+(f/2+\sqrt2\,r)^2
\le \tfrac52(f^2+r^2)
```

by Cauchy–Schwarz. Summing the orthogonal support spaces proves (8).

### 5.1 A bound specifically on the terms crossing a cut

For a support $T$ of size $m\ge1$, the sum $\sum_\ell |b_\ell|^2$ in (5) is $`\|B_{A,T}\|_2^2`$. Each profile has $|a_j|\ge1$ at every site. Applying (8) to $K_T$ gives

```math
\sum_{A\in\{F,R\}}\sum_{j\in T}\|Q_{T,j}g_A\|_{L^2}^2
\ \ge\ \frac{8m}{75\cdot 3^{m-1}}\|K_T\|_2^2.
```

Let $\mathcal C$ be any collection of nonempty supports of size at most $l$ and put $Q_{\mathcal C}=\sum_{T\in\mathcal C}\sum_{j\in T}Q_{T,j}$. Orthogonality and the decreasing factor $m/3^{m-1}$ imply

```math
\left\|\sum_{T\in\mathcal C}K_T\right\|_2^2
\le\frac{75\cdot3^{l-1}}{8l}\sum_{A\in\{F,R\}}
\|Q_{\mathcal C}g_A\|_{L^2}^2 .
\tag{9}
```

For example take all supports meeting both sides of a proposed partition, up to the stated order. For pair terms the coefficient is $225/16$. Unrestricted local terms cannot conceal the contribution. Higher orders outside $\mathcal C$ are excluded from both sides. The cost grows with the order one wants to bound.

Here is a finite quadrature for the response. On each sphere give the six signed coordinate axes weight $1/15$ each and the eight vectors $(\pm1,\pm1,\pm1)/\sqrt3$ weight $3/40$ each. Reflection symmetry kills the odd moments. Direct summation gives $1,1/3,1/5,1/15$ for the constant, coordinate square, coordinate fourth power and product of two distinct coordinate squares. Since (4) has degree at most two in each variable, the product rule on $14^n$ points evaluates the projections and their squared norms exactly. This is an exponential cost example. With uniform errors of size $\eta$ in the response samples, each projected norm increases or decreases by at most $\eta$ by contractivity in the weighted sample norm.

For illustration, one forward estimate of (3) uses

$$
\widehat g_A=\frac{\widehat p_A(0,u,\psi)-\widehat p_A(s,u,\psi)}{su^2}.
$$

Let $a,b_A$ be upper bounds on the spectral half-widths of $K,K+A$. Set $L_s=4a$, $L_u=2(a+b_A)$. If the two probability estimates are within $\epsilon$ of their true values, then

$$
|\widehat g_A-g_A|
\le\frac{s L_s^2L_u^2}{4}+\frac{u L_s L_u^3}{6}
+\frac{2\epsilon}{s u^2}.
\tag{10}
$$

To verify it, center each generator by its spectral midpoint. Phases disappear in the squared overlap. By the product rule in the amplitude and its conjugate, $|\partial_s^j\partial_u^k p_A|\le L_s^j L_u^k$. Since $p_A(s,0)=1$ and $\partial_u p_A(s,0)=0$, the exact difference quotient averages $-\tfrac12\partial_s\partial_u^2p_A$ on the rectangle with uniform weight in the first coordinate and density $2(u-v)/u^2$ in the second coordinate $v$. Their means are $s/2,u/3$. The next derivative bounds and the two probability errors give (10). Shorter durations reduce the bias but amplify the measurement errors.

## 6. A second test for drift relative to zero

Use the same preparations on two copies. Run the settings in opposite order, with the same time assigned to each setting,

$$
U=e^{-itK},\qquad V=e^{-iu(K+A)},\qquad W=(VU)^\dagger UV.
$$

Choose each site's pure state independently and uniformly from the six Pauli eigenstates. Write $p_{\rm loc}=\mathbb E_\psi|\langle\psi|W|\psi\rangle|^2$ and introduce the auxiliary number $p=|\tau(W)|^2$. Then

$$
\frac23(1-p)\le1-p_{\rm loc}\le1-p .
\tag{11}
$$

Indeed for $W=\sum_P c_P P$ in Pauli strings, unitarity gives $\sum_P |c_P|^2=1$. The six states have mean Bloch vector zero and second moment matrix $I/3$. Independence therefore gives $`p_{\rm loc}=\sum_P 3^{-|\mathrm{supp}\,P|}|c_P|^2`$ while $p=|c_I|^2$.

For positive times with $ta+u b_A<\pi/2$ put

$$
c_A=\cos(ta+u b_A)\mathrm{sinc}(ta)\mathrm{sinc}(u b_A),
\qquad \mathrm{sinc}(x)=\sin(x)/x,\quad \mathrm{sinc}(0)=1 .
$$

In this range,

```math
(tu c_A)^2\|[K,A]\|_2^2\le1-p\le(tu)^2\|[K,A]\|_2^2 .
\tag{12}
```

**Proof.** Put $\Delta=UV-VU$. Direct expansion gives

```math
1-p=\|\Delta\|_2^2-|1-\tau(W)|^2.
```

Since $\tau(\Delta)=0$, Cauchy–Schwarz after removing the scalar part of $VU$ gives $`|1-\tau(W)|^2\le(1-|\tau(VU)|^2)\|\Delta\|_2^2`$. In the two centered eigenbases $\tau(VU)$ is a weighted average of phases with angles in $[-ta-u b_A,ta+u b_A]$, up to a common phase. The weights are squared basis overlaps divided by $D$. Thus $|\tau(VU)|\ge\cos(ta+u b_A)$.

For a Hermitian $H$ of spectral half-width bounded by $h$ and $0\le xh<\pi/2$, entrywise comparison in its eigenbasis yields, for any matrix $M$,

```math
x\mathrm{sinc}(xh)\|[H,M]\|_2
\le \|[e^{-ixH},M]\|_2
\le x\|[H,M]\|_2 .
```

This uses the decreasing sinc function on that interval at half the phase difference. Apply it to $K,V$ and then $K+A,K$. The resulting bounds on $`\|\Delta\|_2`$ and the preceding trace estimate give (12).

### 6.1 A finite test when the bandwidth is bounded

Randomize the profile independently and uniformly between $F,R$ in each trial. Use one negative swap result as one count. For $`c_*=\min(c_F,c_R)>0`$ with both times in range, the ideal probability $q$ of a count obeys

```math
q\ge \frac{(tu c_*)^2}{15}\|K-\tau(K)I\|_2^2.
\tag{13}
```

The factors are $1/2$ for the swap event, $1/2$ for averaging the profiles, $2/3$ from (11) and $2/5$ from (8). In particular if $N$ independent identical trials give no count, a one-sided $1-\alpha$ confidence procedure reports

```math
\|K-\tau(K)I\|_2\le
\frac{\sqrt{15(1-\alpha^{1/N}+\delta)}}{tu c_*}.
```

Here $0<\alpha<1$, the choices and sample size are fixed in advance, and the actual event probability is assumed within a known $\delta$ of $q$. On any count this particular procedure reports no finite bound. If the reported bound would fail, the probability of zero observed counts is less than $\alpha$ by the binomial formula. Local drift alone can cause a count. To isolate interactions use (9) or a confirmed mixed difference. This test requires bandwidth information and its sensitivity can deteriorate as the register grows.

### 6.2 Exact zero test with no bandwidth bound

Use all four pairs $`t\in\{t_1,t_2\}`$, $`u\in\{u_1,u_2\}`$, with the ratios $t_1/t_2$ and $u_1/u_2$ irrational. For one profile, $p_{\rm loc}=1$ at all four pairs exactly when $[K,A]=0$.

In fact (11) then forces $W$ scalar. Its determinant is one, so the scalar is a $`D`$th root of unity. Hence $U(t)^D$ commutes with $V(u)$ at every tested pair. For each fixed $u$, integer combinations of $D t_1,D t_2$ are dense in the real line, giving commutation for all baseline times by continuity. Density follows by finding arbitrarily close distinct multiples of one time modulo the other by the pigeonhole principle, then using multiples of the small difference. Applying the same argument in $u$ yields commutation for all durations, and differentiation gives $[K,K+A]=0$. The converse follows directly. Using both profiles and Section 2.3 reduces the common zero set to scalar drift. Arbitrarily near recurrences can spoil a finite-precision interpretation. This is an exact statement.

### 6.3 A large interaction can also hide over an entire range of times

For the protocol in (1) take two sites and compare $K=M X_1X_2$ to $K'=M(X_1+X_2)$ for $M>0$. Only the former connects the sites. Both commute with $F$. For $R=Z_1+2 Z_2$ the first model has $(K+R)^2=M^2I+R^2$. For any $0\le u\le T$, the exponential differs from that of $K$ by at most a constant depending on $T$ times $1/M$ as $M$ grows.

Indeed use $H=K+R$, $D=\sqrt{M^2 I+R^2}$ and write $e^{iuH}=\cos(uD)+iHD^{-1}\sin(uD)$. The frequency shift has norm at most $`\|R\|^2/(2M)`$ and $`\|HD^{-1}-K/M\|\le\|R\|/M+\|R\|^2/(2M^2)`$ in operator norm. For the second model apply this argument to each site and telescope the tensor product. Thus both relative unitaries in (1) approach the same zero-drift comparison for $F$ and the identity for $R$, uniformly over preparations and baseline durations. Their probabilities can get arbitrarily close even as the interaction coefficient diverges. A bound on the time scale or other information is essential to a uniform precision guarantee.

## 7. Explicit two-spin exchange

Let $P$ exchange two spins and choose $K=\kappa P$ with $\kappa>0$. All collective fields commute with $K$, making the drift invisible against zero in equal-time collective comparisons. Add the relative profile $A=\kappa(Z_1-Z_2)/2$ and use initial state $|01\rangle$. In the invariant ordered basis $|01\rangle,|10\rangle$ the two matrices are $\kappa X,\kappa Z$. For $t=\pi/(2\kappa)$ and $`u=\pi/(2\sqrt2\,\kappa)`$,

$$
U=-iX,\qquad V=-i(X+Z)/\sqrt2 .
$$

The two orders take the input to opposite superpositions with zero overlap, so a negative swap occurs with probability $1/2$. This example uses a known scale to choose the times. It illustrates an exact contrast outside the short-duration bound. See [Exchange](Exchange.md) for the complementary analysis.

## 8. Replay and scope

Run `python -B profiles.py` from this directory with Python 3.10 or later and NumPy, leaving assertions enabled. Compare standard output with [profiles.txt](profiles.txt). The script uses integer or rational arithmetic for the multiplicity sums, rank elimination and quadrature moments. It checks the six-spin comparison, commutator bounds by support, Pauli averages, two-site harmonic energies and exchange contrast numerically on deterministic synthetic examples. The script numbers sites from zero, with the gradient coefficient one greater than the index.

The proof of identification uses the supplied carrier, site labels, input control, clock and additive switching model. In particular it cannot infer that the world consists of these degrees of freedom. An unprobed additional factor with its own uncoupled drift leaves every matched-time reading unchanged. Within the calibrated model, distinguishing each site through the controls is what removes the universal ambiguity.
