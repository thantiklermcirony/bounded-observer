# How many phases does a 16-bit verifier need?

**Bounded Observer R531 · Design calculations**  
[Reproduce the tables](examples.py) with Python 3.11 or later using only the standard library.

At a combined population error of one in 200, **32 phase labels suffice for a 95.48% lower bound on simultaneous recovery** by three readers. With 256 labels the bound reaches 97.73%. These are consequences of the trusted phase measurement model. No trials were collected.

## The design choice

A list $A$ of $m$ distinct 16-bit labels specifies the phases $\chi_u(a)=(-1)^{u\cdot a}$ in a uniform superposition encoding a word $u$. The verifier measures pairs with parity mask $a+b$, where addition is binary. Here $m$ counts basis labels. It can differ from the number of possible output masks. In particular the 17-label row below uses pairs, whereas a verifier asking only zero or a single bit has a different output law.

For a nonzero difference $d$ put $H(d)=\sum_{a\in A}\chi_d(a)$ and let $M$ be the maximum of $|H(d)|$ over those differences. Smaller $\alpha=M/m$ gives better separation. Under perfect preparation the overlap of two phase states is $H(d)/m$, while the corresponding mean parity of two independent uniform labels is its square.

| Labels $m$ | Lower bound on any $M$ | Achieved $M$ | $\alpha$ | First maximizing $d$ | Number attaining $M$ in magnitude |
|---:|---:|---:|---:|---:|---:|
| 17 | 15 | 15 | 15/17 | 1 | 17 |
| 32 | 16 | 18 | 9/16 | 1 | 128 |
| 64 | 16 | 20 | 5/16 | 32768 | 1408 |
| 128 | 20 | 32 | 1/4 | 17416 | 1008 |
| 256 | 24 | 32 | 1/8 | 256 | 5440 |

The 17-label menu is zero and the sixteen unit vectors. The 32-label menu uses zero, the first fifteen unit vectors and sixteen labels indexed by $j=0,\ldots,15$. Each new label has bit 15 set and bit $i<15$ equal to bit $(j-i)\bmod16$ of the decimal integer 311.

The larger lists concatenate the following bit blocks from low to high for $`0\le x<m`$. Bit zero is the constant coefficient of a binary polynomial. Powers are reduced modulo the indicated polynomial. Brackets select individual bits in order.

| $m$ | Blocks | Modulus |
|---:|---|---|
| 64 | $x,\ x^5,\ (x^9)[0,1,3],\ (x^{21})[0]$ | $t^6+t+1$ |
| 128 | $x,\ x^3,\ (x^5)[0,1]$ | $t^7+t+1$ |
| 256 | $x,\ x^3$ | $t^8+t^4+t^3+t^2+1$ |

The script uses an integer Walsh transform to check all 65,535 nonzero differences per list. It checks the total squared spectrum and recomputes a maximizing sum directly.

## Price of losses

With the R531 trusted pair measurement, the joint recovery bound is $`[1-2(e+\ell)/(1-\alpha)]_+^2`$ for verifier sign error $e$ and reader loss $\ell$. When the verifier is exact the denominator improves to $1-\alpha^2$. The first two columns below use population rates. The last column is a separate finite experiment.

| Labels | $e=0.001,\ \ell=0.004$ | $e=0,\ \ell=0.005$ | Attempts allowing five losses |
|---:|---:|---:|---:|
| 17 | 83.722% | 91.173% | 5398 |
| 32 | 95.481% | 97.096% | 1746 |
| 64 | 97.112% | 97.796% | 1321 |
| 128 | 97.351% | 97.878% | 1272 |
| 256 | 97.727% | 97.979% | 1211 |

For the last column fix the design and trial count $T$ in advance, count every trial and require the exact verifier model conditional on every prior history. Let $L_i$ be the reader loss indicator and $p_i$ its conditional mean. The table guarantees probability at most 1% for **both** at most five losses and mean conditional joint recovery at most 95%.

Indeed the recovery bound is convex in the loss. By Jensen's inequality low average recovery requires $\bar p\ge u=0.01266(1-\alpha^2)$, since $(1-2\cdot0.01266)^2>0.95$. The product of $3^{-L_i}/(1-2p_i/3)$ has expectation one by iterated conditioning. On the specified event it is at least $3^{-5}(1-2u/3)^{-T}$ by the arithmetic–geometric mean inequality. The script checks the first $T$ with $3^5(1-2u/3)^T\le0.01$ using exact fractions. This is one sufficient sample plan. Five losses in a sample cannot establish verifier exactness.

## How close to optimal?

The affine words $`(b+d\cdot a)_{a\in A}`$ form a binary linear code. If $`M<m`$ its dimension is 17 and its minimum distance is $(m-M)/2$ because both signs are available. At length 17 this forces distance one. With fewer labels the affine map has a kernel, giving $M=m$.

At length 32 a peak below 16 would require distance $D\ge9$. Delete the support of a minimum word. Only that word and zero vanish under projection by minimality. Each nonzero projected word has a representative with at most $D/2$ ones deleted by adding the minimum word if needed. The projected code therefore has dimension 16, length at most 23 and distance at least five. Pad with zeros to length 23. Disjoint radius-two balls would occupy $2^{16}(1+23+253)>2^{23}$ positions, a contradiction.

For the last three rows the script verifies exact polynomial bounds. Write $K_j(x)=\sum_i(-1)^i\binom{x}{i}\binom{m-x}{j-i}$ and $P(x)=\sum_{r}c_rK_{2r}(x)/\binom{m}{2r}$ with positive coefficients listed in `CERTS`. For $x_d=(m-H(d))/2$ each $K_j(x_d)$ sums the products of signs over all $j$-subsets of labels. Summing each product over all $d$ gives either zero or $2^{16}$ by character orthogonality. Thus $\sum_d P(x_d)\ge0$. For each proposed forbidden peak $h$ the script checks $P(0)<65535B$ and $P(x)\le-B$ whenever $|m-2x|\le h$. Hence $M>h$, yielding the tabulated bounds by parity.

**The 128- and 256-label examples attain the optimum among quadratic lists.** In this class every output bit has binary polynomial degree at most two in the index bits. Squaring is linear over binary polynomials, so $x^3$ and $x^5$ qualify. For any parity $q(x)$ of the label, square its sign sum and group pairs by shift $h$. The sum over $x$ cancels unless $q(x+h)+q(x)$ is constant. Such shifts form a subspace and their constant signs multiply under addition. The squared sum is therefore zero or $m$ times the size of that subspace. Any nonzero magnitude is a power of two. The universal lower bounds exceed 16, forcing at least 32 in this class. Global optimality for unrestricted lists of lengths 32 through 256 remains unclaimed.
