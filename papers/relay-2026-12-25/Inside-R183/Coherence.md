# How much entanglement must the clock start with?

**Daniel John Murray · Bounded Observer · R183 · Energy and initial correlations**  
[Guide](README.md) · [Main](Relative.md) · [Product inputs](Product.md) · [Rational checks](coherence.py) · [Transcript](coherence.txt)

At the lowest possible mean energy, a perfect reversal first appearing at tick three requires at least **two bits of entanglement**. Raise the energy and the same perfect reversal can occur with **less than 0.000018 bits** in an explicit finite example. The signal remains exact. The small number bounds the initial entanglement.

Three conclusions hold in the model of [Relative](Relative.md).

* At fixed tick duration and bounded mean energy, the perfect pattern forces a positive amount of initial entanglement. Section 2 also gives a bound with imperfect readings.
* Near the minimum energy, the lower bound approaches $\log_2(d+1)$ bits. The loss is at most linear in the dimensionless energy excess for each fixed $d$.
* With unrestricted energy, the infimum is zero. The construction even admits a state stationary under common time translation. No separable state attains zero error.

Use the same assumptions throughout. The delay acts on $A$, the reference is $R$, the fixed joint pulse $S$ commutes with total energy, and the local energies are measured from their lower bounds. Write
$$
 n=d+1,\quad d\ge2,\quad \delta=\frac{2\pi\hbar}{n\tau},\quad
 B=\frac{\tau\langle H_A+H_R\rangle}{\hbar},\quad B_0=2\pi d/n.
$$
Perfect means $P_1=\cdots=P_{d-1}=0$ and $P_d=1$. Entanglement is the entropy of a pure state's reduced density matrix in bits. For a mixed state we use the infimum of mean pure entanglement over pure decompositions, the [entanglement of formation convention of Bennett, DiVincenzo, Smolin and Wootters](https://arxiv.org/abs/quant-ph/9604024). The inequalities for averages apply to probability ensembles as well as finite sums. They concern initial states for the supplied tensor split. They exclude any entanglement cost of the joint pulse or readout.

## 1. Every energy shell can be highly entangled while the input is nearly a product

First keep only levels $0,\ldots,d$ on $A$ in units of $\delta$. Give $R$ enough nonnegative levels and set

```math
 x_k=\frac1{\sqrt n}\sum_{a=0}^d |a,k-a\rangle,\qquad d\le k<d+L .
```

In each total energy shell $k\delta$, let the pulse flip the sign of $W^d x_k$ and fix its orthogonal complement, where $W=e^{-i\tau H_A/\hbar}$. Use the identity in unused shells. This is one energy-conserving pulse. The first $n$ successive $W$ images of $x_k$ are an orthonormal Fourier basis of their span. Thus **any** normalized superposition of these $x_k$ gives the perfect pattern, by the exact vector equalities in each shell.

Each $x_k$ has $\log_2 n$ bits of entanglement. Yet for the equal superposition of $L\ge d$ such vectors the reduced matrix on $A$ is

```math
 (\rho_A)_{ab}=\frac{1-|a-b|/L}{n}.
```

Indeed $L-|a-b|$ reference energies coincide in the two sums. This matrix approaches the pure uniform state on a fixed $n$-dimensional space. The entropy goes to zero while $B=2\pi(d+(L-1)/2)/n$ grows. Section 4 gives an exponentially faster construction in the energy budget.

## 2. A quantitative bound even with imperfect data

Put $\beta=\sqrt{P_1}+\sqrt{P_{d-1}}+\sqrt{1-P_d}$, with the first probability counted twice for $d=2$. For finite $B$,

```math
 \boxed{\displaystyle E_F(\rho)\ \ge\
 -\tfrac12\log_2\left(1-\tfrac14[e^{-B/2}-\beta]_+^2\right).} \tag{1}
```

Here $`[x]_+=\max(0,x)`$. In particular a perfect signal requires at least $e^{-B}/(8\ln2)$ bits. We prove a stronger version of the product estimate in [Product §2](Product.md) first.

### A bound for two energy distributions

For any two nonnegative local energy laws let $f_A(t),f_R(t)$ be the expectations of $e^{itH_J/\hbar}$ in their respective laws. Define
$$
 M=\sup_{t\in\mathbb R}|f_A(t-\tau)f_R(t)|,\qquad
 C_y=1-\frac4\pi\arctan(e^{-\pi y/\tau}),\quad y>0.
$$
Then
$$
 M\ \ge\ [f_A(iy)f_R(iy)]^{1/C_y},\qquad M\ge e^{-B/2}
 \quad\text{when the sum of means is finite}. \tag{2}
$$
For the second inequality, apply Jensen and let $y\downarrow0$ using $C_y/y\to2/\tau$.

