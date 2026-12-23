# A finite clock that keeps an answer available for a chosen interval

**R46 · Closed dynamics · Written proof and independent checks**  
[Dimension bound](Dimension.md) · [Checks](check.py) · [Transcript](results.txt)

Give a finite reversible circuit a blank work register and a clock at its first site. A single time-independent Hamiltonian can make the completed circuit's output available at **every** time in a chosen interval. The time of reading can be adversarial within that interval. The clock can eventually reverse the calculation, so this is a finite retention guarantee.

Let $N\ge1$ be the number of unitary gates, $0<\epsilon<1$ the allowed clock failure probability, $W>0$ the desired duration and $\Omega>0$ the allowed half-width of the energy spectrum. We use $\hbar=1$ and $e^{-itH}$. In the R44 convention $e^{2\pi i tH_{44}}$, take $H=-2\pi H_{44}$.

**Main construction.** It suffices to start reading at time

$$
a=\frac{N\log 16+\log(1/\epsilon)}{\Omega}.
$$

Choose the smallest positive multiple $M$ of $2N$ strictly greater than $\Omega(2a+W)/\pi$. A chain of $M+1$ sites works for every $t\in[a,a+W]$. The latency $a$ is independent of how long the record is needed. On the clock the sites are nearest neighbors. Each moving link also acts on the work qubits of its assigned gate. General spatial locality of that hardware is an additional question.

The dimension can be much smaller for long storage. A [second construction](Dimension.md) gives logarithmic dimension in $W$ at fixed $N,\epsilon,\Omega$ with a slightly increased launch time. Recurrence requires at least logarithmic growth for that scaling. Neither construction makes a uniform random wait, a reservoir, a repeated external intervention or a measurement of the clock part of the calculation.

**Two concrete checks, with $\Omega=1$.** The 64-link binomial clock finishes a 12-gate circuit with worst unfinished probability $5.030\times10^{-8}$ or less throughout $[16\pi,48\pi]$. The 48-link Chebyshev clock in Section 4 gives a bound below $2.870\times10^{-8}$ for a three-gate circuit throughout $[48\theta_0,48(\pi-\theta_0)]$ with $\theta_0=\arccos(15/17)$. Those bounds follow from binomial sums and rational Chebyshev coefficients, respectively. They concern the model and do not include hardware error.

## 1. Readout criterion and gate implementation

Start with any real symmetric tridiagonal clock Hamiltonian $K$ on sites $0,\ldots,M$. Let its diagonal entries be $d_j$ and forward hopping strengths be $J_j$. Specify unitaries $U_1,\ldots,U_N$ on a finite work space and set $U_j=I$ for $j>N$. Write $V_0=I$, $V_j=U_j V_{j-1}$ and $B=\sum_j |j\rangle\langle j|\otimes V_j$. Use

$$
H=B(K\otimes I)B^\dagger
=\sum_j d_j |j\rangle\langle j|\otimes I
+\sum_{j=0}^{M-1}J_j
\left(|j+1\rangle\langle j|\otimes U_{j+1}+
|j\rangle\langle j+1|\otimes U_{j+1}^\dagger\right).
$$

The spectrum has exactly the clock's width. The initial pure state $|0\rangle|\psi\rangle$ evolves to $\sum_j c_j(t)|j\rangle V_j|\psi\rangle$, where $c_j(t)=\langle j|e^{-itK}|0\rangle$. The input can include a reference on which all gates act trivially. After tracing out the clock, the work channel is a mixture of prefix circuits. Define

```math
q_N(t)=\sum_{j<N}|c_j(t)|^2.
```

The trace distance from the completed output, even for a reference-entangled input, is at most $q_N(t)$ by convexity. Equivalently, half the diamond distance of the two channels is at most that value. Any final readout has total variation error at most $q_N$. A circuit with intrinsic decision error $\eta$ has error at most $\eta+(1-\eta)q_N$. An explicit completion bit flipped by the last gate, initially zero, has probability **exactly** $q_N$ of still being zero. Count that gate if needed. A computation needing irreversible steps must supply a reversible implementation with records of those steps. Its memory and gate costs are part of the input specification.

The probability bound refers to one observation at any allowed time. Repeated disturbing measurements need a separate analysis.

## 2. Simple clock with a binomial law

Take $d_j=0$ and

