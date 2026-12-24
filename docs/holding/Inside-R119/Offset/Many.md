[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Offset/Many.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Why each extra pair of signals buys two powers of accuracy

[Overview](../README.md) · [Displacement model](README.md) · [Single reader](Return.md) · [Numerical tests](../../../../papers/records-2026-12-25/Inside-R119/Offset/many.py)

Supply $N\ge1$ copies of one hidden sign, each a unit-gap qubit, and one independent clock supported on $M+1$ consecutive levels. Displace the entire clock profile by any nonnegative integer before the trial. The displacement has no separate tag. No external phase reference, discarded trials or sign-dependent control is allowed. A buffer of $N$ levels below the lowest possible initial placement suffices.

Let $m=\lceil N/2\rceil$. For fixed $N$ and large $M$, the least worst decision error obeys
$$
 \boxed{ E_N(M,\infty)=\Theta_N((M+1)^{-2m}).}
$$
The same powers hold if the answer, all signals and the clock itself have to pass a joint test. Even allowing redesigned gates for every width cannot improve the powers. A sequence of identical exchanges, a majority decision and a reversal suffice to reach them.

| Copies | Known placement, operations optimized by total energy | Unknown arbitrary displacement |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 4 | 2 |
| 3 | 6 | 4 |
| 4 | 8 | 4 |
| 5 | 10 | 6 |
| 6 | 12 | 6 |

Entries are exponents of inverse clock width in the decision error. The calibrated column uses R118, where the overlap of the two time-shifted signs has its first nonzero derivative at order $N$. Equal exponents do not assert equal finite-width probabilities. The exact equality of one and two copies under arbitrary displacement is proved [separately](README.md).

## 1. Removing an artificial freedom in the reader

Index the symmetric signal basis by excitation $i=0,\ldots,N$ and write the amplitudes as $a_i s^i$ with $a_i=\sqrt{\binom Ni/2^N}$ and sign $s$. In a total energy sector $b+k$, the input column is $`(a_i s^i x_{k-q-i})_i`$. Each sector admits a different plus effect $F_k$ between zero and identity. Compression to the displayed directions suffices.

Average performance over $`0\le q<L`$. In the sum over $k$ let $n=k-q$. Only $0\le n\le M+N$ occur. Every required average of $F_{n+q}$ differs in norm by at most $2(M+N)/L$ from the average of $F_q$. A convergent subsequence of this latter average gives a **single effect** $F$ bounding worst-case success from above. Conversely the same effect in every sector has exactly constant performance. This argument bounds all apparatuses, including those attempting to learn the offset and then to tune the measurement within the trial.

For a pure clock define a phase density with respect to $d\theta/(2\pi)$,
$$
 p(\theta)=\left|\sum_{j=0}^M x_j e^{ij\theta}\right|^2 .
$$
For a mixed clock use the corresponding mixture. The integral is one and $p\le M+1$ by Cauchy-Schwarz. Parseval applied to the columns shows that the constant effect acts on signals $|s,\theta\rangle$ with entries $`a_i s^i \exp(\mathrm{i}\,i\theta)`$, averaged over this density. This is a calculation of the observable probabilities. No classical phase measurement is required.

The mean decision error at phase $\theta$ is
$$
 L(\theta)=\tfrac12[1-\langle +,\theta|F|+,\theta\rangle+
                         \langle -,\theta|F|-,\theta\rangle].
$$
It lies in $[0,1]$ and $L(\theta)+L(\theta+\pi)=1$. Only odd frequency differences survive, up to $2m-1$. The same cancellation explains the pairing of consecutive exponents.

## 2. No hidden energy program can beat these powers

Let $d=2m-1$. The differential operator
$$
 \mathcal D=\prod_{j=1}^m (\partial_\theta^2+(2j-1)^2)
$$
annihilates all nonconstant harmonics in $L$, so $\mathcal D L=A=\frac12\prod_{j=1}^m(2j-1)^2$, where the factor $1/2$ occurs once. Let the mean error be $e$. If $2e\ge1/2$ the desired lower bound is immediate. Otherwise the sublevel set $L\le2e$ has clock probability at least one half. Its angular measure is at least $\pi/(M+1)$. It has at most $2d$ components since a nonconstant trigonometric polynomial of degree $d$ takes a fixed value at most $2d$ times on a period. Hence it contains an interval of length $\ell=\pi/[2d(M+1)]$.

Translate and scale a fixed nonnegative smooth bump of integral one into this interval, retaining unit integral. Its derivative of order $j$ has integral norm proportional to $\ell^{-j}$. Pair the differential identity with the bump and integrate by parts. Then $A\le 2e C_m\ell^{-2m}$ for a finite constant independent of the reader and clock. This proves the lower bound including readers that change with $M$.

## 3. A universal construction

In the ordinary, unshifted $N$-qubit space measure the sign of the majority in the balanced basis, breaking even ties with the first bit. Use the corresponding two orthogonal projectors as the same operation inside every total-energy sector. The full qubit basis can be used by compensating each excitation with a ladder shift. At fixed phase a bit is wrong with probability $y=\sin^2(\theta/2)$. The binomial majority error for either $2m-1$ or $2m$ copies is

```math
 L_*(\theta)=\sum_{j=m}^{2m-1}\binom{2m-1}{j}y^j(1-y)^{2m-1-j}
            =y^m\sum_{j=0}^{m-1}\binom{m-1+j}{j}(1-y)^j .
```

For even samples conditioning on a tie makes the first bit equally likely to be wrong, giving the same result as dropping a random bit. Both polynomial expressions have degree $2m-1$, vanish to order $m$ at zero and differ from one by order $m$ at one. These conditions imply equality. The second expression uses the Taylor polynomial for $y^{-m}$ at one.

This polynomial is the complement of the squared low-pass response in the shortest orthonormal Daubechies construction, after normalization to unit response at zero. See [Daubechies, 1988, Proposition 4.5 and equations (4.16)–(4.18)](https://sites.math.duke.edu/~ingrid/publications/cpam41-1988.pdf#page=69). The common equation is $`L_*(y)+L_*(1-y)=1`$ with a zero of order $m$ at $y=0$ and minimum possible degree. This correspondence concerns a real response polynomial. It does not identify a physical wave with a particular wavelet.

Choose normalized clock amplitudes proportional to $f((j+1)/(M+2))$ for a fixed nonzero smooth nonnegative function supported strictly inside $(0,1)$. Since $`L_*\le C_m y^m`$, Parseval bounds the mean loss by a constant times the squared sequence norm of the $m$-th finite difference of the zero-extended clock. Its unnormalized differences have size $O((M+2)^{-m})$ by integrating the derivative $m$ times. Their number is $O(M+2)$ and the normalization squared is of order $M+2$. This proves the upper bound. The projective return construction of [Section 4](README.md) at most doubles the error.

## 4. A rigidity test for a fixed response

For a single constant effect independent even of the width, a zero of order $2m$ in the error response forces exactly this majority polynomial, up to rotating the angle. Move the zero to the origin. The difference of the two responses contains only the $2m$ odd complex harmonics and its derivatives of orders 0 through $2m-1$ vanish at zero. The coefficient matrix is Vandermonde on distinct imaginary frequencies. The difference vanishes identically.

Conversely, reaching the power $2m$ with that fixed response demands such a zero. It has only finitely many zeros unless constant. If the greatest vanishing order is $r$, the length of the set $L\le z$ is at most a constant times $z^{1/r}$ for small $z$ by Taylor expansion near each zero. The same density argument then gives a lower bound of order $(M+1)^{-r}$. A response with no zero has a positive floor. A zero of higher order is excluded by the differential identity. Thus the whole angular curve is fixed by attaining the fastest power with one response. This does not make the physical instrument unique.

## 5. An interaction with identical exchange strength

The construction can use the same elementary exchange with each qubit. Write $X_i$ for the operator that flips bit $i$, changing the ladder in the opposite direction by one. It commutes with the joint energy. On each sufficiently high sector identify a bit string with that string and the remaining excitation in the ladder. Then $X_i$ acts exactly as the usual Pauli flip, so all these operators commute there. One may extend them at the bottom by leaving unpaired states invariant. Those sectors are never used.

Write each result reversibly into a separate degenerate bit using the projections $(I\pm X_i)/2$. The unitary that flips a register conditionally on the negative projector can for example be generated for a fixed angle by the product of that projector with the negative projector of the register's flip, multiplying this product's range by $-1$. Reversibly compute the majority into the final register and undo the individual comparisons. Since the projections commute, every temporary bit returns exactly to blank. Only the majority is retained. Storing all votes irreversibly would change the return test.

For autonomous motion put all registers on one moving carrier. If the successive energy-preserving gates are $B_1,\ldots,B_L$, use a nearest-neighbor path with forward hopping $-J\sqrt{(x+1)(L-x)} B_{x+1}/(L+1)$ and its adjoint backwards. Add $JL/(L+1)$ on the diagonal and the internal energy. Conjugating the scalar path by the cumulative product at each site gives precisely this Hamiltonian. The scalar path is the symmetric part of $J\sum_{i=1}^L(I-X_i^{\rm path})/(L+1)$ for auxiliary path spins. From site zero all path spins flip at $\pi(L+1)/(2J)$, so the carrier arrives exactly at the far end with all gates applied, in the free frame. A pickup window and eventual memory protection remain additional resources. For the underlying constructions see [Christandl et al.](https://arxiv.org/abs/quant-ph/0411020) and [Åberg's energy ladder](https://arxiv.org/abs/1304.1060).

This fixed-operation model assumes constant **matrix elements** of the ladder shift. A bare harmonic-oscillator annihilation operator has matrix elements growing like the square root of occupation. Replacing one with the other requires a physical justification. The exponents are limits under the stated class of controls. No material implementation or optimal finite-width leading coefficient for every $N$ is asserted.