To see the first inequality, put $L_J=-\log|f_J|$, $F=(L_A+L_R)/2$, $L=\log(1/M)$ and $K_y(t)=y/(\pi(t^2+y^2))$. By evenness, using the defining bound at $t+\tau$ and $-t$ gives
$$
 F(t)+F(t+\tau)\ge L .
$$
The logarithmic mean inequality proved in [Product (4)](Product.md) gives

```math
 2\int_{\mathbb R} F(t)K_y(t)\,dt\le-\log(f_A(iy)f_R(iy)).
```

We can take any finite lower bound in place of $L$ if $M=0$. The next argument rules that case out.

Fix $-\tau/2\le x\le\tau/2$. Write $w_j=K_y(x+j\tau)$ for integer $j$. The weights on either side of the center decrease along their ray. On each ray give the edge from $\pm k$ to $\pm(k+1)$, $k\ge0$, the nonnegative weight
$$
 b_k^\pm=w_{\pm(k+1)}-w_{\pm(k+2)}+w_{\pm(k+3)}-\cdots .
$$
At every noncentral vertex the incident weights add to $w_j$. At the center the unused weight is
$$
 D(x)=w_0-b_0^+-b_0^-=\sum_{j\in\mathbb Z}(-1)^j K_y(x+j\tau).
$$

This last quantity is nonnegative on the chosen interval. Indeed, set $q=e^{-\pi y/\tau}$, $v=\pi x/\tau$. The absolutely convergent sum defines a continuous $2\tau$-periodic function. Its Fourier coefficients are zero at even indices and $q^{|k|}/\tau$ at odd indices $k$. This follows by splitting the translates into even and odd and integrating the kernel on the real line. The transform $\int e^{-ist}K_y(t)dt=e^{-y|s|}$ follows by closing the contour at the pole $-iy$ for $s>0$ and by symmetry otherwise. Summing the geometric series gives

```math
 D(x)=\frac2\tau\mathrm{Re}\,\frac{q e^{iv}}{1-q^2e^{2iv}}
 =\frac2\tau\frac{q(1-q^2)\cos v}{|1-q^2e^{2iv}|^2}\ge0 .
```

Termwise integration on the central interval gives $\int D(x)dx=(4/\pi)\arctan q$ by the alternating odd-power series.

Multiply each neighboring inequality by its edge weight. The sum uses at most $w_j$ at each vertex, and the total weight on the edges is $(\sum_j w_j-D(x))/2$. Integrate over the central interval. Nonnegative summation gives $2\int F K_y\ge C_y L$, proving (2). For example, on a product input [Product (3)](Product.md) implies $\beta\ge M$. The finite-$`y`$ form of the bound on $\beta$ extends to separable states by exactly the convexity and trace continuity argument there, since $`0<C_y<1`$.

### From a product discrepancy to entanglement

For a pure input $\psi$ let $p_i$ be its Schmidt probabilities. Apply (2) to its own marginals. The joint expectation of $e^{it(H_A+H_R)/\hbar}W$ is bounded by $\beta$ for every $t$ by [Product (3)](Product.md), which holds before assuming independence. Comparing the product of the marginals to the actual input,

```math
 e^{-B/2}\le M\le\beta+
 \big\||\psi\rangle\langle\psi|-\rho_A\otimes\rho_R\big\|_1
 \le \beta+2\sqrt{1-\sum_i p_i^3}.
```

For the last step, the trace norm distance between pure projectors is twice the square root of one minus their squared overlap, by diagonalizing their two-dimensional span. Decompose the product of the marginals into pure projectors and apply the triangle inequality and concavity of the square root. Its expectation on $\psi$ is $\sum_i p_i^3$ by the Schmidt expansion. Jensen gives $-\sum p_i\log_2 p_i\ge-\tfrac12\log_2\sum p_i^3$, proving (1) for pure inputs.

For mixtures, $B$ is affine and $\beta$ is concave in the state. The positive part of $e^{-B/2}-\beta$ is convex. The outer function $x\mapsto-\tfrac12\log_2(1-x^2/4)$ is increasing and convex on $[0,1]$. Averaging proves (1) for every pure decomposition.

### An entropy bound from the four settings

The [half-tick test](Witness.md) can use the same distance estimate without any mean-energy assumption. Set $J=|\mathrm{tr}(\rho e^{i\tau H/(2\hbar)})|$. For a pure input let $`D=\|\rho-\rho_A\otimes\rho_R\|_1`$. Replacing the state by the product of its marginals changes the half-tick reading by at most $D$. On that product, conjugating the first local phase preserves the modulus. Returning to the actual state costs at most another $D$, and the resulting opposite-phase reading is at most $\beta$ by [Product (3)](Product.md). Thus $J\le\beta+2D$. The same entropy and convexity argument, now using convexity of $J$, gives

