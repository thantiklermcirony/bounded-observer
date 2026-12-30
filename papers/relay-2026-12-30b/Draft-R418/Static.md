# Two fixed interactions recover the visible generator

**Daniel John Murray · Bounded Observer · R418 · 30 December 2026 · Written derivation**

[Guide](README.md) · [Timed decoder](static.py) · [Exact checks](static.txt) · [Without a clock reading](Blind.md) · [Test designs](Settings.md)

In [R417](../Draft-R417/Echo.md) the experimenter had to reflect a state halfway through a wait. Even then the spectrum and its mirror image were indistinguishable. Here the intervention is static. Its sign gives a new reference.

## 1. Two real curves

Let $P=|\psi\rangle\langle\psi|$ be the projection onto a fixed pure preparation. For a finite Hermitian $H$, use
$$
 C_g(t)=|\langle\psi,e^{-it(H+gP)}\psi\rangle|^2 .
$$
There is one reference setting $g=0$ and one calibrated nonzero signed strength $g$. Both curves give probabilities only. Up to a common energy translation, they determine the distribution of all energies seen by $\psi$, including their weights. With at most $m\ge2$ visible atoms, derivatives at zero through order **$2m$** suffice. This order cannot be lowered in the worst case for derivative data.

We assume repeatable state preparation, the indicated signed coupling and a common timing convention. Both settings can be sectors of one fixed block Hamiltonian $I\otimes H+|1\rangle\langle1|\otimes gP$ with a setting bit. Giving the observer control of that bit and the ability to read $P$ are substantive assumptions. Generally the added term does not preserve bare energy. Any inaccessible orthogonal complement is undetermined.

## 2. Why a signed bias supplies the missing odd moments

Subtract the mean energy from $H$, leaving $A$ with moments $\mu_j=\langle A^j\rangle$, $\mu_0=1$, $\mu_1=0$. In the second setting the centered generator is $A+g(P-I)$ with moments $\nu_j$. For either centered sequence $u$ and even $r$ define
$$
 L_r(u)=\sum_{j=0}^r(-1)^j\binom rj u_j u_{r-j}=(-1)^{r/2} C^{(r)}(0).
$$
The identity follows by expanding the characteristic function of the difference between two independent energy draws. The leading term is $2u_r$. All other contributions involve only indices up to $r-2$ since $u_1=0$.

We have $\nu_2=\mu_2$. In a word of length $r$ with one occurrence of $g(P-I)$, summing its possible positions gives
$$
 g\left(-(r-2)\mu_{r-1}+\sum_{j=1}^{r-2}\mu_j\mu_{r-1-j}\right).
$$
Indeed a single insertion of $P$ splits the word into two expectations. The two end terms cancel two of the $r$ negative identity terms. All words with more insertions use only moments through $r-2$.

Start from $\mu_2=L_2/2$. For $r=4,6,\ldots,2m$ recover $\mu_r$ from the first curve. In the second curve the only unknown remaining in $L_r(\nu)$ is $\mu_{r-1}$, with coefficient $-2g(r-2)$. This is nonzero. Thus all moments through $2m$ are known. The difference of two candidate probability measures is supported on at most $2m$ points, so equality through $2m-1$ forces equality by a Vandermonde system. The last recovered even moment can be kept as a consistency check.

For instance $\nu_4=\mu_4-2g\mu_3+g^2\mu_2$. The second derivative is blind to the bias, while the fourth already measures skewness. An unknown reversal of the bias sign would restore the reflection ambiguity.

The [exact code](static.py) first computes matrix moments directly in a weighted basis. Its decoder uses a different recurrence obtained by splitting at the first $P$ in the shifted generator. It recovered all tested moments in 225 weighted examples.

## 3. The first difference really can be that late

Launch at the first site of a real symmetric tridiagonal chain of $m$ sites with strictly positive couplings $b_1,\ldots,b_{m-1}$ and zero diagonal except for the last entry $+c$ or $-c$, $c\ne0$. All sites are in the cyclic span by successive applications of the generator. Alternating basis signs conjugate one matrix to minus the other. Their unperturbed curves agree for every wait.

A closed walk from the first site must reach the far end, use its diagonal and return before it can feel the sign. The first such length is $2m-1$. There is one shortest walk and its moment difference is $2c\prod b_j^2$. Every even moment agrees by reflection. The biased curves therefore first differ in derivative order $2m$, with absolute difference
$$
 4|cg|(2m-2)\prod_j b_j^2 .
$$
The script checks each size 2 through 20. This sharpness concerns derivatives at zero. It places no requirement to sample that many distinct times.

**The price of short visits.** At small $t$, the two return probabilities differ by order $t^{2m}$, while each failure probability is $b_1^2 t^2+O(t^4)$. Fix the two candidates and the nonzero bias. With only fresh binary trials of duration at most $T$, the sample size for error bounded by a fixed number in $(0,1/2)$ is of order $T^{-(4m-2)}$ as $T$ tends to zero. For the upper bound repeat at $T$ and threshold halfway. Variance of the sample mean is $O(T^2/n)$. For the lower bound, the squared distance of the two vectors of square roots of the Bernoulli probabilities is $O(T^{4m-2})$, by rationalizing each difference. Thus their inner product is at least $1-KT^{4m-2}$ uniformly over the permitted choices. Over $n$ adaptive trials the inner product of the square-root transcript probabilities is at least $(1-KT^{4m-2})^n$ by conditioning on each shared past. Total variation is at most the square root of one minus the squared inner product, by Cauchy–Schwarz. A fixed error below half requires variation bounded away from zero. This proves the lower bound even when the next wait depends on prior answers.

## 4. Finite exact settings

With width at most $W$ on the visible span, the biased width is at most $W+|g|$ by the variational bound. The rank-one perturbation keeps the same cyclic subspace. Each curve has at most $\binom m2$ positive cosine frequencies. The difference of two candidates has at most $m(m-1)$ such frequencies and a constant. Take $`0<h<\pi/(W+|g|)`$ and measure both curves at $kh$ for $1\le k\le m(m-1)$. The value at zero is known. Any difference vanishing at all these points vanishes identically because cosine multiples form a triangular polynomial basis on distinct gap cosines. This gives finite exact identification. It is a sufficient grid, without a claim of minimality or numerical stability.

The proof identifies what the chosen intervention can expose. It neither selects a universal Hamiltonian nor derives the signed control from the observer's existence.
