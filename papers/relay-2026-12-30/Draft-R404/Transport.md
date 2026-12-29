# How long must a local observer listen to hear the shape of a finite world?

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Local synthetic models and written theorem**

[Local replacement](Port.md) · [Earlier influence bound](../Draft-R399/Reach.md) · [Random preparation](../Draft-R396/Reachable.md) · [Checks](transport.py) · [Results](transport.txt)

An observer can agree with every neighbour about every short walk and still miss a large difference in how waves travel around the world. Here two finite periodic triangulations have the same number of sites and the same local rule at every site. Their slowest nonconstant frequencies can differ by an arbitrarily large factor. One local observer can tell them apart, given a stable reference and enough time. The observer can run the distinguishing test without keeping a count of the elapsed ticks.

The two geometries are supplied as examples. The result concerns how one could discover a difference between them. It supplies no dynamics selecting either one.

## 1. Two webs and one transport law

Choose integers $`4\le h<L`$ with $h$ dividing $L$. Use triples of residues with periods
$$
 (L,L,L)\quad\text{or}\quad (h,L,L^2/h).
$$
Call these the equal and thin webs. Each has $B=L^3$ vertices. Triangulate by taking, for each starting triple and each permutation of the three coordinate directions, the four successive vertices obtained by adding the three unit steps in that order. This cuts each combinatorial cube into six tetrahedra. No edge lengths enter the dynamics. The periodic combinatorics and the choice of three directions are assumptions.

The neighbours of a vertex are the nonzero steps $`s\in\{0,1\}^3`$ and their negatives. If $s$ uses $b$ coordinates, the number of tetrahedra containing the edge is
$$
 n_s=(4-b)b!(3-b)!,
$$
giving $6,4,6$ for $b=1,2,3$. Indeed the $b$ specified additions must occur consecutively. There are $4-b$ possible starting positions and the starting triple of the tetrahedron is determined by the permutation and position. Each vertex has 14 neighbours and touches 24 tetrahedra. The sum of edge incidences there is 72.

Use the untwisted scalar transport matrix $P$ with entries $P_{v,v\pm s}=n_s/72$. Equivalently, orient each edge in the positive direction, define the weighted incidence

```math
 (Cf)_{v,s}=\sqrt{n_s/72}\,(f_v-f_{v+s}),\qquad C^\dagger C=I-P,
```

and fix units by taking the single-excitation generator

```math
 D=\begin{pmatrix}0&C^\dagger\\C&0\end{pmatrix}
```

on vertices plus edges. The vertex part satisfies the wave equation $\ddot f=-(I-P)f$. A launch at a vertex $o$ gives a real return amplitude
$$
 a(t)=\langle o|e^{-itD}|o\rangle
 =\langle o|\cos(t\sqrt{I-P})|o\rangle .
$$
Only the vertex launch is used. Edge modes orthogonal to the range of $C$ have zero launch weight.

## 2. What short observations cannot see

Every rooted induced neighbourhood of graph radius $R$ agrees between the two webs for $`2R+1<h`$. A step changes each coordinate by at most one. Lifting walks to integer triples then preserves all identifications and adjacencies in those neighbourhoods. The same argument gives an exact difference at a particular walk length. At every root,

```math
 (P_{\rm thin}^j)_{oo}=(P_{\rm equal}^j)_{oo}\quad(0\le j<h),\qquad
 (P_{\rm thin}^h)_{oo}-(P_{\rm equal}^h)_{oo}=2(1/12)^h .
```

A closed walk shorter than $h$ has zero winding. At length $h$ the only new possibilities have first coordinate $+1$ at every step or $-1$ at every step. In each case the other coordinates must stay fixed because all nonzero components of a step have the same sign. This leaves exactly two walks, each using edges of transition weight $6/72$.

The odd root moments of $D$ vanish. Its moment of order $2j$ is $`((I-P)^j)_{oo}`$. Thus the first difference in $a(t)$ is $2(1/12)^h t^{2h}/(2h)!$ in the thin web's favour. The signals can already differ at arbitrarily small positive times. Early access raises a precision problem.

