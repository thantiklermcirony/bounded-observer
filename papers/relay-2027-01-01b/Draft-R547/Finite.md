# How many real comparisons suffice at a known total?

**Daniel John Murray · Bounded Observer R547 · 1 January 2027 · Written mathematics for review**

[Sharper bound](Sharper.md) · [Exact calculation](finite.py) · [Transcript](finite.txt)

Suppose $W(1)=N$ is a known nonnegative integer. For every finite list of histories with at most **$N+4$ travellers**, require only

```math
\mathrm{Re}\, Q_E(c)\ge0\qquad(c\ \text{real},\ \sum_i c_i=0).
\tag{1}
```

Then $W$ is the trace of a unital star representation in dimension $N$. In particular every unrestricted complex exchange test is positive at every order. A [separate argument](Sharper.md) lowers the sufficient bound to $\max(4,N+2)$. Four is necessary already at total one.

The proofs here are on paper. Traveller number is bounded. List lengths, repetitions, path lengths and precision remain unrestricted. No bound independent of $N$ works, even for the stronger complex tests, by the [two fractional weights in R411](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/relay-2026-12-30/Draft-R411/Cutoff.md).

## 1. A null comparison reads complex numbers

Take an involutive monoid $M$ and any $W:M\to\mathbb C$ with the stated total. For histories $(\sigma,a),(\tau,b)$ use the [published convention](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107). Put $g=\tau\sigma^{-1}$ and $`z_t=a_{\sigma^{-1}t}^* b_{\sigma^{-1}t}`$. For every cycle of $g$ start at its largest label $v$, form the word $z_v z_{gv}\cdots z_{g^{-1}v}$ by going around once, and multiply the $W$ values of the words. This gives the entry $E$. Extend it conjugate linearly on the left and linearly on the right, writing $Q_E(c)=E(c,c)$ for a list of coefficients.

Reversing the comparison changes each word to its star. Indeed its first factor becomes $`z_{g^{-1}v}^*`$ and its last $`z_v^*`$. Disjoint blocks of travellers multiply entries. We can use real monoid-algebra elements in slots by multilinear expansion. Their augmentation $\epsilon$ is the sum of coefficients. A tuple has augmentation equal to the product of those sums.

First take $N\ge1$. At $m=N+1$ let $A$ be the sum of all idle histories with coefficients equal to permutation signs. Then $\epsilon(A)=0$ and
$$
E(A,A)=m! F_m(N)=0,\qquad F_j(t)=\prod_{r=0}^{j-1}(t-r).
$$
Indeed the signed sum of $`t^{\#\text{cycles}}`$ is $F_j(t)$ by inserting the last label as a singleton or into one of $j-1$ existing places. Pairing $A$ against any one idle permutation in either direction also gives zero.

Let $y$ be any real mixture at order $m$ and write $f=E(A,y)$, $g'=E(y,A)$. For $0\le r\le3$ add $r$ fixed slots, idle on the left and carrying $u_1,\ldots,u_r\in M$ on the right. The extended left vector still has zero sum and zero quadratic value. Subtract the appropriate multiple of an all-idle vector on the right to make its sum zero. This subtraction changes neither cross term. Applying (1) to real linear combinations of the two vectors forces the linear term to vanish, so

```math
\mathrm{Re}\left(f\prod_{j=1}^r W(u_j)+g'\prod_{j=1}^r W(u_j^*)\right)=0.
\tag{2}
```