$$
J_j=\frac{\Omega}{M}\sqrt{(j+1)(M-j)}.
$$

The path is $(\Omega/M)\sum_{i=1}^M X_i$ in the symmetric subspace of $M$ qubits grouped by number of ones. Counting single-bit flips between adjacent normalized classes gives these entries. Thus $`\|K\|=\Omega`$, the initial energy mean is zero and the standard deviation is $\Omega/\sqrt M$. Starting at zero the independent rotations give the exact site probability

$$
|c_j(t)|^2={M\choose j} p(t)^j(1-p(t))^{M-j},
\qquad p(t)=\sin^2(\Omega t/M).
$$

Write $`F(p)=\Pr(\mathrm{Bin}(M,p)<N)`$. The unique $p_\epsilon\in(0,1)$ with $F(p_\epsilon)=\epsilon$ exists because $F$ decreases strictly. In the first cycle the exact set of times with $q_N(t)\le\epsilon$ is

$$
\left[\frac M\Omega\arcsin\sqrt{p_\epsilon},
\frac M\Omega(\pi-\arcsin\sqrt{p_\epsilon})\right].
$$

In particular, at all times in $[a_0,3a_0]$ with $a_0=\pi M/(4\Omega)$, $p(t)\ge1/2$. Put $\rho=(N-1)/M<1/2$. For a binomial count $X$ with success probability $1/2$, applying Markov's inequality to $e^{-sX}$ and minimizing $e^{sM\rho}[(1+e^{-s})/2]^M$ over $s\ge0$ yields

```math
q_N(t)\le\exp[-M D(\rho\,\|\,1/2)],\qquad
D(x\,\|\,1/2)=x\log(2x)+(1-x)\log(2(1-x)).
```

Use the limiting expression at $x=0$. The second derivative of $D$ is at least four, so $`D(x\,\|\,1/2)\ge2(x-1/2)^2`$. Any integer $`M\ge\max\{4N,8\log(1/\epsilon)\}`$ suffices on this interval. Longer idle tails in this particular family can cost extra launch time. The next construction removes that dependence.

## 3. Suppress returns to a single launch state

Fix a positive integer $m$, a parameter $0<\theta_0<\pi/2$ and $\alpha=\sec\theta_0$. Put $`h=\mathrm{arcosh}\,\alpha`$. Let $T_m$ denote the Chebyshev polynomial satisfying $T_m(\cos x)=\cos(mx)$. Consider the trigonometric polynomial

$$
f(\theta)=\frac{T_m(\alpha\cos\theta)}{T_m(\alpha)}.
$$

It is a characteristic function on the integer frequencies $-m,-m+2,\ldots,m$. For a direct proof take $\beta=\sqrt{\alpha^2-1}$ and

```math
C(\theta)=\begin{pmatrix}
\alpha e^{i\theta}&\beta e^{i\theta}\\
\beta e^{-i\theta}&\alpha e^{-i\theta}
\end{pmatrix}.
```

The determinant is one and the trace is $2\alpha\cos\theta$. The two-term recurrence from the characteristic polynomial gives $\mathrm{tr}(C^m)=2T_m(\alpha\cos\theta)$. Each coefficient in the trace expansion is nonnegative. Every frequency of the indicated parity occurs since a closed sequence of $m$ signs can have any specified number of positive signs, including either constant sequence. Normalizing at zero gives positive probabilities. These probabilities are symmetric. They can be realized by a diagonal Hamiltonian with a launch vector whose components are their square roots. In the interval $\theta_0\le\theta\le\pi-\theta_0$,

$$
|f(\theta)|^2\le\mathrm{sech}^2(mh)
\le4e^{-2m\theta_0},
$$

since $|\alpha\cos\theta|\le1$ and $`d(\mathrm{arcosh}\,\sec\theta)/d\theta=\sec\theta\ge1`$.

