# A perfect instant and a usable interval

**Bounded Observer · R340 · Time, memory and error**

[Guide](README.md) · [Copy theorem](Copies.md) · [Checks](window.py) · [Results](window.txt)

Suppose a writer starts with a source and blank registers. It can write exactly at a special instant. Can those records remain perfectly readable long enough to inspect them? In a fixed finite system **even one genuinely new record cannot be exact throughout any interval of positive length**. An arbitrarily good approximation over a useful interval is a different question.

## A witness that does not depend on the decoder

Retain the notation of [Copies](Copies.md). Count only $m$ **new** disjoint output registers. Suppose the two complete launches satisfy $x=Wy$ for a unitary $W$ acting outside all of them. This holds when the input label alone differs. Put

$$
g(t)=\langle U(t)x| W |U(t)y\rangle,\qquad g(0)=1 .
$$

The witness $W$ need never be performed. It is a fixed mathematical comparison of preparations. At any time when any one of these registers can distinguish the launches perfectly, the omitted-reader argument gives $g(t)=0$. This remains true if a different decoder or even a different register is used each time. Since $g$ is a finite sum of exponentials of energy differences, zeros accumulating at any finite time force it to vanish identically, contradicting $g(0)=1$. A newly written perfect label in this model has isolated times of exact readability. A record already present at launch escapes the argument.

There is no conclusion that real memories disappear immediately. The theorem concerns the ideal value of one success probability. A large finite system can approximate a lasting record very closely, and nature need not be a finite static device.

## Many copies take time and spectral resources

If all $m$ new registers can read at $T$ and each Hamiltonian term touches at most $k$ of them, put $q=\lceil m/k\rceil$. The $`n`$th derivative of $g$ at $T$ inserts $i^n$ times the $n$-fold commutator of $H$ with $W$ between the evolved branches. Each product uses $W$ and $n$ Hamiltonian terms. For $`n<q`$ it misses at least one new reader, so **all these derivatives vanish at $T$**. This conclusion holds even if the transition between complete launch vectors in Copies vanishes at every time.

Let $\Delta$ be half the spectral width of $H$. Subtract its spectral midpoint. Each commutator then increases the operator norm by at most $2\Delta$. Taylor expansion from $T$ back to zero with the integral remainder yields

$$
\boxed{2\Delta |T|\ge(q!)^{1/q}.}
$$

The bound is necessary. Sharpness of this time constant is not claimed. A finite generator with $d$ distinct energies has at most $d(d-1)+1$ distinct signed energy differences including zero. If $g$ used at most $q$ distinct frequencies, the vanishing derivatives would give a square invertible Vandermonde system on their coefficients, impossible at $g(0)=1$. Thus $d(d-1)\ge q$. This counts spectral resources independently of a possible choice of spatial coordinates.

For balanced error at most $\delta\le1/2$ at each reader, write $\eta=2\sqrt{\delta(1-\delta)}$ and $`J=\sum_a\|h_a\|`$. Expanding commutators as products and using the imperfect-reader bound gives $|g^{(n)}(T)|\le\eta(2J)^n$ for $`n<q`$. Therefore

$$
1\le\eta\sum_{n=0}^{q-1}\frac{(2J|T|)^n}{n!}
       +\frac{(2\Delta |T|)^q}{q!}.
$$

Neither inequality assumes statistically independent errors or an initially symmetric reference. The time and number of new readers must refer to the same experiment. For the nine-register example of Copies only eight readers are *new*. Its fifth-order cross amplitude and this fourth-order guarantee refer to different functions.

## A finite test of a proposed reading window

Choose any $N$ distinct positive times $t_j$. At each time suppose at least one new register has balanced error at most $\delta_j\le1/2$. As $W$ misses it, $|g(t_j)|\le 2\sqrt{\delta_j(1-\delta_j)}$. Interpolate the **real part** of $g$ at zero using those times. The real polynomial interpolation remainder is bounded by the supremum of the $`N`$th derivative times $\prod_j t_j/N!$. Consequently, with $w_j=\prod_{i\ne j} t_i/(t_i-t_j)$,

```math
1\le\sum_j |w_j|\,2\sqrt{\delta_j(1-\delta_j)}
        +\frac{(2\Delta)^N}{N!}\prod_j t_j .
```

The remainder follows by subtracting the interpolant and a multiple of the nodal polynomial chosen to vanish in the difference at zero, then applying Rolle's theorem $N$ times. A small remainder and moderate absolute weights make a test useful. A late, narrow window can give extremely poor conditioning.

For an example, suppose the full spectral width is at most two and the proposed times are $0.8,1.0,1.2,1.4,1.6,1.8,2.0,2.2$ in corresponding time units. The [calculation](window.txt) gives a lower bound on the worst error of only $3.66\times10^{-10}$. The absolute weights sum to 23,297. A nonzero mathematical bound can be far below useful precision. For a real experiment use an independent upper bound on the width of the complete device, simultaneous confidence bounds on errors and a fixed protocol counting all launches. Changing the generator after writing, preparing different blanks for different inputs or omitting an environment can invalidate the test.

## A simple positive example

A source controls a flip of a blank. Use $H=|1\rangle\langle1|\otimes X$, launch $|00\rangle$ and $|10\rangle$, and take $W=X\otimes I$. Then $g(t)=\cos t$. The new register gives balanced error $\cos^2 t/2$ by measuring in its computational basis. In fact the optimal error is $(1-|\sin t|)/2$ by diagonalizing the difference of the two pure blank states. Both vanish at $\pi/2$ and are small nearby. A useful memory has a finite error budget. Calling only exact, indefinitely readable answers records would exclude even this elementary writer.

With $m$ new blanks and $H=|1\rangle\langle1|\otimes\sum_j X_j$, the same test has $g(t)=\cos^m t$. All blanks record the label exactly at $\pi/2$. The first nonzero derivative of this witness there has order $m$, attaining the order bound for one new reader per interaction term. The source never flips, so the bare cross transition between the complete launches vanishes at all times. The two tests are complementary.
