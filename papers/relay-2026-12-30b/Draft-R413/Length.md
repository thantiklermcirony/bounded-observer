# A shorter sufficient depth and two obstructions

**Daniel John Murray · Bounded Observer R413 · 30 December 2026 · Written arguments for review**

[Study guide](README.md) · [Finite extension theorem](Extension.md) · [Exact checks](length413.py) · [Transcript](length413.txt)

The finite exchange test can stop earlier than the count of all possible matrix entries suggests. A surviving long word needs many independent shorter subwords. Too much repetition is forbidden by the **finite** two-traveller test itself, before we have constructed any global representation.

## 1. A bound usable directly on the table

Use the notation of [Extension](Extension.md). The test $P_{k,r}$ takes complex returns through length $2kr$, with $k\ge2$, and puts words of length at most $r$ in each slot. Write $d=W(1)\ge1$, $m=\lfloor d\rfloor$ and $`R=\mathrm{rank}\,G_r`$. All tests here are exact.

**Sufficient depth.** Assume $P_{k,r}$. For $m\ge2$ put

```math
 H=\begin{cases}2m-2&d=m,\\2m&d>m,\end{cases}
 \qquad h=\lfloor r/H\rfloor,\qquad S=(h+1)(r+1-h).
```

If $S>R$, the ordinary Gram rank has stopped growing by depth $r$. Since $R\le d^2$, the prior condition $S>d^2$ suffices. The finite extension theorem then applies in full. The sufficient depth is $O(d^{3/2})$. Indeed $h+1>r/(2m)$ and $r+1-h>r/2$, so $r\ge2d\sqrt m$ suffices. Using the integer formula gives smaller values. At $1\le d<2$ depth one suffices. At $d=2$ depth two suffices, even though the rank need not stop by then.

**Necessary depth for the pair test.** Any universal positive cutoff for $k=2$ is at least

```math
 \max\{\lfloor d\rfloor,\ 2\lceil d\rceil-3\}.
```

This concerns the implication from the finite pair test to existence of a global extension for **arbitrary** tables. The lower examples pass that test but have no globally positive ordinary continuation. They do not give the same lower bound when more travellers are tested.

| Integer total | Elementary sufficient depth | Sufficient here | Necessary for the pair test |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 4 | 2 | 2 |
| 3 | 9 | 5 | 3 |
| 4 | 16 | 9 | 5 |
| 10 | 100 | 36 | 17 |
| 100 | 10,000 | 1,386 | 197 |

The general gap remains open. A large part of the original test's cost is the number of entries. This estimate concerns only length.

## 2. The finite test prevents long repetitions

In the quotient of $V_r$ by the ordinary null space let $C$ denote the cross operator from the swapped pair to the identity pair, so

```math
 \langle [a]\otimes[b], C([c]\otimes[e])\rangle=W(b^*e\,a^*c).
```

The diagonal blocks are identity on the tensor square, hence $`\|C\|\le1`$. The four-slot zero rule from [Extension](Extension.md) will be essential. In particular a zero class stays zero when multiplied on either side within depth $r$. To see this, pair the result with a test word, giving at most four short factors including the zero class.

Let $`a=a^*`$ be a mixture of length at most $t$, where $1\le t\le h$. We claim that the class of $a^m$ lies in the span of its earlier powers. Suppose otherwise. The powers through $m$ are then independent, since any earlier dependence can be multiplied up to order $m$. Orthogonalize to get real polynomials $p_i=p_i(a)$ of degrees $0,\ldots,m$ whose classes are orthonormal. The moment inner products are real since powers of $a$ commute and are self-adjoint.

For a first segment of $b$ such polynomials put $`z=\sum_{i<b}[p_i]\otimes[p_i]`$ and $`e=\sum_{i<b}p_i^2`$. When $2(b-1)t\le r$,

```math
 b=\|z\|^2\ \ge\ \langle z,Cz\rangle=W(e^2)
 \ \ge\ W(e)^2/d=b^2/d . \tag{1}
```

