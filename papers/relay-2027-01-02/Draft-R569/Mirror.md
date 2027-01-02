# A reflection about the matched vector using only paired trips

**R569 · Finite controller theorem**  
[Gap and hidden paths](Decay.md) · [Matched reference](../Draft-R568/Reference.md) · [Paired transport](../Draft-R567/Pair.md) · [Script](mirror.py) · [Output](mirror.txt)

A common unknown change of frame cancels when a register and its conjugate go through the same door. The invariant vector then specifies a comparison that requires no table of matrix entries. If it is the only invariant, the doors themselves suffice to **recognize** it coherently.

## 1. Allowed operations and result

Take $V_i=U_iU_5^\dagger$ with $V_5=I$ and $i=1,\ldots,5$. On a pair of dimension $q^2$ use

$$
 T_{ij}=(V_i V_j^\dagger)\otimes\overline{(V_i V_j^\dagger)},\qquad
 \Omega=q^{-1/2}\sum_x |x,x\rangle .
$$

A paired trip is one coherent call controlled by the two indices, with inverse and idle allowed. It uses two paired door traversals since $V_i V_j^\dagger=U_iU_j^\dagger$. An idle branch can choose equal indices. Ancillary controls are allowed. For the lower bounds all direct operations on the pair must be these calls: a separately supplied universal gate set on the pair would destroy that lower-bound model. A synchronized conjugate representation, coherent calls, pure control memory and phase stability are inputs. The paired model does not supply the ability to route the first register separately.

Let $J\psi=|\eta\rangle\otimes\psi$ for the uniform index state $\eta=5^{-1}\sum_{ij}|i,j\rangle$. In row vectorization $W=\sum_{ij} T_{ij}/25=XX^\dagger$ is exactly the channel of [Decay §1](Decay.md) regarded as a matrix on the pair. Its eigenvalues are in $[0,1]$, and $W\Omega=\Omega$. Suppose a bound $g>0$ is known on the gap

```math
 \gamma=1-\|W-|\Omega\rangle\langle\Omega|\|_{\rm op}\ge g.
```

For $0<\epsilon<1$ a unitary circuit implements $R_\Omega=2|\Omega\rangle\langle\Omega|-I$ with **joint state-vector error at most $\epsilon$ on all inputs with the controls initialized**, including additional reference systems. It uses at most

$$
 2r(M-1)\ \text{paired trips},\qquad
 M=2^{\lceil\log_2(2\sqrt{2/g})\rceil},\qquad
 r=\lceil\log_2(2/\epsilon)\rceil .
$$

Thus on the typical-gap event of [Decay](Decay.md), taking a valid constant lower bound $g=c/D^2$ with $D=\sqrt{\beta/q}$, the count is $O(D\log(1/\epsilon))$. In particular $\epsilon=q^{-4}$ gives $O(D\log q)$ calls and $O((\log q)^2)$ clean control bits on the three schedules. Constants come from the assumed gap bound. If only its asymptotic order is available, take $M$ the first power of two above $D\log q$. This attains the same eventual accuracy with $O(D(\log q)^2)$ calls without knowing $c$. Neither prescription gives a certified practical starting size.

