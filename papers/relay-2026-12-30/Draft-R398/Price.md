# A record that stays written pays for a clock

**Daniel John Murray · Bounded Observer R398 · 30 December 2026 · Written theorem**

[Overview](README.md) · [Imperfect records](Imperfect.md) · [Autonomous example](Repair.md) · [Calculations](price.py) · [Log](price.txt)

A piece of matter starts in a distinguishable condition. At any of the next $L-1$ equally spaced times it can be inspected for the first time and found outside that condition with certainty. The matter already contains $L$ perfectly distinguishable times. There need be no externally visible display of those times, and the record can have just two readings.

This observation gives an exact minimum for the initial free energy above equilibrium, allowing arbitrary finite spectra, degeneracy and initial mixtures. The generator at equality is determined on the occupied system up to the embedding of its time states and a thermal degree of freedom. It does not determine what computation is performed between those states.

## 1. Cost and assumptions

Use finite complex quantum mechanics, $\hbar=k_B=1$, inverse temperature $\beta>0$, a fixed Hermitian $H$, spacing $T>0$, $U=e^{-iTH}$, and a density matrix $\rho$. Let $P$ be the support projection of $\rho$. Suppose a ready projection $B$ contains $P$ and
$$
 e_k=\mathrm{Tr}(B U^k\rho U^{-k})=0,\qquad k=1,\ldots,L-1,\qquad L\ge2. \tag{1}
$$
A perfectly persistent change of one initially definite binary sign is enough. Each experiment leaves the motion alone until its one inspection. No reset, measurement cost, bath or cycling cost is included in the price. We compare the initial state with the Gibbs state of its own fixed generator, at a supplied temperature. Use natural logarithms. The dimensionless cost is

```math
 D(\rho\Vert\gamma_H)=\log Z+\beta\mathrm{Tr}(\rho H)-S(\rho),
 \quad Z=\mathrm{Tr}\,e^{-\beta H},\quad\gamma_H=e^{-\beta H}/Z .
```

Divide by $\beta$ to express it in energy units. With $a=\beta/T$, the sharp bound is
$$
 \boxed{D(\rho\Vert\gamma_H)\ \ge\ C_L(a)=
       \log\frac{\sinh(\pi a)}{\sinh(\pi a/L)}.} \tag{2}
$$
At small $a$ this tends to $\log L$. The increase for larger $a$ charges the rate at which the times must be distinguished. A time-independent offset of every energy has no effect. There is no assumed period, energy ceiling, number of levels or clock subsystem.

## 2. Orthogonal times

From (1), $B U^k P=0$ by positivity and faithfulness on the support. Thus the $L$ spaces $U^jP$ (meaning their ranges, $`0\le j<L`$) are pairwise orthogonal, by taking positive differences. In particular the dimension is at least $`L\mathrm{rank}\,P`$. For each unit vector $v$ in the support the spectral probability measure of $x=TH$ obeys

```math
 \mathbb E_v e^{ikx}=0\quad(1\le k<L).
```

We next need an exponential moment inequality with exactly these constraints. It must hold on the actual energy line since a high energy can have the same phase as a low energy at every inspection.

## 3. The exponential moment lemma

For any finite real distribution with the above vanishing moments,
$$
 \boxed{\mathbb E e^{-a(x-\mathbb E x)}\ge
 c=\frac{\sinh(\pi a)}{L\sinh(\pi a/L)}.} \tag{3}
$$
Equality requires equal weights on a translate of the $L$ consecutive real numbers $2\pi j/L$, $j=0,\ldots,L-1$. Arbitrary independent lifts by full turns are excluded.

**Proof.** Shift $x$ by a common constant so $\mathbb E e^{-ax}=1$. This keeps the zero moments and the centered cost. Set
$$
 F(x)=e^{-ax}+ax,\quad
 x_j=\alpha+2\pi j/L,\quad
 e^{-a\alpha}=\frac{L(1-e^{-2\pi a/L})}{1-e^{-2\pi a}} .
$$
The uniform average of $e^{-ax_j}$ is one, so $\sum_j F'(x_j)=0$. There is a unique real trigonometric polynomial $p$ of degree at most $L-1$ taking the same values and derivatives as $F$ at all $x_j$. Indeed the dimension is $2L-1$. The sum of the derivative samples is zero for every such polynomial. The sample map has trivial kernel since a nonzero trigonometric polynomial of this degree cannot have $L$ double zeroes in a period, by multiplying its Laurent polynomial by $z^{L-1}$ at $z=e^{ix}$. Thus that one compatibility condition suffices. Its constant coefficient is the average of the sample values,
$$
 p_0=1+a(\alpha+\pi(L-1)/L)=1+\log c .
$$

Here is the sign of the interpolation error on the entire real line. Let $b$ solve $F(b)=F(b+2\pi)$, so $e^{-ab}=2\pi a/(1-e^{-2\pi a})$. All nodes lie strictly inside this interval because, for $h=2\pi a/L$,
$$
 a(\alpha-b)=\log(h/(1-e^{-h}))\in(0,h).
$$
Write $R=F-p$. The periodic polynomial
$$
 R''+aR'=a^2-p''-ap'
