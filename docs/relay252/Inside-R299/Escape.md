[Reading edition](../README.md) · [R299 overview](../R299.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R299/Escape.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html)

# How many empty modes does decay need?

Daniel John Murray · Bounded Observer · R299 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R299/escape.py) · [Results](../../../papers/relay-2026-12-28/Inside-R299/escape.txt)

Prepare a two-level system once. Wait a chosen number of ticks and measure only at the end. How many initially empty modes does a closed device need to reproduce powers of an amplitude-damping channel through tick $N$?

- **Read the full channel.** Any nontrivial loss costs exactly $N$ empty modes. In suitable coordinates the emitted wave moves to an orthogonal mode each tick.
- **Read only survival.** For each fixed $N$, sufficiently weak positive loss costs exactly $\lceil N/2\rceil$ empty modes. For one-step survival at most $1/9$ the full $N$ are necessary.
- **Allow errors.** We give the least uniform discrepancy if one of the $N$ modes is missing, for amplitudes and for populations. At four ticks and survival $9/16$, two modes reproduce the populations exactly. Even three modes must miss a complex amplitude by more than $0.043$.

## 1. What is counted

Assume a unique joint vacuum, initially empty environment, conserved excitation number and a fixed autonomous unitary per tick. There is one excited system direction $e$ with environment vacuum. Count all $d-1$ directions for the excitation outside the system, including returning radiation. No neutral workspace, changing settings, intermediate measurement or reset is available. Different delays use fresh trials.