**A bound that allows active interrogation.** Start the excitation in the span of the root and a stationary local reference mode. Allow arbitrary finite reader memory, identical initial data, and a fixed finite list of free waits with total duration $T$. Between them the reader can act unitarily on the root and reference modes together with its memory. On all other positions each control acts as the identity on position times a common memory unitary. Thus it can learn whether a return occurred and change later controls using its memory. Measurements and their records can be retained coherently. The reader has no remote control of individual edges or positions. Trace out the excitation after the last control, keeping the whole reader memory, including any aborts.

For the two resulting memory states the bound is

```math
 \tfrac12\|\rho_{\rm thin}-\rho_{\rm equal}\|_1
 \le \min\left(1,\sum_{n\ge2h}\frac{(2\sqrt2 T)^n}{n!}\right). \tag{1}
```

**Proof.** Extend $D$ by zero on the stationary mode. Expand the free propagators on both sides of the density matrix. For comparing coefficients only, write each control as a position identity times a memory operator plus terms $|b\rangle\langle c|$ times memory operators, with $b,c$ the root or reference. Tracing out the excitation leaves products of matrix elements of powers of $D$ between these two modes. This follows by joining consecutive powers wherever the control term has position identity, including at the final trace. Every such element agrees up to order $2h-1$. All contributions of total degree below $2h$ therefore cancel.

For the norm estimate keep the controls intact. They have operator norm one, $`\|D\|\le\sqrt2`$ since $P$ is symmetric stochastic, and partial trace contracts trace norm. The multinomial sum at degree $n$ is bounded by $(2\sqrt2 T)^n/n!$ for each web separately. The half in the trace distance cancels the factor two. This proves (1). If $T/h$ stays below a fixed constant smaller than $1/(e\sqrt2)$, the bound decays exponentially in $h$ by $n!\ge(n/e)^n$. This argument covers adaptive choices of local gates on the fixed waiting schedule. It gives no bound independent of time on rare, postselected outcomes.

## 3. The global difference is large

For periods $(l_1,l_2,l_3)$ let $k_i=2\pi m_i/l_i$ with centered integer representatives $m_i$. The Fourier eigenvalues of $I-P$ are
$$
 \lambda(k)=\sum_{s>0}\frac{n_s}{36}(1-\cos(k\cdot s)),
$$
where $s>0$ denotes the seven chosen positive steps. Every mode has weight $1/B$ in the root spectral measure, and only the constant mode has eigenvalue zero. If $g$ is the least positive eigenvalue and $`l_*=\max_i l_i`$, then

```math
 \frac16(1-\cos(2\pi/l_*))\le g\le\frac59(1-\cos(2\pi/l_*)).
```

For the lower bound keep a coordinate edge with nonzero wave number. For the upper bound take a fundamental mode in the longest direction. The steps containing that direction have total coefficient $(6+4+4+6)/36$. The slowest positive **frequency** from a vertex is $\sqrt g$. Its thin-to-equal ratio tends to zero as $h/L\to0$, including sequences with $h\to\infty$ such as $L=h^2$. All fixed-radius local tests eventually agree along this sequence.

## 4. One observer can detect the difference with no elapsed-time register

Assume $h\le L/24$, and give the reader $L$, a calibrated tick, a stable local reference, independent random choices and repeatable launches. Split one excitation equally between $o$ and the reference. After a random integer wait $t$ recombine locally and score $+1$ or $-1$ for the symmetric or antisymmetric output, zero if the excitation is elsewhere. The two nonzero outcome probabilities are $|1\pm a(t)|^2/4$, so the mean is $a(t)$. No trials are discarded.

**Claim.** The following procedure uses at most $12L$ ticks on average and produces a mean score in the thin web exceeding that in the equal web by more than $1/(2B)$. It has unbounded possible duration. This is an upper cost for a particular test. The short-time bound does not establish optimality.

Let $M=6L$, $r=1-1/M$, $b=(1-r)/(1+r)$ and $c=(1+r^2)/(1-r^2)$. Take a geometric wait $G$ with $\Pr(G=n)=(1-r)r^n$ for $n\ge0$. As in [the local test](Port.md), this is a constant independent stopping chance at each boundary. Choose the following branches with probabilities shown, using independent waits.