The last step is ordinary Cauchy–Schwarz. For $d>m$ choose $b=m+1$, a contradiction.

For $d=m$ choose $b=m$. Both inequalities are equalities. Thus $Cz=z$ by contraction and $[e]=[1]$ by Cauchy–Schwarz. Pair $Cz$ with $[p_m]\otimes[p_m]$. The answer must be zero by orthogonality. Direct evaluation gives $W(e p_m^2)=W(p_m^2)=1$ since $e-1,p_m,p_m$ all fit separately in short slots. This contradiction explains the improved denominator $2m-2$ at integral total.

For arbitrary $a\in V_t$, the assertion that $[a^m]$ belongs to the image of $V_{mt-1}$ is a polynomial identity in the coordinates of $a$ after passing to the quotient by that smaller space. A real basis of formally self-adjoint mixtures is a complex basis of $V_t$. The identity holds for every real coordinate vector, so holds for complex coordinates too. We have proved that any word consisting of $m$ copies of a block of length at most $h$ reduces to shorter terms.

## 3. Counting the shorter words forced by one long word

Order all words through length $r$ by length, then lexicographically. Keep a word if its class is independent of all earlier ones. Every contiguous subword of a kept word is kept. Indeed an earlier expansion of a subword survives multiplication on the left and right, producing only earlier words.

Suppose some word $w$ of length $r$ is kept. Let $p_j$ count its distinct contiguous subwords of length $j$, including $p_0=1$. By section 2 it has no $m$-fold repetition of a block of length $1$ through $h$. We use the following elementary bound whenever $mh\le r$,
$$
 p_j\ge\min(j+1,h+1,r-j+1). \tag{2}
$$

**Proof.** The case $h=0$ is immediate. For $`1\le j<r`$, put the consecutive length-$`j`$ subwords along a walk. A vertex is a distinct length-$`j`$ subword. An edge is a distinct length-$`(j+1)`$ subword, joining its prefix to its suffix. There are $p_j$ vertices and $p_{j+1}$ directed edges.

If a vertex repeats, the walk contains a directed cycle. The underlying connected multigraph, retaining loops and distinct directed edges, must then have at least as many edges as vertices. Thus a drop $`p_{j+1}<p_j`$ can only occur when all the vertices along the walk are distinct. In that case $p_j=r-j+1$ and $p_{j+1}=r-j$.

Suppose a vertex repeats and $p_{j+1}=p_j\le h$. The graph has exactly one independent cycle, since a spanning tree uses all but one edge. This cycle is directed, of some length $q\le p_j$. The walk's entries on the cycle are consecutive. Leaving and returning would create another directed cycle. Every off-cycle vertex is visited once, so the cycle portion contains $r-j+1-(p_j-q)$ successive length-$`j`$ windows. They spell a string of length $r-p_j+q$ with period $q$, because successive windows follow the directed cycle. This length is at least $mq$ since $r\ge mh$ and $q\le p_j\le h$. The forbidden repetition follows. Hence while $p_j\le h$ and a vertex repeats, the count strictly increases. Starting with $p_1\ge2$ for $h\ge1$, these two observations prove (2) by induction. $\square$

Now $h\le r/2$. Counting the positions at which the minimum in (2) is at least $i+1$ gives
$$
 R\ge\sum_{j=0}^r p_j\ge\sum_{i=0}^h(r+1-2i)=(h+1)(r+1-h).
$$
If this exceeds the rank budget, no word at depth $r$ can have been kept. This proves the sufficient cutoff.

