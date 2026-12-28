# What one closing edge buys a recorder

**Daniel John Murray · Bounded Observer · R345 · Fixed continuous-time dynamics**

[Reproducible checks](static.py) · [Numerical report](static.txt)

Four spins in a line cannot write a bit to a second site while keeping the original with worst-case error below one half. Join the two ends by one more identical bond. The same four spins can now leave the original bit in place and write **both the bit and its complement**, with error as small as desired. Perfect recording at a finite time is impossible on either device.

The difference comes from what happens when two excitations can pass each other by going round a loop. There is no programmed sequence of gates.

## 1. Scope and statements

Use a finite connected simple graph. Each site holds a two-level system. On every edge the interaction swaps $01$ and $10$ with coefficient 1 and annihilates $00$ and $11$. With $\hbar=1$ the fixed evolution is

```math
U(T)=\exp(-iTH),\qquad
H=\sum_{\{i,j\}\in E} (|01\rangle\langle10|+|10\rangle\langle01|)_{ij}.
```

Time is in inverse coupling units. At the start, site $D$ carries the occupation bit $b$, site $S\ne D$ is occupied and all others are empty. This same ancillary state is used for both inputs. At the read time demand occupation $b$ at $D$ and either $b$ or $1-b$ at a specified $O\ne D$, choosing one convention in advance. Allow $O=S$ unless explicitly excluded. Error means the larger, over the two inputs, of the probabilities that **any** required occupation is wrong.

For graphs of maximum degree two the following statements hold.

* Every path and every odd ring has error at least $1/2$ at every time.
* No path or ring permits either convention exactly at a finite time.
* If the output must be initially empty, a direct copy cannot have arbitrarily small error on any path or ring. A complementary record can have arbitrarily small error **exactly on rings of size $2^k$, $k\ge2$, with $O$ opposite $S$ and $D$ elsewhere**.
* For these rings the same sequence of times also writes a direct copy on the initially occupied site $S$. On the square an explicit clock schedule gives the sharp asymptotic cost below.

These claims concern classical inputs and simultaneous final occupations. They allow motion of the data during the evolution. A permanently preserved occupation throughout the run, copying an arbitrary quantum state and keeping a durable record after readout are different requirements.

## 2. One excitation and two

Let $A$ be the adjacency matrix and $W=\exp(-iTA)$ the one-excitation walk. For a path set $B=A$. For a ring, number the sites in order from 0 and set $B=A$ except for replacing **both** entries of the closing bond by $-1$. Put $V=\exp(-iTB)$. The minus sign belongs only to the calculation. Every physical coupling remains positive.

In the two-excitation sector, identify the basis state with occupied sites $`j<k`$ with $e_j\wedge e_k$. The two-excitation generator is the additive lift

$$
x\wedge y\longmapsto Bx\wedge y+x\wedge By .
$$

Indeed an attempted hop onto an occupied site gives zero. Every other hop has positive coefficient once the pair is sorted. The only order-reversing hops cross the closing bond, where the extra minus sign cancels the sign of sorting. Differentiating the evolved wedge gives the propagator $x\wedge y\mapsto Vx\wedge Vy$.

Thus for $b=1$ the probability of occupation at site $z$ is

$$
p_z=|V_{zD}|^2+|V_{zS}|^2 .
$$

This follows by summing the squared two-by-two minors over the other occupied site and using column orthonormality. For $b=0$ it is $|W_{zS}|^2$.