The real linear span of products of at most three pairs $`(W(u),W(u^*))`$, including the empty product, is the whole unital real algebra they generate in $\mathbb C^2$ with coordinatewise multiplication. Indeed the spans start at dimension one, stabilize permanently at the first equality of successive spans, and have dimension at most four. The reversed-word observation puts $(f,g')$ in this algebra. Substituting its powers of degrees zero through three into (2) gives
$$
\mathrm{Re}(f^j+{g'}^j)=0\qquad(1\le j\le4).
$$
The four numbers $f,g',\bar f,\overline{g'}$ have zero first four power sums. Newton's identities give the polynomial $X^4$, hence **both cross terms vanish as complex numbers**. By linearity $E(A,y)=0$ now holds for all complex mixtures $y$ at order $m$.

## 2. Recovering the reversal rule

For $x\in\mathbb R[M]$ put $s_j=W(x^j)$ with $W$ extended linearly. Define $e_0=1$ and let $e_j$ be the signed cycle sum with a factor $s_\ell$ for a cycle of length $\ell$, divided by $j!$. Grouping by the cycle of one distinguished label gives Newton's recursion
$$
j e_j=\sum_{i=1}^j(-1)^{i-1}e_{j-i}s_i.
$$
Pair $A$ with the identity permutation carrying $(x^q,x,\ldots,x)$ for $q\ge1$. The distinguished slot stays in the cycle of its original label, even after relabelling by the row permutation. If this cycle has $j$ other labels, there are $N!/(N-j)!$ ordered choices, and the remaining signed sum is $(N-j)!e_{N-j}$. Division by $N!$ gives
$$
\sum_{j=0}^N(-1)^j e_{N-j}s_{q+j}=0.
\tag{3}
$$
Let $\lambda_1,\ldots,\lambda_N$ be the roots with multiplicity of $\sum_{i=0}^N(-1)^i e_i X^{N-i}$. Their first $N$ power sums agree with $s_1,\ldots,s_N$ by Newton's identities. The recurrence (3) propagates agreement, and $s_0=N$. Thus
$$
W(p(x))=\sum_{j=1}^N p(\lambda_j)
\tag{4}
$$
for every polynomial $p$.

For $`x=x^*`$ all roots are real. Otherwise choose a real polynomial taking values $i,-i$ on a nonreal root and its conjugate, and zero at every other root outside that pair and at the real number $\epsilon(x)$. Interpolate on the set closed under conjugation, prescribing zeros also at missing conjugates. Then $p(x)$ has zero augmentation and $`\mathrm{Re}\,W(p(x)^2)<0`$, contradicting (1).

For $`x^*=-x`$, the roots belonging to $x^2$ are precisely the squares of those belonging to $x$ by (4) and Newton's identities. They are real, and none can be positive. Otherwise take a real polynomial $p$ isolating one positive value and apply (1) to $xp(x^2)$, whose augmentation is zero since $\epsilon(x)=0$. Its quadratic return $-W(x^2p(x^2)^2)$ would be negative. Hence the roots belonging to $x$ are purely imaginary. Decomposition into the self-adjoint and skew-adjoint parts in $\mathbb R[M]$ gives $`W(u^*)=\overline{W(u)}`$ for every $u\in M$. All exchange matrices are now Hermitian by reversal of words.

## 3. From Hermitian comparisons to integer weights

This step uses only four orders of (1), Hermiticity and the complex null row at $N+1$. If $N=1$, that row against a tuple $(a,b)$ gives $W(a)W(b)=W(ab)$. This is already a one-dimensional star representation.

For $N\ge2$, the two idle settings stay and swap have contrast $2N(N-1)>0$. Appending these settings to each history with opposite coefficients enforces zero sum and multiplies its original quadratic return by that contrast. Thus we have unrestricted real tests through order two. For complex coefficients $c$ write $z=Q_E(c)$ and $w=Q_E(\bar c)$, both real. Adding the tests on the real and imaginary parts gives $(z+w)/2\ge0$. Doing the same for $c\otimes\bar c$ gives $zw\ge0$ by disjoint multiplication. Hence $z\ge0$. This proves unrestricted complex positivity at order one. The identical reasoning for zero-sum $c$ at order two requires no idle settings, and gives relative complex positivity there.

For any $x\in\mathbb C[M]$ take the difference of the two permutations carrying $(x,x)$. It has coefficient sum zero. The last two conclusions give

```math
W(x^*x)\ge0,\qquad W((x^*x)^2)\le W(x^*x)^2 .
```

The [R411 diagonal theorem, section 1](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/relay-2026-12-30/Draft-R411/Context.md) now gives a finite image star algebra, a sum of full matrix blocks with positive densities $\rho_j\ge I$. Every projection $p$ of this algebra has a finite mixture as a lift. Put such a lift in every slot opposite $A$. The complex null row gives $F_{N+1}(W(p))=0$, so every projection share lies in $`\{0,\ldots,N\}`$. On each block the rank-one projection shares vary continuously over a connected set. Thus each density is an integer scalar matrix. Taking that many copies of its block gives the asserted trace representation.

## 4. The zero total

When $N=0$ use $A$ at order two instead. Its quadratic value and both idle cross terms still vanish. Equation (2) holds through $r=2$ under four orders of (1). It extends to real algebra entries in the extra slots. For $`x=x^*`$ take $y=(x,1)$ with identity permutation. Then $f=g'=-W(x)$. With no extra slot and with one slot carrying $x$ we get $`\mathrm{Re}\,W(x)=\mathrm{Re}(W(x)^2)=0`$, hence $W(x)=0$.

For $`x^*=-x`$, we now know $W(x^2)=0$. With $y=(x,x)$ the two cross terms are both $W(x)^2$. Take no extra slot and then two slots both carrying $x$ to obtain $\mathrm{Re}(W(x)^2)=\mathrm{Re}(W(x)^4)=0$. Thus $W(x)=0$ again. This proves the zero-dimensional case.

## 5. A failure invisible through three travellers

Take the cyclic group of order four with generator $a$ and inversion as star. In exponent order $0,1,2,3$ set

```math
W=(N,w,-N,-w),\qquad
(N,w)\in\{(0,1+i),\ (1,(3+5i)/4),\ (2,3+3i)\}.
```

At every order through three, all real quadratic tests, even unrestricted ones, agree in real part with the genuine trace having the same $N$ and $w_0=0,i,0$ respectively. These traces use zero copies, the character $a\mapsto i$, or the two characters $a\mapsto\pm i$. Each entry is a signed monomial in $N,w$. Reversal negates each odd-loop factor. Odd powers of $w$ therefore cancel in a real quadratic form. The remaining powers through three are zero and two, and $\mathrm{Re}(w^2)=w_0^2$.

In $\mathbb R[M]$ put $e=(1-a^2)/2$, $b=(a-a^3)/2$. They have zero augmentation, $e^2=e$, $eb=b$, $b^2=-e$, $`b^*=-b`$. With all permutations fixed, let $v=e\otimes e+b\otimes b$. Then $Q(v)=2(N^2+w^2)$ and

```math
\mathrm{Re}\, Q(v\otimes v)=4\mathrm{Re}((N^2+w^2)^2)<0
```

in each case. The [exact calculation](finite.py) checks all history pairs through three and expands this four-traveller witness. Thus the four-traveller threshold in the [sharper bound](Sharper.md) is attained at $N=0,1,2$.

## Context

The single-generator calculation is a special case of the classical Frobenius identities. [Buchstaber and Rees, section 1](https://arxiv.org/pdf/math/0608120#page=2) develop the corresponding theory of $n$-homomorphisms on commutative algebras. [Schrijver, Theorem 1](https://arxiv.org/pdf/1501.04945#page=5) characterizes diagram traces by multiplicativity and annihilation of an antisymmetrizer. The based cycle convention here allows a noncyclic $W$ at the outset. [Dowker and Wilkes, Lemma 12](https://arxiv.org/pdf/2011.06120#page=16) use tensor powers to constrain weak positivity of Hermitian decoherence functionals. The present input has unrestricted signed real coefficients of total zero and requires a derivation of Hermiticity. The specific finite step is to read a complex null row using at most three additional fixed slots. No priority claim is made.

AI-assisted working mathematics. Independent review remains open.