$$
has nonzero mean $a^2$, hence at most $2L-2$ zeroes counted with multiplicity in a period. The $L$ double zeroes of $R$ already force at least that many by Rolle's theorem, first on $R$ and then on $e^{ax}R'$. Any extra zero, including an endpoint or a higher multiplicity, would force too many strictly inside the period. Hence $R$ has one strict sign away from the nodes, and $R'$ has no zero before the first node or after the last in this interval. If $R$ were negative, its derivative would be positive at the left end and negative at the right. But $R'(b+2\pi)-R'(b)=2\pi a^2>0$. Therefore $R\ge0$. Finally $F(x+2\pi)-F(x)$ increases strictly through zero at $b$, so the representative in this interval minimizes $F$ over all full turns. The minorant holds globally, with equality only at the nodes.

Taking expectations gives $1+a\mathbb E x=\mathbb E F(x)\ge p_0$. Undoing the common shift proves (3). Equality forces support on the nodes, where the vanishing moments determine equal probabilities by finite Fourier inversion.

## 4. Price and equality

Write the positive eigenvalues of $\rho$ as $p_r$ with eigenvectors $v_r$ and put $\mu_r=\langle v_r,Hv_r\rangle$. The orthogonal copies of these vectors give
$$
 Z\ge L\sum_r\langle v_r,e^{-\beta H}v_r\rangle
   \ge Lc \sum_r e^{-\beta\mu_r}.
$$
The first inequality uses that evolution commutes with the Gibbs weight. The second is (3). Substitution into the cost gives (2) plus the nonnegative relative entropy of $p_r$ from the probabilities proportional to $e^{-\beta\mu_r}$.

At equality there are no unused dimensions since $e^{-\beta H}$ is strictly positive. Each $v_r$ has exactly $L$ occupied energies
$$
 E_{rj}=\mu_r+\frac{2\pi}{LT}\left(j-\frac{L-1}{2}\right)
$$
with equal spectral weights. Its $L$ translates span its $L$ spectral components by Fourier inversion. The spans for distinct $r$ are orthogonal, even if some energies coincide. Choosing the normalized spectral components as a basis gives
$$
 H=H_{\rm time}\otimes I+I\otimes H_{\rm rest},\qquad
 \rho=|+\rangle\langle+|\otimes\gamma_{\rm rest}. \tag{4}
$$
Here $H_{\rm time}$ has the centered evenly spaced levels in the display, $|+\rangle$ is their uniform superposition, and $H_{\rm rest}$ has eigenvalues $\mu_r$. The ready projection equals the launch support since all remaining dimensions are used by later times. Conversely (4) with this ready projection attains equality. The coordinates in (4) are reconstructed. They need not be the original physical parts or accessible as separate instruments.

## 5. Bandwidth and the price of direct links

For comparison (1) implies
$$
 (\max E-\min E)T\ge2\pi(1-1/L).
$$
Center the energy interval at zero. If its phase width is at least $2\pi$ this is immediate. Otherwise take the first $L-1$ translates of one supported unit vector. The compression of $\cos(TH)$ to these orthogonal directions has zero diagonal and $1/2$ on the two adjacent diagonals, with all other entries zero, by the zero moments. Its smallest eigenvalue is $-\cos(\pi/L)$ by the sine eigenvector with alternating signs. The minimum of cosine on the centered interval must be at most this small. This proves the comparison, including $L=2$. Equality in (2) attains the width bound when all $\mu_r$ agree.

There is a consequence for the geometry of an efficient observer. Let $P_j=U^jPU^{-j}$. In every price minimizer the singular values of the map from the $`j`$th time subspace to the $`k`$th for $j\ne k$ are all
$$
 \boxed{\sigma(P_k H P_j)=\frac{\pi}{LT|\sin(\pi(k-j)/L)|}.} \tag{5}
$$
Indeed in (4) these matrix elements are first Fourier moments of the evenly spaced energies, up to rest phases and choice of bases. Differentiate the finite geometric sum at a nontrivial $`L`$th root. The constant offset drops out and the modulus of $\sum_{s=0}^{L-1} s z^s$ is $L/|1-z|$. Thus a missing direct matrix element between two entire time spaces excludes equality for that hardware. These spaces are defined by a physical history. They are not positions in a preassigned spatial lattice. Exact minimum cost requires long links in **time labels**. Turning that into a claim about spatial distance would require an additional result.

## 6. Scope and context

The orthogonal-time bandwidth comparison belongs to the line of work on distinct states in dynamics, including [Margolus, propositions 1 and 8](https://arxiv.org/abs/2111.00297). Thermodynamic operation of autonomous clocks has other costs, as in [Erker and colleagues](https://arxiv.org/abs/1609.06704). The objective here is initial Gibbs relative entropy in an isolated unitary model. The entropy of reading, erasing or continuously running an apparatus is not computed by (2). The earlier [R392 grid problem](../Draft-R392/Ticks.md) starts with prescribed return phases for several questions. Here orthogonality alone selects the phase measure at the minimum without a prescribed generator period.

This is a written derivation with synthetic checks, without a claim of priority. [Imperfect](Imperfect.md) gives a bound using only the measured return errors. [Repair](Repair.md) shows how the clock can be part of a device which needs its record to recover an unknown state.