The path construction is related to the hard-core transfer analysis of [Large, Underwood and Feder](https://arxiv.org/abs/1412.1022). The half-integer wave numbers for even excitation count are familiar in the periodic XX chain, for example [Tsukerman, equations 9–10](https://arxiv.org/pdf/1611.01806#page=3). We use these sectors together to ask a conditional recording question.

## 3. A uniform obstruction on paths and odd rings

On a path $V=W$. On an odd ring, with $J_{jj}=(-1)^j$, one has $B=-JAJ$ and $V=J\overline WJ$. Thus in both cases $|V_{ij}|=|W_{ij}|$.

Write $P_0,P_1$ for success under the respective inputs. For a direct copy $P_0=1-|W_{DS}|^2-|W_{OS}|^2$. The two excitations must finish on $D,O$ for input 1. The squared determinant of the submatrix with rows $D,O$ and columns $D,S$ is at most $|V_{DS}|^2+|V_{OS}|^2$ by the product of column norms squared. Thus $P_1\le1-P_0$.

For a complementary copy $P_0=|W_{OS}|^2$ and $P_1\le1-p_O\le1-|V_{OS}|^2$. Again $P_0+P_1\le1$. This proves the one-half bound.

## 4. Why perfect retention constrains the entire ring

On an even ring the matrix $B$ is the sum of a cyclic shift with one negative seam and its inverse. This signed shift has $`n`$th power $-I$. The magnitude of each entry of $V$ depends only on the displacement, up to reflection. The amplitude to the opposite site is identically zero. Indeed the Fourier modes have angles $(2j+1)\pi/n$ for $`0\le j<n`$. Pairing each angle with its negative gives equal dynamical phases and cancelling factors at displacement $n/2$.

If $p_D=1$, row $D$ of $V$ has support only on $D,S$. An off-diagonal entry at $S$ requires an equal magnitude at the reflected site, unless $S$ is opposite, in which case the amplitude vanishes. Thus row $D$ has only its diagonal entry. Commutation with the signed shift forces $V$ to be a scalar times the identity. The same conclusion holds for any matrix limit along times with $p_D\to1$. Such subsequential limits exist by compactness.

Consequently the two excitations finish back at $D,S$ whenever retention is perfect. The same outcome has probability tending to one along a sequence approaching perfect retention. A direct output must therefore use $S$. A complementary output must use a site other than $S,D$.

### No exact time on an even ring

The eigenvalues of $B$ are $\gamma_j=2\cos((2j+1)\pi/n)$. For even $n$ they occur in opposite pairs. If $V$ is scalar at $T>0$ then $T\gamma_j$ is an integer multiple of $\pi$ for each $j$. Hence

$$
\gamma_1/\gamma_0=2\cos(2\pi/n)-1
$$

is rational. Twice the cosine here is an algebraic integer, being the sum of two roots of unity. Since a rational algebraic integer is an integer, only $n=4,6$ remain among even $n\ge4$.

In either convention, the single excitation must leave both $S$ and $D$ empty. On the square the return amplitude at $S$ is $\cos^2 T$. Its zeros are odd multiples of $\pi/2$, incompatible with $T\sqrt2$ being an integer multiple of $\pi$.

On the six-ring the return amplitude is $(\cos 2T+2\cos T)/3$. Up to nonzero constant factors the amplitudes at distances 1, 2 and 3 are respectively

$$
\sin 2T+\sin T,\qquad \cos 2T-\cos T,\qquad \sin 2T-2\sin T.
$$

None vanishes with the return amplitude. For distances 1 and 3 the possible cosines are among $1,-1,-1/2$. For distance 2 a common zero would require $\cos T=\cos 2T=0$. This completes the finite-time obstruction.

## 5. Which initially empty outputs can approach certainty?

A complementary output requires single-excitation transfer from $S$ to $O$. Reflection symmetry requires $O$ to be antipodal. [Pal and Bhattacharjya](https://arxiv.org/abs/1607.03598) characterize such arbitrarily accurate transfer on cycles. We give the short argument needed here and show simultaneous revival of the **other** sector.

Let $\alpha_j=2\cos(2\pi j/n)$. Along a convergent subsequence, successful antipodal transfer forces $e^{-iT\alpha_j}\to\omega(-1)^j$ for a common unit phase $\omega$. This follows by taking the Fourier transform of the transferred column. If $n$ has an odd divisor $d>1$, then

$$
\sum_{\ell=0}^{d-1}\alpha_{j+\ell n/d}=0.
$$

The product of their phases must be 1. Since $n/d$ is even and $d$ odd, the limiting product is $\omega^d(-1)^j$. Taking $j=0$ and $j=1$ gives a contradiction.

Conversely, take $n=2^k$, $k\ge2$, and $\eta=\exp(\pi i/n)$. The combined positive frequencies of the ordinary and signed walks are

```math
\eta^j+\eta^{-j},\qquad 0\le j<n/2 .
```

Even $j$ come from the ordinary sector and odd $j$ from the signed sector. They are jointly linearly independent over the rationals. In the power basis for $\eta$, the constant is 2 for $j=0$ and the remaining elements are $\eta^j-\eta^{n-j}$ with disjoint supports. The minimal polynomial is $X^n+1$, as seen by shifting by 1 and applying Eisenstein at 2.

For completeness, a continuous positive-time flow with these independent frequencies visits every open phase box. The time average of every nonconstant Fourier character tends to zero by integrating a nonzero frequency. The same averaging statement extends from trigonometric polynomials to continuous functions by uniform approximation. A nonnegative continuous function supported in the box with positive integral must therefore take positive values at arbitrarily late times.

Choose all signed-sector phases close to 1. For ordinary mode $\ell$ choose the phase close to $(-1)^{n/4+\ell}$. The zero frequency is assigned 1 and negative or repeated frequencies are consistent because $n/2$ is even. Therefore $V$ approaches the identity while $W$ approaches the antipodal shift times a common phase. This proves the simultaneous claim. The ordinary transfer alone would not suffice.

## 6. The square gives a sharp clock cost

Number the square $S=0,D=1,O=2,R=3$ in order. Demand the three readings $(D,S,O)=(b,b,1-b)$ together. The success probabilities are

$$
P_0=\sin^4 T,\qquad P_1=\left(\frac{3+\cos(\sqrt8 T)}4\right)^2 .
$$

For input 0 the single excitation must reach the antipode. For input 1 the adjacent pair must return. The six two-excitation configurations form the complete bipartite graph $K_{2,4}$ between the two opposite pairs and the four adjacent pairs. The adjacent starting state has squared weight $1/4$ on the uniform adjacent vector, which oscillates with frequency $\sqrt8$. The orthogonal remainder stays fixed. This gives $P_1$ directly.

Let $E(T)=\max(1-P_0,1-P_1)$. The exact large-time lower envelope for this joint task is

$$
\boxed{\liminf_{T\to\infty} T^2 E(T)=\frac{\pi^4}{128}.}
$$

**Construction.** Starting at $(p,q)=(1,1)$, repeatedly replace it by $(3p+4q,2p+3q)$. Then $p$ stays odd and $p^2-2q^2=-1$. Write $z=p+\sqrt2 q$. Read at the midpoint of $\pi p/2$ and $\pi q/\sqrt2$, namely $T=\pi z/4$. The distance to either ideal time is $\pi/(4z)$. For offsets $x=T-\pi p/2$ and $y=T-\pi q/\sqrt2$ we have

$$
1-P_0\le 2x^2,\qquad
1-P_1\le (1-\cos(\sqrt8 y))/2\le 2y^2 .
$$

Thus $E(T)\le\pi^2/(8z^2)=\pi^4/(128T^2)$. If the read time has unknown error at most $\tau$, the corresponding upper bound is $2(\pi/(4z)+\tau)^2$.

**Lower bound.** Take any sequence with $T\to\infty$ and $T^2 E(T)$ bounded. Choose the nearest ideal times of each type, with odd $p$ and integer $q$. Then $x,y\to0$ by the exact probability formulas. The two failures are $2x^2+O(x^4)$ and $2y^2+O(y^4)$. Since $p^2-2q^2$ is a nonzero integer,

$$
\max(|x|,|y|)\ge \frac{|x-y|}{2}
=\frac{\pi|p^2-2q^2|}{4z}\ge\frac{\pi}{4z}.
$$

Now $z/T\to4/\pi$. Substitution gives the matching lower bound. The result is a limit inferior along well-chosen times. Waiting an arbitrary longer time need not improve the error.

| $p$ | $q$ | Approximate $T$ | Certified upper bound on joint error at the exact midpoint |
|---:|---:|---:|---:|
| 7 | 5 | 11.051391 | 0.006235986734 |
| 41 | 29 | 64.412226 | 0.000183570310 |
| 239 | 169 | 375.421965 | 0.000005403806 |
| 1,393 | 985 | 2,188.119565 | 0.000000159074 |

## 7. Reproduction and remaining costs

Run `python static.py` with Python 3.10 or newer, standard library only, assertions enabled. The [report](static.txt) uses rational upper bounds $\pi<22/7$ and $\sqrt2>141421356237/10^{11}$. The script also checks the two-excitation generators using integers, the finite power-basis examples symbolically and the square probabilities by a separate high-precision matrix exponential. Those finite checks accompany the general proofs.

This is an isolated, exactly uniform, time-independent model. The result supplies the internal dynamics between preparation and reading. It assumes the specified blank, initialization, coherence for the chosen duration, an accurate read time and occupation measurements. It provides no latch or automatic stopping mechanism. A built-in clock, preparation, readout and reset have separate physical costs. There is no assertion here of impossibility for graphs with branching, or a classification of all approximate direct records when the output is allowed to start occupied. The result gives no experimental validation of any implementation.