This construction uses the established phase-detection idea of [Magniez, Nayak, Roland and Santha](https://arxiv.org/abs/quant-ph/0608026). We supply the explicit paired-door reduction, resources and lower-bound model below.

## 2. The two reflections

On controller and pair define

$$
 S|i,j\rangle|\psi\rangle=|j,i\rangle T_{ij}|\psi\rangle,\qquad
 R=2JJ^\dagger-I,\qquad Y=RS .
$$

The swap reverses the trip, so $S$ is a self-adjoint unitary and $J^\dagger S J=W$. The other reflection $R$ needs only the index register. Every application of $Y$ or its inverse costs one paired trip.

For a unit eigenvector $\psi$ of $W$ with eigenvalue $\lambda<1$, put

$$
 a=J\psi,\qquad b=(Sa-\lambda a)/\sqrt{1-\lambda^2}.
$$

These are orthonormal, $J^\dagger b=0$, and their plane is invariant. In this basis $Y$ has diagonal entries $\lambda$ and off-diagonals $\sqrt{1-\lambda^2},-\sqrt{1-\lambda^2}$ in upper and lower position. Its eigenphases are $\pm\arccos\lambda$. Different orthogonal input eigenvectors give orthogonal planes by the compression identity. For $\Omega$, $S J\Omega=J\Omega$, so this line has phase zero. It is the only such line in the reached space $`\mathrm{ran}\,J+S\mathrm{ran}\,J`$. Other zero-phase vectors **can** exist outside that space. Initialization in $\eta$ is essential.

## 3. A finite filter that returns the controller

Prepare $r$ clocks each uniformly in the $M$ times $0,\ldots,M-1$. For each clock apply $Y^k$ controlled by its value $k$. Use binary digits with repeated applications for powers of two, costing $M-1$ calls per clock, with no assumption of a fast power oracle. Let $F$ denote this controlled evolution. On a phase $\phi$ each clock acquires phases $e^{ik\phi}$ with overlap against its initial state

$$
 a_M(\phi)=M^{-1}\sum_{k=0}^{M-1} e^{ik\phi},\qquad
 |a_M(\phi)|\le 1/(M|\sin(\phi/2)|).
$$

On every reached nonzero phase, $|\sin(\phi/2)|=\sqrt{(1-\lambda)/2}\ge\sqrt{g/2}$, so the overlap is at most $1/2$. On phase zero it is exactly one. Reflect all clocks about their **joint** initial vector using the plus sign on that line and the minus sign on its complement. Undo $F$ and the preparations. On each nonzero phase the difference from minus identity on the initialized state is exactly $2|a_M(\phi)|^r$, by projecting onto the initial clock line. On the matched vector the action is exactly plus identity. Orthogonality gives the claimed isometry norm error, which is unchanged by taking a tensor product with identity.

One can instead record whether all clocks are in their initial state after $F$. A matched input always passes and any orthogonal input passes with probability at most $4^{-r}$. A coherent version copies the pass bit then reverses $F$, with error at most $`\sqrt{2}\,2^{-r}`$ from the ideal flag isometry. If the reflection is used $L$ times in a larger ideal protocol returning the controller each time, telescoping on ideal intermediate states costs at most $L\epsilon$ even when the approximate calls leave small controller errors.

**No free input.** Each paired call preserves the matched line and its orthogonal complement. Starting from an input orthogonal to $\Omega$, neither postselection on controller results nor repeated calls can prepare $\Omega$ with positive probability. Starting from the completely mixed pair, postselection to an exact matched outcome has probability at most $1/q^2$ in total, even with adaptive choices on that same input. With no selection, the matched weight cannot increase. The device supplies a comparison operation, with the initial matched state a separate resource.

## 4. What price is necessary?

### A lower bound on each tuple

Take a unit $\psi\perp\Omega$ with $W\psi=(1-\gamma)\psi$. Then

```math
 \sum_{ij}\|(T_{ij}-I)\psi\|^2=50\gamma.
```

In particular every individual paired trip changes $\psi$ by at most $\sqrt{50\gamma}$ and fixes $\Omega$. For $\xi=(\Omega+\psi)/\sqrt2$, compare the true calls with identity calls. Under the latter the system stays $\xi$ at all times because the other gates act only on controls. Replacing one call at a time costs at most $5\sqrt\gamma$ in joint vector norm per call, including a coherent choice of indices. Measurements can be purified on the controller. An ideal reflection sends $\xi$ to a state orthogonal to it. An output within trace distance $\epsilon$ of ideal therefore requires at least $(1-\epsilon)/(5\sqrt\gamma)$ calls by the triangle inequality and contraction of trace distance. This gives $\Omega(D)$ at fixed accuracy on the two-sided gap event. Here and below the lower bounds are for a deterministic channel with bounded call count and no free success-conditioned discard.

### A matching precision bound for a gap-only promise

The dependence on $\log(1/\epsilon)$ also cannot be improved in a single uniform circuit guaranteed on **all** tuples with gap at least $g$ in the following range. This separate minimax claim does not assert hardness at small error on typical equilibrium tuples.

Take even $q=2d$, and let $X_2,Z_2$ be the Pauli flip and sign. Choose

$$
 V_1=e^{i\theta X_2}\otimes I_d,\quad V_2=e^{i\theta Z_2}\otimes I_d,\quad
 V_3=I_2\otimes S_d,\quad V_4=I_2\otimes C_d,\quad V_5=I.
$$

Here $S_d$ shifts the basis cyclically and $C_d$ multiplies index $j$ by $e^{2\pi i j/d}$. For $d\ge2$ the gap satisfies

$$
 \gamma\ge(4/25)\min(\sin^2\theta,\sin^2(\pi/d)).
$$

Indeed the four commutator energies with $V_i$ enter the Dirichlet form with coefficient $1/25$. In the orthogonal basis of Pauli matrices tensored with $S_d^a C_d^b$, their sum is diagonal. A nonscalar Pauli factor contributes at least $4\sin^2\theta$ from the first pair of terms and a nonscalar shift-clock factor at least $4\sin^2(\pi/d)$ from the second. For $d=1$ retain only the first term. Let $\delta=\arcsin(5\sqrt g/2)\le\pi/4$, with $\delta\le\pi/d$ if $d\ge2$. The gap promise holds for both signs of $\theta$ throughout $\delta\le|\theta|\le\pi/2$.

Now take $\psi$ the normalized vectorization of $X_2\otimes I_d$ and $\xi=(\Omega+\psi)/\sqrt2$. At $\theta=0$ all calls leave this state exactly fixed. At each promised angle the reflection must map it to its orthogonal complement to accuracy $\epsilon$. Let $p(\theta)$ be the probability of projecting the circuit's final pair onto $\xi$, a mathematical test of accuracy requiring no such extra gate from the circuit. Thus $p(0)=1$ while $p(\theta)\le\epsilon$ on the promise. Every entry of a paired call has trigonometric degree at most four, since it contains two doors and their conjugates. A uniform $K$-call circuit with gates independent of $\theta$ gives a trigonometric polynomial $p$ of degree at most $8K$, also with adaptive branches controlled by stored outcomes.

The even part is a real polynomial $P(\cos\theta)$ of degree at most $8K$. It is at most $\epsilon$ in absolute value for $0\le x\le\cos\delta$ and equals one at $x=1$. Rescaling the interval to $[-1,1]$ gives

```math
 1\le \epsilon\,T_{8K}(2/\cos\delta-1)
 \le \epsilon\,\exp(8K\,\mathrm{arcosh}(2/\cos\delta-1)),
```

where $T_j$ is the Chebyshev polynomial. For the first inequality, any polynomial bounded by one on $[-1,1]$ and larger in absolute value than $T_j$ at an exterior positive point could be scaled down to agree there. Subtract it from $T_j$. The alternating extrema give $j$ distinct interior roots besides that exterior root, which is impossible. A zero-query circuit already fails for $\epsilon<1$. Since $\mathrm{arcosh}(2/\cos\delta-1)=O(\delta)$, this proves $K=\Omega(g^{-1/2}\log(1/\epsilon))$. For $g$ of order $1/D^2$ on the schedules here the condition on $d$ holds eventually. The universal upper and lower orders agree.

## 5. Finite checks

The [program](mirror.py) constructs the full swap-controlled lift and its reflection, including unreachable extra zero phases. It checks the uniform compression of the first ten powers against the Chebyshev recursion. It then explicitly sums all clock branches in sixteen small cases and compares the operator error to the phase formula. The lower-bound test uses forty-five two-factor tuples including zero-angle controls. The [transcript](mirror.txt) also reports predicted ideal filter errors for four finite tuples. It is a matrix calculation without laboratory data or sampling of the growing equilibrium.