Length estimates using polynomial degree and dimension have a substantial history. In particular [Pappacena](https://doi.org/10.1006/jabr.1997.7140) obtains order $n^{3/2}$ for an already given matrix algebra. Here the degree restriction comes from the truncated exchange matrix. Products beyond the supplied table have no assumed meaning. See [Context](Context.md) for other bounds when a global algebra is available.

## 4. Two families passing the finite pair test with no positive extension

**Scalar atoms.** Fix $r\ge1$ with $r+1\le d$. Use one self-adjoint letter $x$, distinct real values $0,\ldots,r$, and weight $\alpha=d/(r+1)\ge1$ at each atom. Thus $W(x^j)=\alpha\sum_{a=0}^r a^j$, with the zeroth moment $d$. Lower only the entry at $4r$ by a sufficiently small $\delta>0$.

The ordinary Gram matrix through depth $r$ is unchanged. Identify degree-$`r`$ polynomials, including lower degrees, with their vectors of values on the atoms. In the orthonormal basis of normalized point indicators the original pair cross operator is $1/\alpha$ times the projection onto the diagonal pairs, by direct multiplication. Write $l$ for the functional extracting the coefficient of $x^r$. The new cross operator loses the positive rank-one form $\delta(l\otimes l)^\dagger(l\otimes l)$, since only four top coefficients affect the changed moment. If $`\delta\|l\|^4\le1`$ the new operator still lies between $-I$ and $I$. Both diagonal blocks are unchanged. Thus $P_{2,r}$ passes. But the monic polynomial
$$
 p=x^{r-1}\prod_{a=0}^r(x-a)
$$
has degree $2r$ and vanishes on every atom. Now $`W(p^*p)=-\delta`$. This rules out an ordinary positive extension.

**Two matrix letters.** Take an integer $`2\le n<d`$ and any $2\le r\le2n-2$. Use two self-adjoint letters represented by
$$
 D=\mathrm{diag}(0,1,\ldots,n-1),\qquad B=uu^\top,\qquad u=(1,\ldots,1)^\top.
$$
Start at $W(v)=\alpha\mathrm{Tr}(T_v)$ where $\alpha=d/n>1$. For matrices in the full weighted Hilbert–Schmidt space the cross operator has norm $1/\alpha$. Indeed in normalized matrix units it permutes two column indices and scales by $1/\alpha$. Restriction to the word span cannot increase the norm.

Choose $i=\min(n-1,r-1)$ and $j=r-1-i$, so $`0\le j<i<n`$. Let $f_k$ have entries $(-1)^{k-a}\binom{k}{a}$ for $0\le a\le k$ and zero elsewhere. By finite differences $f_k^\top D^p u=0$ for $`p<k`$ and equals $k!$ at $p=k$. The functional

```math
 l(M)=\mathrm{i}\,(f_i^\top M f_j-f_j^\top M f_i)
```

obeys $l(M^\dagger)=\overline{l(M)}$. It kills diagonal matrices and every shorter word. Indeed words containing $B$ reduce to scalar multiples of $D^p B D^q$ by rank one, and for length below $r$ one has $`p+q<i+j`$. Yet $w=D^i B D^j$ has $|l(w)|=i!j!$.

Keep all shorter entries. For each word of length $4r$, split it uniquely into four consecutive length-$`r`$ blocks and subtract $\delta$ times the product of $l$ on their matrices. Once again this changes only the pair cross operator and its adjoint. The correction factors through the original quotient since $l$ vanishes on all shorter words. Its norm is at most $`\delta\|l\|^4`$, using the weighted Hilbert–Schmidt norm. Choose this smaller than $1-1/\alpha$. The pair matrix stays positive. Writing $w$ also for the formal word, put $p=w^2-\mathrm{Tr}(T_w)w$. Its original matrix vanishes by rank one. The new value of $`W(p^*p)`$ is $-\delta |l(T_w)|^4<0$.

Taking $n=\lceil d\rceil-1$ when it is at least two, and using the scalar example at depth one, proves the stated lower bound. The strict inequality $`n<d`$ supplies slack for the matrix perturbation. The scalar construction also works at exact unit weight.

## 5. Exact answers at the two smallest totals

**Below two.** If any new direction enters at depth one, choose a self-adjoint centered $x$ there with $W(x)=0$ and $W(x^2)=1$. Such a direction exists by taking real and imaginary parts and subtracting the mean. On the orthonormal pair $[x]\otimes[1]/\sqrt d,[1]\otimes[x]/\sqrt d$ the compression of $C$ has all four entries $1/d$. Contraction forces $d\ge2$. Thus below two the rank stops at one.

**At two.** Take $r=2$. If there is no rank stop, every centered self-adjoint mixture $x$ at depth one normalized by $W(x^2)=2$ satisfies $[x^2]=[1]$. Apply (1) with $p_0=1/\sqrt2,p_1=x/\sqrt2$. Equality implies this identity as in section 2. Hence the image at depth one cannot have dimension two, since then $1,x$ would span it and all quadratic words would reduce. The dimensions must be $1,3,4$ by the rank budget.

Choose centered self-adjoint $x,y$ orthogonal with squared norms two. To justify the choice, equality in the [rank budget](Extension.md) makes star antiunitary. In its matrix notation $A\bar A=I$ and $`\sum|A_{ij}|^2=\mathrm{Re}\,\mathrm{Tr}(A\bar A)`$ force $A=A^\top$ by the sum of the squared differences. Thus $AA^\dagger=I$ and the inner products of self-adjoint classes are real. Polarizing the square identity with $(x+y)/\sqrt2$ gives
$$
 [x^2]=[y^2]=[1],\qquad [xy+yx]=0 .
$$
The resulting reference representation sends $x,y$ to the two Pauli matrices $X,Z$ and uses the ordinary two-dimensional trace. Each original letter is represented by its expansion in $1,x,y$. This respects reversal. Within each short slot, such replacement is valid by the two-sided zero rule. Centering and orthogonality give the same four values on $1,x,y,xy$ as in the reference.

Through length six, a substitution on any adjacent pair leaves at most four other letters. They fit into at most three short slots on the two sides, so every such substitution preserves $W$. Reduce the word to the preceding four terms. At length seven, split as $2,2,2,1$. Either a quadratic slot reduces in length, or all three become $xy$ up to sign. In that case rewrite the first two as $xy,yx$ up to sign. The middle $y^2$ now has prefix length one and suffix length four, so reduces too. Length eight leaves only the product of four copies of $xy$ undetermined.

Take orthonormal self-adjoint classes $u=(1,x,y,\mathrm{i}xy)/\sqrt2$, justified by the reductions through length six. Then $C([1]\otimes[1])=\sum_i [u_i]\otimes[u_i]$ by its definition. The two vectors have equal norm, so $C^\dagger C$ fixes $[1]\otimes[1]$. Pairing with $[a]\otimes[b]$ gives
$$
 \sum_i W(u_i b u_i a)=W(a)W(b).
$$
Set $a=b=u_3$ with indices starting at zero. All terms except the last have length at most six, and the same identity holds in the reference. This fixes the last entry as well. The pair table therefore has the reference extension. Any globally ordinary positive extension agrees on the Gram data through depth three, and the rank there has stopped because the four Pauli directions span the reference. Ordinary Cauchy–Schwarz propagates the resulting suffix rules to all lengths.

For $k>2$ we must also check the supplied entries beyond eight. In the positive comparison space each permutation gives an isometric copy of the tensor power of the four-dimensional short space. Between permutations differing by one transposition, the cross matrix uses only one pair comparison and idle pairings on all other slots, up to reindexing. These are already fixed. The pair cross operator for the full Pauli matrix space is unitary, as is seen on matrix units. Thus each such adjacent pair of isometric copies has the same range, since projection from one onto the other preserves norms. All permutations are connected by transpositions. Every cross matrix is therefore the product along a connecting path, exactly as for the reference. A single $k$-cycle reads every word through length $4k$ by grouping into $2k$ slots. All supplied data agree.

The scalar obstruction at $r=1$ proves sharpness at two for the pair test. The [program](length413.py) checks the combinatorial estimate on finite ternary words, the scalar obstruction in exact rational arithmetic, the separating functionals and perturbation sizes for matrix examples. It also builds the entire 98-row pair comparison on two self-adjoint letters through depth two. The same perturbation of the two-dimensional example fails the pair test at total 2 and passes at total 5/2 while admitting no positive continuation. The extension and small-total proofs are written arguments awaiting review.