```math
 E_F(\rho)\ge -\tfrac12\log_2(1-[J-\beta]_+^2/16).
```

One can use the lower bound $J\ge(31-63\eta)/32$ for the window in [Witness §3](Witness.md). For its four-setting loss probability $p$, the inequality $x\le(x^2+t^2)/(2t)$ at $t=16/63$ on the three square roots yields
$$
 J-\beta\ge \frac{63}{8}\left(\frac{395}{5292}-p\right).
$$
A certified upper bound on $p$ below that threshold therefore gives a positive lower bound on the input entanglement in bits. Raw frequencies alone do not certify the bound.

## 3. Near the energy minimum

Now take the exact pattern. Put $\Delta=B-B_0\ge0$. For each fixed $d$ there is a finite explicit constant $C(d)$ such that

```math
 \boxed{\displaystyle E_F(\rho)\ge
 \max\{0,-\log_2(1/n+C(d)\Delta)\}.} \tag{3}
```

The statement uses the **mean** excess energy. It permits superpositions of different total energies and arbitrary local degeneracies.

Let $b=2\pi/n$, $r=b/3$, $`\mathcal G=\{0,b,\ldots,db\}`$ and let $T$ be the trigonometric interpolant of [Relative §2](Relative.md). Define

```math
 c=\inf_{x\ge0,\ x\notin\mathcal G}
 \frac{x-T(x)}{\min\{\mathrm{dist}(x,\mathcal G)^2,r^2\}}>0.
```

Indeed the numerator vanishes only on the grid. Its interior zeros are quadratic and the endpoint zero is simple by the derivative count in that proof. It grows without bound at infinity. These facts and continuity away from the grid give strict positivity.

It suffices first to handle a pure input. Measure the local energies in dimensionless units $X=\tau H_A/\hbar$, $Y=\tau H_R/\hbar$ for the purpose of the calculation. Under the equal mixture of the input and its image under $S$ the expectation of $(X-T(X))+(Y-T(Y))$ is exactly $\Delta$ by the moment identities of [Relative](Relative.md). Both summands are nonnegative, so the original input has expectation at most $2\Delta$. Also $X+Y\ge db$ with probability one by energy slicing in that paper.

Use disjoint bins of radius $r$ about the grid. Call a pair good if it lies in bins with labels $j,d-j$. Let $p_j$ be its probability for that pair and let $\theta=1-\sum p_j$. Writing $u=2\Delta/c$ gives
$$
 \theta\le u/r^2+\Delta/(b-2r).
$$
The first term covers all outcomes outside the bins. Within the bins a sum of labels below $d$ is impossible. A sum above $d$ costs at least $b-2r$ in excess energy. On good outcomes the mean squared discrepancy of $X$ from its bin center, weighted by their original probabilities, is at most $u$.

For $1\le k\le n-1$ choose the signed representative of $k$ modulo $n$ of magnitude $m_k=\min(k,n-k)$. Since $n=d+1\ge3$, $m_k\le d-1$. The corresponding signed moment of $X$ vanishes on the initial state by early agreement and the doubled moment argument, with no assumption of equality in energy. Thus
$$
 \left|\sum_j p_j e^{-ikjb}\right|\le m_k\sqrt u+\theta .
$$
This uses the Lipschitz bound for a phase and Cauchy–Schwarz on good outcomes. The finite Fourier norm identity and $\theta^2\le\theta$ yield
$$
 \sum_j p_j^2\le 1/n+(2u/n)\sum_{k=1}^{n-1} m_k^2+2\theta .
$$

Write $\psi=g+h$ for the projection onto the good pairs and the remainder. In the reduced density matrix let $G,H'$ be the two diagonal contributions and $Z$ the sum of cross terms. Then $G$ is block diagonal on the $A$ bins with block traces $p_j$, so $`\mathrm{tr}\,G^2\le\sum p_j^2`$. Also $\mathrm{tr}(GZ)=0$. Indeed the partial trace against a good component in bins $(j,d-j)$ retains only the part of $h$ in the same reference bin, which must lie outside bin $j$ on $A$. This removes a possible error of order $\sqrt\theta$.

We have $`\|H'\|_1=\theta`$ and $`\|Z\|_1\le2\sqrt{\theta(1-\theta)}`$ by trace norm duality against bounded operators on $A$. Thus

```math
 \mathrm{tr}\,\rho_A^2\le\sum p_j^2+2\theta+
       (\theta+2\sqrt{\theta(1-\theta)})^2
 \le\sum p_j^2+7\theta .
```

The last square is bounded by $5\theta$ by Cauchy–Schwarz. Since the entropy is at least minus the binary logarithm of the purity, one may take
$$
 C(d)=\frac4{nc}\sum_{k=1}^{n-1}m_k^2+\frac{18}{cr^2}+\frac9{b-2r}.