Remove the vacuum phase. On the one-excitation space write the step as $U$ and $a_j=\langle e,U^j e\rangle$. The channel multiplies excited-to-ground coherence by $a_j$ and excited population by $p_j=|a_j|^2$, transferring the lost population to the ground state. This follows by tracing out the component orthogonal to $e$. See [Lonigro and Chruściński, equations 4–7](https://arxiv.org/pdf/2201.12326#page=2) for the corresponding vacuum field model.

The target has $a_j=\alpha^j$ for $1\le j\le N$, with $r=|\alpha|<1$ and $\rho=r^2$. Divide out the known linear phase to take $\alpha=r$. The population target alone is $p_j=\rho^j$. For $r=1$ neither test needs an empty mode.

Every finite step below admits a number-conserving static Hamiltonian. Take a Hermitian logarithm on the one-excitation space. Starting with $e$, orthogonalize its successive powers on $e$. Hermiticity makes the generator tridiagonal in that basis. Omit unreachable directions. This gives a path with onsite energies and nearest-neighbor exchange, realizable with two-level sites. A common integer multiple of $2\pi$ per excitation in tick units can raise all onsite energies without changing a sampled value. No width, physical layout or specified coupling is assumed.

## 2. Exact reconstruction and the outgoing wave

Write $a_0=1$ and $a_{-j}=\overline{a_j}$. The orbit through tick $N$ has Gram matrix

```math
 G(a)_{ij}=a_{j-i},\qquad 0\le i,j\le N.
```

Conversely any such positive semidefinite matrix is realizable in its rank. Factor it into Gram vectors $v_j$. Their shift $v_j\mapsto v_{j+1}$ for $`j<N`$ preserves inner products, so is well defined on their span and extends to a unitary with $e=v_0$. Thus the **exact population cost at any rate** is the minimum rank of $G(a)\succeq0$ subject to $|a_j|^2=\rho^j$, minus one. This is a finite polynomial feasibility test in real and imaginary parts, using principal minors for positivity and vanishing minors for a rank cap. It need not be efficient.

For the full channel the matrix is $T_r=(r^{|i-j|})$. Let $b=(Ue-re)/\sqrt{1-r^2}$. Substitution gives the orthonormal list

$$
 e,\ b,\ Ub,\ \ldots,\ U^{N-1}b.
$$

This is the scalar case of the classical finite unitary dilation result in [Levy and Shalit, Proposition 2.1 and Corollary 2.2](https://arxiv.org/pdf/1012.4514#page=4). Conversely name the $N$ empty modes $b_0,\ldots,b_{N-1}$. Put $s=\sqrt{1-r^2}$ and take

```math
 Ue=re+s b_0,\quad Ub_i=b_{i+1}\ (i<N-1),\quad
 Ub_{N-1}=e^{i\phi}(s e-r b_0).
```

This is unitary. For $j\le N$ the wave outside is $s\sum_{k=0}^{j-1}r^{j-1-k}b_k$. At minimum size the last column is forced up to phase, so **every** minimum device has $|a_{N+1}-r^{N+1}|=1-r^2$. Orthogonality distinguishes emission ages at a fixed final time. It does not identify their physical locations.

R243 priced ordered excursions. R250 monitored the departing wave. R273 reconstructed a real echo. Here only the passive final channel or one population is read. Equality at sampled times does not establish Markov behavior under interventions or exponential decay at every real time. A finite generator starts with quadratic population loss.

## 3. What remains when phase is lost

Diagonalize the step on the occupied directions. For at most $d$ phases with nonnegative weights summing to one,

$$
 a_j=\sum_h w_h e^{ij\theta_h},\qquad
 p_j=\sum_{h,l}w_hw_l e^{ij(\theta_h-\theta_l)}.
$$

Hence $G(p)$ has rank at most $1+d(d-1)$. The zero frequency alone contributes at least $\sum_h w_h^2\ge1/d$, so $`G(p)\succeq{\bf1}{\bf1}^*/d`$. For exact populations $G(p)=T_\rho$ has full rank. Consequently

```math
 d(d-1)\ge N,\qquad d\ge {\bf1}^*T_\rho^{-1}{\bf1}
 =1+N\frac{1-\rho}{1+\rho}=:L.
```

For the second expression multiply $T_\rho$ by the vector with endpoints $1/(1+\rho)$ and interior entries $(1-\rho)/(1+\rho)$. The result is $\mathbf1$. Normalize this vector to sum one. Its quadratic form changes by at most $\epsilon$ if every population changes by at most $\epsilon$, so $1/d\le 1/L+\epsilon$. At fixed positive loss the exact cost still grows at least linearly.

**Weak-loss theorem.** Fix $N\ge1$ and $k=\lceil N/2\rceil$. For every sufficiently small $\delta=1-\rho>0$ the population minimum is $k$ empty modes.

For sufficiency fit even the first $2k$ values. Choose a dominant phase zero of weight $1-\delta\sum_h u_h$ and $k$ satellite phases $\theta_h$ of weights $\delta u_h$. Divide the loss at lag $j$ by $\delta$. The equations extend smoothly to $\delta=0$, where they read

$$
 2\sum_{h=1}^k u_h(1-\cos j\theta_h)=j,\qquad 1\le j\le2k.
$$

Put $x_h=\cos\theta_h$, $v_h=2u_h(1-x_h)$. The functions

$$
 F_j(\cos\theta)=\frac{1-\cos(j\theta)}{1-\cos\theta}
 =j+2\sum_{l=1}^{j-1}(j-l)\cos(l\theta)
$$

form a polynomial basis through degree $2k-1$. Their means for uniform angle on $[0,\pi]$ are $j$. The angles $(2h-1)\pi/(2k)$ and weights $v_h=1/k$ integrate this basis exactly, by summing cosines. The Jacobian in nodes and weights is invertible. A linear relation among its rows would give a polynomial of degree at most $2k-1$ vanishing with its derivative at all $k$ nodes. The implicit function theorem therefore gives exact solutions at small positive $\delta$, retaining positive weights and interior nodes. Use the square roots of the weights as the coordinates of $e$ in the spectral basis.

For necessity suppose $d\le k$ works along some $\delta\downarrow0$, even with maximum errors $o(\delta)$. Rotate a heaviest phase to zero. Write $x_{hl}=\cos(\theta_h-\theta_l)$ and put mass $w_hw_l(1-x_{hl})/\delta$ at each $x_{hl}$. The total tends to one. Pass to a subsequence on which the weights, phases and these finitely many masses converge. The integrals of $F_j$ tend to $j$ through $N$, so the limiting measure agrees with uniform-angle cosine moments through degree $N-1$. It needs at least $k$ atoms. Otherwise the squared product of linear factors at its atoms has degree at most $2k-2\le N-1$ and vanishing discrete integral despite a positive continuous one.

Every phase with nonzero limiting angle modulo $2\pi$ has weight $O(\delta)$ by its contribution against the heaviest phase. Pairs of two such phases vanish after division by $\delta$. Pairs with one phase tending to zero give at most one node per nonzero limiting phase index. Pairs within the zero-angle group add at most one node at $1$, and only if at least two indices tend to zero. This gives at most $d-1$ atoms, a contradiction. The argument gives no uniform weak-loss interval for increasing $N$.

## 4. Sharp population test for one missing mode

With at most $N-1$ empty modes, $G(a)$ must be singular. Define the real symmetric matrix $M(\epsilon)$ with diagonal zero and off-diagonal entries $\sqrt{\rho^{|i-j|}+\epsilon}$. The **least maximum absolute population error** is the first $\epsilon\ge0$ for which

$$
 \lambda_{\max}(M(\epsilon))\ge1.
$$

Below this level every admissible Gram matrix is positive definite by bounding its off-diagonal quadratic form using componentwise absolute values. At equality $I-M$ itself is a singular positive Gram matrix. If the threshold is already exceeded at zero, rotate all positive-lag phases continuously from zero to $\pi$, taking conjugates at negative lags. The smallest eigenvalue starts positive and ends negative. At its first zero the exact populations are realized with a mode saved.

At $r\le1/3$ the finite row sums at zero are strictly below one. For $r>1/3$ the constant-vector Rayleigh quotient tends to $2r/(1-r)>1$, so at least one mode can eventually be saved. For fixed $r<1/3$, the threshold $\epsilon_P$ satisfies

$$
 N\sqrt{\epsilon_P}\longrightarrow 1-\frac{2r}{1-r}.
$$

The row sums are at most $N\sqrt\epsilon+2r/(1-r)$. For $\sqrt\epsilon=C/N$ the constant-vector quotient tends to $C+2r/(1-r)$ by subtracting the constant tail and bounding the remaining lag terms by $r^j$.

**At the boundary $r=1/3$ the error drops to order $N^{-6}$.** For a vector extended by zero outside the sampled interval,

```math
 x^*(I-M(0))x=\sum_{j\ge1}r^j\sum_{i\in\mathbb Z}|x_{i+j}-x_i|^2 .
```

This lies between $r$ and $\sum j^2r^j$ times the nearest-neighbor difference sum by telescoping. The latter sum on unit vectors has minimum $4\sin^2(\pi/(2N+4))$, by the discrete sine basis. Thus the smallest eigenvalue is of order $N^{-2}$. The perturbation norm is at most $N\sqrt\epsilon$, proving the lower bound. Conversely test the positive normalized first sine vector. Between indices in $[N/5,2N/5]$ and $[3N/5,4N/5]$, each component is bounded below by a constant times $N^{-1/2}$. For $\sqrt\epsilon=C/N^3$, each corresponding matrix entry increases by at least $\sqrt\epsilon/2$ for all large $N$ since the original entries are exponentially small. The Rayleigh gain is at least a constant times $C/N^2$, sufficient for large fixed $C$.

## 5. Sharp amplitude test for one missing mode

Measure error by $\max_{1\le j\le N}|a_j-r^j|$. These amplitudes determine the whole channel here. This metric is not a channel norm. Let $s_i=(-1)^i$ for $0\le i\le N$. The least error is the unique positive solution $h$ of

```math
 h\,s^*(T_r+hI)^{-1}s=1.
```

The left side increases strictly from zero to $N+1$. At equality $`T_r+hI-hss^*`$ is positive semidefinite and singular, with exactly this uniform lag error. For necessity we must exclude a better complex phase pattern.

For $N=1$ the answer is $1-r$. For $N\ge2$ test the displayed singular family on $(1,-2,1,0,\ldots)$ to see that $h\le (1-r)(3-r)/5$. Write $B=T_r+hI$. We show that over all vectors $u$ with unit-modulus entries, $`u^*B^{-1}u`$ is maximal at $s$. Since $B^{-1}=(I-A)/h$ with $A=(I+hT_r^{-1})^{-1}$, minimize $`u^*Au`$.

Direct multiplication gives $T_r^{-1}$ tridiagonal with entries $1,1+r^2,\ldots,1+r^2,1$ on the diagonal and $-r$ next to it, all divided by $1-r^2$. For $r=0$ the assertion is immediate. Otherwise $A$ has positive entries by the convergent nonnegative geometric series after factoring out the diagonal of its strictly diagonally dominant inverse. In each column the entries decrease away from its diagonal by a factor at most

$$
 \beta=\frac{rh}{1-r^2+h}\le\frac16.
$$

Indeed, with $\mu=h/(1-r^2)$ the outermost ratio is $\beta$. Moving inward up to the diagonal, the next ratio is $`\mu r/[1+\mu(1+r^2)-\mu r\,(\text{previous ratio})]\le\beta`$ since $\beta\le r$. By symmetry $A_{ij}\le\beta^{j-i-1}A_{l,l+1}$ for $`i\le l<j`$.

Write $u_i=s_i z_i$. The difference $`u^*Au-s^*As`$ is

```math
 \sum_{i<j}(-1)^{j-i+1}A_{ij}|z_i-z_j|^2 .
```

Keep the positive nearest-neighbor terms. For each even distance $b$ bound the squared difference by $b$ times the sum of neighboring squared differences. Each edge occurs in at most $b$ such intervals. The negative terms therefore consume at most the fraction $`\sum_{b\ {\rm even},\, b\ge2} b^2\beta^{b-1}=4\beta(1+\beta^2)/(1-\beta^2)^3<1`$ of the retained sum. This proves the maximization.

For any vector $x$ choose $u$ aligned with its phases. Cauchy–Schwarz gives $`h\|x\|_1^2=h|u^*x|^2\le x^*Bx`$. A perturbation of the off-diagonal entries by less than $h$ therefore leaves $T_r$ positive definite, since it subtracts at most the error times $`\|x\|_1^2-\|x\|_2^2`$. Vectors supported on just one coordinate keep their unit diagonal. This proves sharpness without assuming real amplitudes.

For fixed $r$ we have $Nh\to (1-r)/(1+r)$. The maximum absolute row sum of $T_r^{-1}$ bounds the smallest eigenvalue of $T_r$ from below by this constant. A lag error $h$ perturbs operator norm by at most $Nh$. In the other direction using $s$ itself in the singular family gives $`Nh\le s^*T_rs/(N+1)`$, which tends to the same constant by the alternating geometric sum.

## 6. A finite separation and a prospective test

For $N=4$, $r=3/4$, use three spectral points $1,z(u),z(v)$ with $z(u)=(1+iu)/(1-iu)$ and weights $w,t,1-w-t$. Let $F$ be the four survival probabilities minus the targets. The [rational certificate](../../../papers/relay-2026-12-28/Inside-R299/escape.py) locates a zero within $10^{-8}$ in maximum norm of

$$
 (w,t,u,v)=(0.53344679256469,0.35182527705761,-0.45479632776363,1.31669651151050).
$$

It checks a rational matrix $C$ with $`\|C\|_\infty<11`$, $`\|I-CF'\|_\infty<10^{-4}`$ and $`\|CF\|_\infty<10^{-9}`$ at the center. Throughout the box the weights stay positive. The first and second partial derivatives of each amplitude have moduli at most 8 and 64 since $|z'|\le2$, $|z''|\le4$. Thus every Hessian entry of a probability is bounded by 256. The derivative norm of $x\mapsto x-CF(x)$ stays below $10^{-4}+11\cdot4096\cdot10^{-8}<0.001$. The map contracts the box into itself and $C$ is invertible. Hence the solution is exact. The rank bound $d(d-1)\ge4$ excludes two total directions. The population minimum is exactly two empty modes.

For the same target the amplitude test gives $`0.043<h<0.044`$ by rational positive-definiteness checks. To read each real or imaginary part, split one excitation equally between the system and an isolated reference mode with known phase. At the end measure the appropriate interference quadrature, assigning zero when the excitation has escaped. The outcomes lie in $[-1,1]$ with the desired mean. The reference is laboratory equipment and is unavailable to the simulator.

Use 70000 independent fresh trials at each of eight settings and accept the target if all sample means are within $0.015$ of their targets. Some component for a device short a mode differs by more than $0.043/\sqrt2>0.030$. The one-sided bounded-sum inequality gives false acceptance at most $\exp(-70000\cdot0.015^2/2)<0.0004$. A two-sided union bound gives false rejection below $0.0061$. These are prospective ideal-readout calculations. They require stable calibration and complete trial accounting. They say nothing about the actual spectrum of a radiating body.
