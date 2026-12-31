# What can separated readers agree on without a shared clock?

**Daniel John Murray · Bounded Observer R542 · Finite comparison theorem**

[The record](Relation.md) · [Exact certificates and local simulation](bank.py) · [Transcript](bank.txt)

Three readers hold one part each of a stationary record. Together in one laboratory they can recover one of three messages with certainty. Separated, with independent time origins, they can do no better than guess, even if they talk. How much does access to a previous shared record change that?

Here is a sharp answer for a specified preparation and measurement class. For one previous record the optimum is $5/9$. With eight previous triples the best possible score is about 92.94 percent. At **nine** a design principle that was exactly right in all smaller cases fails. No finite bank achieves certainty. The difference at nine is small, decisive for the mathematical claim, and untested in hardware.

## 1. Resources

Use three separated laboratories with identical good rings. Cyclically rename the good Fourier modes so their energies in units $\lambda$ are $g=(-3,1,2)$. Hence $g_i\equiv i\bmod 3$. Set $\omega=\exp(2\pi i/3)$. Indices on a mode wrap modulo three. The target is

$$
 |A_r\rangle=3^{-1/2}\sum_{i=0}^2\omega^{ri}|i,i+1,i+2\rangle .
$$

The cyclic renaming changes this ket at most by a global phase. A reference consists of $n$ additional triples with label $q$. We want $d=r-q\bmod 3$ with $r$ uniform conditional on $q$. The reference is prepared independently of $r$ given $q$, with a specified encoding known to all laboratories. We optimize over its state in the specified support. Classical communication, a common naming convention and coherent control within a degenerate local energy sector are available. No external local time origin is available. We restrict each measurement effect to commute with the **three separate** local total energies. This is the operational rule. It holds, for example, for local energy-preserving instruments with stationary ancillas and invariant readouts, followed by classical messages that carry no timing reference.

The target alone gives success $1/3$ under this rule. Its three terms have distinct local energies and their distinguishing phases disappear under sector projection. A joint operation conserving only the sum of the three energies can instead read $r$ perfectly, since all three branches have total energy zero. These are different access conditions.

A bank can carry coherence across local energies while every term has global energy zero. We compare three choices of allowed product strings in the energy basis.

* **Cyclic** allows each reference triple to use the same three permutations as the target.
* **All permutations** allows each triple to lie anywhere in its zero-energy space, giving six permutations per triple.
* **Total zero** allows any product string whose energies add to zero across the bank.

Superpositions and mixtures within the allowed span are permitted. An optimized bank need not consist of independent copies, or hold a separately legible message in each triple. We also compute the score for independent copies below. Preparation, storage, erasure and present-day control are real inputs to this comparison.

## 2. Exact answer as a finite graph

Write $d_i=(g_i,g_{i+1},g_{i+2})$ for the target energy vectors and $V$ for the attainable bank energy vectors, one total per laboratory. Connect distinct $v,w$ in $V$ if $w-v=d_i-d_j$ for some $i\ne j$. Let $A$ be the adjacency matrix. The best success using local operations and classical messages is

$$
 \boxed{P(V)=\frac{3+\lambda_{\max}(A)}9.}
$$

**Upper bound.** Temporarily give the decoder $q$. By convexity it suffices to bound each pure bank. Write $b_v$ for the norm of its component at $v$, zero off $V$, so $\sum_v b_v^2=1$. The superselection rule removes all cross terms between distinct joint local totals $t$. Inside sector $t$ the three target branches are orthogonal and have lengths $b_{t-d_i}/\sqrt3$. Apply the square root of each guess effect to the three branch vectors. The triangle inequality in the direct sum over guesses bounds the success contribution by

$$
 \frac19\left(\sum_i b_{t-d_i}\right)^2.
$$

Indeed each branch's squared norms across guesses sum to its input squared norm by completeness. The prefactor includes the prior $1/3$. Summing the squares over $t$ gives $(3+b^\top A b)/9$ since all six directed differences are distinct. The bound even applies to arbitrary joint effects obeying the three commutations.

**Attainment.** Choose one product string per $v$ with nonnegative amplitude $b_v$ and phase $\omega^{qv_1}$, using the first laboratory's energy $v_1$. At total $t$ the phase of branch $i$ is then $\omega^{q t_1+(r-q)i}$. The parties measure and share their three energy totals. In this sector each of the first two laboratories Fourier-measures the surviving local branch labels, within a single local energy, and reports its result. The branch vectors are orthogonal locally because each carries a different target mode. The third laboratory undoes the known Fourier phases. It measures the three Fourier effects restricted to the surviving labels, with vectors $`3^{-1/2}(\omega^{di})_i`$ for guesses $d$. They sum as effects to the identity on those labels. This attains the bound in every sector without knowing $q$. A top eigenvector can be taken nonnegative since taking absolute values cannot decrease the quotient.

When several strings per energy are used in the cyclic code, each lab can identify its own entire symbol string in the local energy basis. The same erasure works by Fourier-measuring **all** surviving strings at the first two labs and collecting the remaining amplitudes for each target symbol into one normalized vector at the third. This covers the product-copy calculation below.

Every finite component has a vertex missing a neighbor, for instance at an extremum along a generic direction. Degrees are at most six. The top eigenvalue is strictly below six on every component by summing the eigenvector equation against the all-ones vector on a connected component with positive top eigenvector. Hence $P(V)<1$ for every finite bank in this family.

## 3. Closed form for the cyclic support