| Wait | Probability |
| --- | --- |
| $0$ | $b^2c$ |
| $1+G$ | $2r b^2 c M$ |
| $1+G+G'$ | $2r b^2 M^2$ |

To verify the probabilities, the difference of two independent geometric waits has law $b r^{|n|}$ on the integers. The sum of two independent copies of this difference has law $b^2r^{|n|}(|n|+c)$ by direct convolution. Its absolute value has precisely the displayed mixture, since $\Pr(G+G'=n-1)=n r^{n-1}/M^2$ for $n\ge1$. The reader runs the mixture directly, with at most two geometric stages. The mean wait is at most $1+2(M-1)<12L$.

Cosine is even, so the expectation of $\cos(t\sqrt\lambda)$ equals the characteristic function of that signed sum at $\sqrt\lambda$. Summing the geometric series gives the nonnegative response
$$
 F(\lambda)=\left(1+4rM^2\sin^2(\sqrt\lambda/2)\right)^{-2}.
$$
The expected score is $B^{-1}\sum_k F(\lambda(k))$. The equal constant-mode terms cancel. Two opposite fundamental modes along the longest thin direction each satisfy
$$
 M^2\lambda \le 40\pi^2(h/L)^2 < 25/36,
$$
so each contributes at least $(36/61)^2$ to the unnormalized sum.

In the equal web a nonzero centered mode with $j=\max_i |m_i|$ satisfies $\lambda\ge4j^2/(3L^2)$ by the coordinate lower bound and $\sin x\ge 2x/\pi$ on $[0,\pi/2]$. Also $0\le\lambda\le2$, so $\sin(\sqrt\lambda/2)\ge\sqrt\lambda/\pi$. There are at most $(2j+1)^3-(2j-1)^3\le26j^2$ such modes. The entire nonconstant sum obeys
$$
 \sum_{k\ne0} F(\lambda(k))
 \le26\left(\frac{\pi^2}{192r}\right)^2\sum_{j\ge1}j^{-2}<0.15,
$$
using $\pi^2<10$, $r>0.99$ and $\sum_{j\ge1}j^{-2}<2$. Therefore the score gap exceeds $(2(36/61)^2-0.15)/B>1/(2B)$, as claimed.

The threshold $(1+0.42)/B$ lies more than $1/(4B)$ away from both predicted means. For independent launches the bounded-sample inequality gives error at most $\exp(-N/(32B^2))$ after $N$ trials under either model. The cost in launches can be very large. Reference drift, a wrong tick, loss of coherence and the physical origin of the stopping choice are outside the ideal calculation.

## 5. Does limited access change which geometry occurs?

Let a finite set of webs have prior law $\pi$. Any passive protocol, however detailed, gives a stochastic record channel $K(y|W)$ when all outcomes are retained. Its induced law is $\sum_W\pi(W)K(y|W)$. Summing over records restores $\pi$. In particular, for deterministic record classes and a reversible web transition matrix, summing detailed balance over two classes makes the stationary flux between them symmetric. The induced stationary class masses are the sums of their web masses. Assigning equal mass to each class is an extra choice. Even a three-web uniform ensemble gives masses $2/3,1/3$ when two of the webs look alike. If a selected record event makes a web property $S$ at least $1-\epsilon$ likely, that event itself has probability at most $\pi(S)/(1-\epsilon)$.

A physical reader could instead affect the equilibrium. For example, let a web's weight be multiplied by $`\mathrm{Tr}\,\exp[-\beta(H_R+V_W)]`$, where the reader Hamiltonian and dimension are fixed, $\beta\ge0$ and $`\|V_W\|\le u`$ for all webs. Every ordered eigenvalue moves by at most $u$ by the variational principle. Relative to the uncoupled reader the multiplier lies in $[e^{-\beta u},e^{\beta u}]$. Any two nonempty events of positive prior mass can therefore change their log odds ratio by at most $2\beta u$. With fixed $\beta$ and $u$, this cannot reverse a disadvantage growing linearly in $B$ on a logarithmic scale. No such growth rate is assumed for the specific pair above.

The distinction matters for the programme. Local records constrain inference about geometry. A rule selecting a geometry needs its own physical justification. This example uses a scalar wave and no dynamical gravity, spin selection or cosmological data.