$$
Every component in a pure decomposition of an exact input obeys the exact pattern almost surely, since the measured probabilities are extremal. Convexity in $\Delta$ extends (3) to the mixed case. This proves convergence to the sharp lower bound at the energy minimum. The displayed constant is conservative.

## 4. Exponentially small initial entanglement at exact reversal

Use the finite ladders and the product vector $\chi$ from [Product §3](Product.md). In units of $\delta$, the local energy indices are distributed as independent sums of $N$ uniform digits on $0,\ldots,d$ and $0,\ldots,4d-1$, respectively. Choose positive square roots of the probabilities as amplitudes. Let $w_{kr}$ be the **unconditional** probability of total index $k$ and first index congruent to $r$ modulo $n$. For positive $w_{kr}$ write $e_{kr}$ for the normalized projection of $\chi$ onto that sector.

Keep the shells with all residues present. On them put

```math
 u_k=\frac1{\sqrt n}\sum_{r=0}^{n-1}e_{kr},\qquad
 t_k=\frac1n\left(\sum_r\sqrt{w_{kr}}\right)^2,\qquad
 T_*=\sum_{\text{kept }k} t_k .
```

Use zero $t_k$ elsewhere. Prepare the normalized projection of $\chi$ onto the span of these $u_k$,

```math
 \psi=\frac1{\sqrt{T_*}}\sum_k\sqrt{t_k}\,u_k .
```

Only kept shells enter the sum. Thus $`|\langle\chi,\psi\rangle|^2=T_*`$. This is a specification of the target state. No free implementation of the projection is assumed.

As in §1, flip $W^d u_k$ in each kept shell and act trivially on the remaining directions. Every sector now has exactly equal residue weights. The one fixed pulse gives **perfect** agreement at all the early ticks and **perfect** reversal at $d$. The pulse differs from the one chosen for the product input in [Product](Product.md).

For each shell $t_k\ge n\min_r w_{kr}$. When all residues occur, one also has $t_k\ge n^2/\sum_r(1/w_{kr})$ by Jensen applied to $x^{-2}$ at $x=\sqrt{w_{kr}}$. The latter bound is precisely the unconditional successful mass in that shell in the product experiment. For completeness, pair the independent summands in the digit count. A pair total in $d,\ldots,4d-1$ allows all $n$ first digits once each and occurs with probability $3/4$. Conditional on the list of pair totals, even one such pair makes the full residue uniform. Thus the total of $n\min_r w_{kr}$ over shells is at least $1-4^{-N}$. In particular $`T_*\ge1-4^{-N}`$.

Reversing both ladders maps $k$ to $N(5d-1)-k$ and permutes the residues. Hence the new shell probabilities remain symmetric and the dimensionless energy is exactly $B=\pi N(5d-1)/n$. The largest Schmidt probability of $\psi$ is at least $`T_*`$ by the exhibited product overlap. There are at most $Nd+1$ nonzero Schmidt probabilities. Distributing the remaining weight uniformly gives the upper bound
$$
 E_F(\psi)\le h_2(4^{-N})+4^{-N}\log_2(Nd),
$$
where $h_2$ is binary entropy. Here the entropy bound is increasing for the possible remaining weights. At fixed $d$, (1) and this construction show that the energy needed to reach entanglement at most $\epsilon$ with a perfect signal grows on the order of $\log(1/\epsilon)$ as $\epsilon\downarrow0$. The constants in those bounds differ.

**Stationarity does not restore a fixed lower bound.** Average the state over the $N(5d-1)+1$ equally spaced common phases of the energy indices. This erases all cross-shell entries and gives a stationary mixture of the $u_k$. Every component in this particular shell decomposition has at least $\log_2 n$ bits because distinct energies on one side have orthogonal partners and the residues are uniform. Yet the averaging procedure supplies a different ensemble of local phase rotations of $\psi$, each with the same small entanglement. The probabilities of the experiment are unchanged by these rotations. Conditioning on total energy and ignoring the total energy label answer different questions.

### Finite check

The [standard-library replay](coherence.py) counts the ladder weights exactly, verifies their symmetry and the Fourier cancellations, and bounds the square roots in $`T_*`$ by integer arithmetic. With $d=3,N=5$ the dimensions are 16 and 56, $B=35\pi/2$ and $`1-T_*<0.000000658`$. The [transcript](coherence.txt) gives an entropy upper bound of 0.000017415 bits. It uses $h_2(x)\le x(\log_2(1/x)+3/2)$ from $1/\ln2<3/2$. The script also checks the alternating weight identities on finite grids. The infinite sums and general inequalities are proved above.