This is the classical [Dolph–Chebyshev construction](https://doi.org/10.1109/JRPROC.1946.225956). For clarity, the one-link minimax property on this specified lattice follows by taking the real part of any normalized characteristic function after removing its common phase. It is a real polynomial $P(\cos\theta)$ of degree at most $m$ with $P(1)=1$. If its maximum absolute value on $[-1/\alpha,1/\alpha]$ were less than $1/T_m(\alpha)$, then $T_m(\alpha x)/T_m(\alpha)-P(x)$ would alternate signs at the $m+1$ scaled extrema. It would have $m$ distinct internal zeros and one at $1$, impossible for its degree. The displayed characteristic function attains the bound. This minimax statement does not concern arbitrary spectra or multigate programs.

## 4. Protection of all unfinished prefixes

Set $k=2N$, $M=km$, $\theta=\Omega t/M$, $\theta_0=\Omega a/M$. The stated choice of $M$ gives $0<\theta_0<\pi/2$ and maps $[a,a+W]$ into $[\theta_0,\pi-\theta_0]$.

Use $k$ copies of the single-factor spectral distribution from Section 3. For this derivation, let $A$ be the sum of their independent Hamiltonians with levels scaled by $\Omega/M$, launched in the product state $\Phi$. Its distribution on the launch state is the $k$-fold convolution of the weights. It has exactly $M+1$ distinct levels from $-\Omega$ to $\Omega$ separated by $2\Omega/M$. Each factor has energy half-width $\Omega/k$. This product is a way to compute the couplings. We now reduce it to a single path.

Apply Gram–Schmidt to $\Phi,A\Phi,\ldots,A^M\Phi$ in degree order. The vectors are independent by positivity of all $M+1$ weights and the polynomial root count. In this basis the matrix is tridiagonal. Multiplication by $A$ raises degree by at most one and Hermiticity gives the other zero entries. Choosing positive leading coefficients makes each forward entry positive. The span is invariant since the spectral polynomial of degree $M+1$ annihilates the launch state. This supplies the path $K$ used in Section 1. Equivalently, orthonormalize monomials in the scalar convolution measure and take the matrix of multiplication by energy. Reflection symmetry gives zero diagonal. The energy standard deviation follows by differentiating $f(\Omega t/M)^k$ twice at zero,

$$
(\Delta E)^2=\frac{\Omega^2}{M\sin\theta_0}\tanh(mh).
$$

At fixed $a,k,\Omega$ this tends to $(\Omega/a)\tanh(\Omega a/k)$ as $M$ grows.

**Why the result controls an entire computation.** Resolve each factor into its initial ray and its orthogonal complement. A monomial $A^r$ acting on $\Phi$ touches at most $r$ factors in each term of its expansion. The first $N$ path sites therefore lie in the subspace where at most $N-1$ factors have left their launch rays. The projection onto these sites is bounded above by the projection onto that larger subspace. Use the freely evolving product state before applying the gate conjugation, which preserves every site probability. Each factor independently remains in its initial ray with probability $|f(\theta)|^2$. If fewer than $N$ have left, at least $N+1$ remain, and in particular some set of $N$ remain. A union bound gives

```math
q_N(t)\le {2N\choose N}\,|f(\theta)|^{2N}
\le 4^N\bigl(4e^{-2m\theta_0}\bigr)^N
=16^N e^{-\Omega a}\le\epsilon .
```

The path uses its first $N$ links for the gates and the remainder for identity operations. The full tensor product used in the proof need never be built. At $\pi M/\Omega$ all phases realign and the calculation is undone. The upper bound controls every time of the promised interval before that return.

For the three-gate example, $k=6$, $m=8$ and $\alpha=17/15$. Since $\alpha+\sqrt{\alpha^2-1}=5/3$, one has $T_8(\alpha)=((5/3)^8+(3/5)^8)/2$. The exact upper bound used above is $20/T_8(\alpha)^6$. The [calculation](check.py) also diagonalizes a full 196-dimensional Hamiltonian, independent of the product-state argument, and compares the reduced work state with a completed entangling circuit.

## 5. Lower bounds on launch time

These bounds concern a real change from a blank state. A circuit whose answer is already present at launch need not wait for that answer. Require a fixed success effect $0\le P\le I$ with zero probability on the initial state and probability at least $1-\epsilon$ at every $t\in[a,b]$, $b=a+W$. The completion bit or the projection onto sites $N$ and above meets that definition. Purify the input if necessary. Let $A(t)=\langle\phi|e^{-itH}|\phi\rangle$ be the survival amplitude. Since $P|\phi\rangle=0$, one has $|A(t)|^2\le\epsilon$ on the interval.

### Spectral width, mean excitation and precision

With $\bar E$ the initial energy mean and $E_{\min},E_{\max}$ the extreme occupied energies, put $`E_*=\min(\bar E-E_{\min},E_{\max}-\bar E)`$. The survival inequality below is a finite-dimensional form of the analytic argument in [Boixo, Knill and Somma](https://arxiv.org/abs/0903.1652) and [Chen and Wong](https://arxiv.org/abs/2612.33926).

```math
\log(1/\epsilon)\left(\frac1a-\frac1b\right)
\le\int_0^\infty \frac{-\log|A(t)|^2}{t^2}\,dt
\le\pi E_*\le\pi\Omega .
```

For the proof let $x_j$ be the energies measured from either end of their occupied range toward the interior, choosing the end giving mean $`E_*`$. With the spectral weights $p_j$, set $G(z)=\sum_j p_j e^{ix_jz}$. It has modulus at most one in the upper half-plane and $|G(t)|=|A(t)|$ on the real axis. For $y>0$, Jensen's inequality gives $`G(iy)\ge e^{-E_* y}`$. Subharmonicity of $\log|G|$ gives

```math
\int_{\mathbb R}\frac{-\log |G(t)|}{t^2+y^2}\,dt
\le-\frac{\pi}{y}\log G(iy)\le\pi E_* .
```

Indeed compose $G$ with the map $w\mapsto iy(1+w)/(1-w)$ from the unit disk. The mean of minus the log modulus on a circle of radius less than one is at most its value at the center. Pass to the boundary by Fatou's lemma for nonnegative functions. Uniform angle there pushes forward to $`y\,dt/(\pi(t^2+y^2))`$. This also handles isolated real zeros. Now take $y\downarrow0$ by monotone convergence and use the even modulus. Restriction to $[a,b]$ proves the first inequality.

In particular if $b\ge3a$, the latency is at least $2\log(1/\epsilon)/(3\pi\Omega)$. Exact blank-to-success transfer throughout any nonzero interval is impossible. Separately the standard deviation obeys $`\Delta E\,a\ge\arccos\sqrt{\epsilon}`$. To see this, subtract the mean energy from the Hamiltonian. The derivative of the moving unit vector is orthogonal to it and has norm $\Delta E$. The derivative of $|A|$ has absolute value at most $\Delta E\sqrt{1-|A|^2}$ by orthogonal projection. Integrate, using continuity at zeros and unit modulus.

### Number of links

For any clock block Hamiltonian with only same-site and nearest-neighbor terms, write $X=\sum_j j|j\rangle\langle j|\otimes I$. If the half-width of its full spectrum is at most $\Omega$, center $H$ to norm at most $\Omega$. With $\Pi=(-1)^X$, the off-diagonal part $(H-\Pi H\Pi)/2$ has norm at most $\Omega$. Conjugation by the site phases $(-i)^j$ transforms this part into $i[H,X]$. Therefore $|d\langle X\rangle/dt|\le\Omega$. A run starting at zero with probability $1-\epsilon$ or more at sites at least $N$ by time $a$ needs

$$
a\ge N(1-\epsilon)/\Omega.
$$

Combining the two lower bounds gives the order $(N+\log(1/\epsilon))/\Omega$ for $b\ge3a$ and $\epsilon\le1/2$ in this class. The clock distance assumption matters. A gate for the entire unitary on one link can circumvent any nominal circuit-depth bound.

A refinement uses the actual norms $J_j>0$ of the forward link blocks. Replace the position at site $s$ by $\sum_{j<\min(s,N)} 1/J_j$. Each commutator link has norm one up to the first $N$ links, then zero. Bounding the quadratic form by the scalar path acting on the norms of the components gives commutator norm at most $2\cos(\pi/(N+2))$, the largest adjacency eigenvalue of the path of $N+1$ sites. Hence

$$
a\ge\frac{1-\epsilon}{2\cos(\pi/(N+2))}
\sum_{j=0}^{N-1}\frac1{J_j}.
$$

For the binomial clock and $N/M\to r\in(0,1)$ the sum divided by $M/\Omega$ tends to $\int_0^r dx/\sqrt{x(1-x)}=2\arcsin\sqrt r$. If $\epsilon\to0$ with $\log(1/\epsilon)=o(M)$, the exact launch time in Section 2 divided by $M/\Omega$ tends to $\arcsin\sqrt r$. Indeed fixed binomial probabilities above $r$ make failure exponentially small and those below $r$ make it tend to one. This verifies sharp leading order for that grid.

## 6. Robustness and costs

Let $b=a+W$. These statements distinguish three kinds of imperfect implementation.

* **Gate calibration.** If each of the first $N$ link unitaries is replaced by another unitary with norm error $\delta_j$, the clock probabilities are unchanged. Telescoping the prefixes bounds the additional trace distance by $\sum_{j=1}^N\delta_j$, independent of $W$. This uses exact identity links after completion.
* **Static Hamiltonian errors.** A residual Hermitian perturbation of operator norm at most $\nu$ changes the state-vector norm difference by at most $t\nu$ by integrating the two unitary evolutions. The trace-distance guarantee becomes $\epsilon+\sum_j\delta_j+b\nu$, plus initial trace-distance error. For a fixed projector onto wrong answers with ideal failure at most $\epsilon$, the stronger probability bound is $(\sqrt\epsilon+b\nu)^2$ in the absence of other errors. A clock-only diagonal error of size $\delta_d$ and nearest-link errors of block norm at most $\delta_J$ give $\nu\le\delta_d+2\delta_J$. All probability bounds may be capped at one.
* **Uniform rate error.** Multiplying the entire Hamiltonian by $1+\gamma$ with $|\gamma|\le u<1$ simply moves the guaranteed interval to the common subinterval $[a/(1-u),b/(1+u)]$, provided it is nonempty.

The inverse dependence of general calibration tolerance on retention time has a simple obstruction. Take the one-gate program $X$ writing a blank bit to one. The static perturbation $\nu I_{\rm clock}\otimes X$ commutes with every term of the ideal Hamiltonian. At $b$ the probability of a wrong bit is $\sin^2(\nu b)+q_1(b)\cos(2\nu b)$. For $\nu b\le\pi/4$ it is at least $\sin^2(\nu b)$. To guarantee error at most $\epsilon<1/2$ for every perturbation in a norm ball and every program, the allowed norm must therefore be at most $\arcsin\sqrt{\epsilon}/b$. This is a worst-case statement. In particular a larger clock is not a substitute for controlling a coherent drift on the stored bit.

A finite memory is still needed for the circuit and its reversible workspace. The path can be encoded with a single excitation on a line of $M+1$ sites, or abstractly in $\lceil\log_2(M+1)\rceil$ qubits with more complicated couplings. The width bounds here concern the clock space or its invariant single-excitation sector. Preparation of that sector, physical realization of the link unitaries, choosing the desired interval and accurate control of static coefficients remain inputs. Neither the waiting time nor a permanent thermodynamic record is derived from finite unitary dynamics.

## 7. Relation to earlier work

The [earlier collision clock](../Earlier/Inside-Collisions-Clock.md) already implemented reversible prefixes with a square-root path and computed the exact transfer time. The [R44 window result](../Earlier/Inside-Flags-Windows-README.md) controlled the mean error under a uniform time law for a specific hidden-interaction test. The present result accepts a given reversible program, which is a separate assumption. It bounds the error at each time in a finite interval. It does not grant access to unknown hidden operators or implement an arbitrary externally controlled probe sequence without a physical program.

The [engineered spin chain](https://arxiv.org/abs/quant-ph/0309131), [Hamiltonian clock and idling methods](https://arxiv.org/abs/1712.07395), [Dolph–Chebyshev filter](https://doi.org/10.1109/JRPROC.1946.225956) and [energy bound for phase suppression](https://arxiv.org/abs/0903.1652) have prior literature. Particularly close is [Chen and Wong, 21 December 2026](https://arxiv.org/abs/2612.33926), on suppressing returns to an initially occupied quantum state, including a Chebyshev example on an energy grid. The step needed here is to control all $N$ unfinished prefix sites. Sections 3 and 4 use a product distribution and its orthogonal-polynomial path, and the [dimension argument](Dimension.md) compresses that path while retaining the same projection bound. No priority claim follows from this targeted search.

## 8. Checks

Run `python -B check.py` with NumPy and assertions enabled. The [script](check.py) checks rational coefficient identities, explicit clock and circuit Hamiltonians, the interval and speed estimates, a commuting drift, and a fixed dimension-reduced example. The printed floating-point examples are cross-checks of the written proof. They do not certify a physical clock or formalize the argument in Lean.