The bank charge $v=\sum k_i d_i$ determines the three counts $k_i\ge0$ uniquely since $\sum k_i=n$ and the three $d_i$ are affinely independent. Edges move one unit between counts. Thus the graph is a triangle drawn **after** the energy constraints have been imposed. Its coordinates count occupations. They do not describe the shape of physical space.

Let $L=n+3$ and $a_i=\pi(k_i+1)/L$. A strictly positive eigenvector is

$$
 b_k\ \propto\ 4\prod_i\sin a_i=\sum_i\sin(2a_i).
$$

This identity uses $\sum_i a_i=\pi$. At a missing neighbor one count is $-1$, so the expression vanishes. For a given coordinate, two of the six moves leave it fixed, two raise it and two lower it. The addition formula gives eigenvalue $2+4\cos(2\pi/L)$. Positivity gives the maximum, alternatively sum $2x_v x_w\le x_v^2 b_w/b_v+x_w^2 b_v/b_w$ over edges. Therefore

$$
 \boxed{P_{\rm cyc}(n)=\frac{5+4\cos(2\pi/(n+3))}9,\qquad
 1-P_{\rm cyc}(n)=\frac89\sin^2(\pi/(n+3)).}
$$

For $n$ independent copies $|A_q\rangle$, all histories have equal amplitude magnitude. With $N=n+1$, the joint counts $K$ have multinomial law with probabilities $1/3$ each. Conditional on the counts the three target weights are $K_i/N$. It follows that

$$
 P_{\rm copy}(n)=\mathbb E\frac{(\sqrt{K_0}+\sqrt{K_1}+\sqrt{K_2})^2}{3N}.
$$

In particular $1-P_{\rm copy}\sim1/(2N)$. To see this, expand at $K_i/N=1/3$ using $\delta_i=K_i/N-1/3$. The loss is $`3\sum_i\delta_i^2/4+O(\|\delta\|^3)`$ near the center and $\mathbb E\sum_i\delta_i^2=2/(3N)$. The fourth central moments are $O(N^{-2})$ by independence of the trials, bounding both the expected remainder there and the exceptional probability outside a fixed neighborhood by $o(1/N)$.

| Previous triples | Independent copies | Optimized cyclic bank |
|---:|---:|---:|
| 0 | 0.333333 | 0.333333 |
| 1 | 0.555556 | 0.555556 |
| 2 | 0.690995 | 0.692896 |
| 10 | 0.944934 | 0.949092 |
| 50 | 0.989964 | 0.996880 |
| 100 | 0.994992 | 0.999173 |

## 4. The first failure of the simple formula

The cyclic optimum also solves the largest total-zero class through eight triples. **Every size from nine onwards admits a strict improvement even within all permutations.** The [executable finite proof](bank.py) uses integer graphs and rational enclosures for the following comparisons.

For $1\le n\le8$ form all zero-sum vectors whose coordinates lie in
$`\{-3n+4a+5b\mid a,b\ge0,\ a+b\le n,\ a,b\ \text{integers}\}`$. These are exactly the possible total-zero vectors since the three labs can arrange their symbols independently. The cyclic component is isolated. On the remaining adjacency matrix $B$, the positive integer vector $u=(I+B)^{12}\mathbf1$ satisfies $`\max_v(Bu)_v/u_v<2+4\cos(2\pi/L)`$. Multiplying by a nonnegative top eigenvector proves the upper bound. The case $n=0$ is immediate.

For $n=9,10,11$ generate sums of $n$ permutations of $(-3,1,2)$. In the component of each seed below take $b=A^6\mathbf1$. The displayed quotient exceeds the cyclic eigenvalue. The bounds use alternating series for Machin's formula for $\pi$ and cosine.

| $n$ | Seed | $b^\top A b/b^\top b$ | Cyclic success | Larger family reaches at least |
|---:|---|---|---:|---:|
| 9 | $(15,-11,-4)$ | $162660263284/29759252040$ | 0.940455735 | 0.940652447 |
| 10 | $(18,2,-20)$ | $244721470598/44073695804$ | 0.949091567 | 0.950283512 |
| 11 | $(22,11,-33)$ | $348729672138/62095430810$ | 0.955986164 | 0.957336434 |

Values are rounded. The last column gives witnesses, with no optimality claim for those particular vectors.

For $n=12$ the cyclic vertex $5d_0+7d_2=(-1,-16,17)$ has an extra neighbor $(0,-21,21)$ obtained by adding $d_2-d_1$. The latter is $3(-3,2,1)+9(1,-3,2)$ and would require cyclic counts $(5,-1,8)$. For $n>12$ append $n-12$ copies of $d_0$ to both vertices. A small positive amplitude at the extra vertex increases the numerator of the cyclic quotient at first order and the denominator only at second order. This completes the strict comparison.

## 5. What should be tested

Compare local invariant decoding, a joint invariant decoder, and separated labs given an additional clock reference on the same states. Hold phase conventions, preparation errors and the information sent in classical messages fixed. In particular, verify that the timing of a message cannot be used as an extra calibration. A high score in the last setting would be compatible with the calculation. A score above the relevant upper bound in a verified restricted implementation would require reopening the assumptions or the proof. The small difference at nine is primarily a design counterexample. The large change between zero and one reference is the cleaner first test.

The distinction between globally and locally accessible information has substantial precedent in [Verstraete and Cirac](https://arxiv.org/abs/quant-ph/0302039) and the reference-frame literature reviewed by [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). The specific claims here concern the stated three-mode preparation, graph, attainable protocol and threshold. No priority or experimental confirmation is claimed.
