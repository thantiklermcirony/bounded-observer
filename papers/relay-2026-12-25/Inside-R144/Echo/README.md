# A switch heard in half the single-carrier time

**Daniel John Murray · Bounded Observer R144 · 25 December 2026 · Research in progress**

[Calculation](check.py) · [Numerical results](check.txt) · [R143 single-carrier result](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R143/Speed/README.md)

An observer sends a pattern through a chain of spins. The far end can include or exclude one last spin. Returning from an extra site flips the sign of the pattern. The observer reads which sign is present by measuring only the original laboratory.

**Written derivation [D].** For a local preparation on a tracial background, a bounded distant change, and a precise budget on preparation below, the sharp leading round-trip time for useful local evidence in this class is $d/(2J)$ with $\hbar=1$. Here $d$ counts layers and $J$ bounds the norm of each complete interaction between consecutive layers. The [previous single-carrier class](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R143/README.md) needs $d/J$. Equal hop counts and equal norm limits therefore do not guarantee the same operational travel time.

## 1. Two legs of an operator journey

Take a finite tensor product of layers $0,1,\ldots,n$. Each Hamiltonian is a sum of terms within layers and terms between consecutive layers. Terms within layers can be arbitrary. Require the same graph and norm budget in the two alternatives. The difference $D=H_1-H_0$ is supported entirely on layers $d$ and beyond, $d\ge1$. The ratio $`\|D\|/J`$ is bounded uniformly in $d$. The argument also works for piecewise continuous time dependence with a uniform bound on that difference.

Write $\tau$ for normalized trace, and give operators norm $`\|A\|_2^2=\tau(A^\dagger A)`$. The initial density matrix in ordinary trace convention is $(I+A)/N$ on a total space of dimension $N$. Here $A$ is traceless, Hermitian, supported on layer zero, $I+A\ge0$, and $`\log(1+\|A\|_2)=o(d)`$. All other layers are initially maximally mixed. Ancillas and stored outcomes must be included in this resource limit. A pure laboratory of $o(d)$ qubits is allowed. Use unitary evolution with final effect $0\le E\le I$ in layer zero. Common laboratory pulses are allowed. The probabilities use every run.

Resolve the space of operators into orthogonal subspaces according to the last layer on which an operator acts. Equivalently take successive differences of the spaces supported on layers zero through $r$. The generator $\mathcal L=[H,\cdot]$ is Hermitian in the trace inner product. It raises the last layer by at most one. By Hermiticity it also lowers it by at most one. Only the interaction across cut $r$ can raise an operator through that cut. Its commutator has norm at most $2J$ in this inner product. The entire raising part has the same bound because both domain and range blocks are mutually orthogonal. This is the rightmost-support construction of [Chen, Lucas and Yin, section 8.3.2, especially Eq. 8.32](https://arxiv.org/pdf/2303.07386#page=54). The one-way operator speed scale $4J$ has precedent.

If $P$ keeps last layers at least $d$, the difference superoperator satisfies $\mathcal D=[D,\cdot]=P\mathcal D P$ since it kills every nearer operator and is Hermitian. Its norm is at most $`2\|D\|`$. Centre $E$ by subtracting $I/2$ so its norm is at most $1/2$. Duhamel's formula pairs forward transport of $A$ in model zero to $P$ with reverse transport of the centred effect in model one to $P$, with $\mathcal D$ in between.

For clarity, let $X$ multiply each subspace by its last layer. Conjugating the operator propagator by $e^{zX}$ scales the raising and lowering blocks of its generator by $e^z$ and $e^{-z}$. The Hermitian part of the tilted evolution generator $-i e^{zX}\mathcal L e^{-zX}$ has norm at most $4J\sinh z$. Differentiating the squared norm and integrating bounds either leg across $d$ cuts in time $u$ by $\exp(-zd+4Ju\sinh z)$. Multiplying the leg estimates and integrating gives

```math
|p_1-p_0|\le \|A\|_2\|D\|T\exp(-2zd+4JT\sinh z),\qquad z>0 .
```

At $2JT\le(1-\epsilon)d$ choose a fixed small $z$ with $`(1-\epsilon)\sinh z<z`$. The right side vanishes exponentially. A separate short-time bound follows by integrating each successive cut transfer with strength $2J$, so each leg costs at most $(2Ju)^d/d!$. The beta integral gives

```math
|p_1-p_0|\le\|A\|_2\|D\|\frac{(2J)^{2d}T^{2d+1}}{(2d+1)!}.
```

These are limitations on the output contrast. For equal priors the best success probability based on a chosen binary measurement is $(1+|p_1-p_0|)/2$ after assigning labels optimally. No operator-norm light cone for all many-body states follows. A generic highly pure exterior violates the preparation condition.

## 2. A spin model that approaches the limit

Measure time below in units $1/J$. For $d\ge2$ choose integer $w=\lceil2\sqrt d\rceil\ge3$. Use sites $-4w,\ldots,d+1$. Sites through zero form the laboratory. Compare two hard ends, specified by the first excluded site $m=d+1$ or $d+2$. The short case leaves site $d+1$ isolated. With Pauli matrices and nearest-neighbour interactions use

$$
H_m=-\sum_{j=-4w}^{m-2} Y_j X_{j+1}.
$$

The difference is a single bond of norm one entirely at distance at least $d$. Define Hermitian strings $`c_j=(\prod_{\ell<j}Z_\ell)X_j`$. They anticommute in distinct pairs and square to identity. Thus $C(a)=\sum_j a_j c_j$ has square $`\|a\|^2 I`$ for real coefficients. A real unit vector supported on lab sites gives a physical density perturbation $A=C(a)$ with $`\|A\|_2=1`$. Its state is maximally mixed on half the space. It contains just one bit of entropy deficit relative to the full maximally mixed state. Preparing the particular pattern and reading it still have hardware costs.

Since $c_j c_{j+1}=-iY_j X_{j+1}$, direct commutation closes the density evolution exactly on these strings,

$$
\dot a_j=2(a_{j-1}-a_{j+1}).
$$

Use zero values outside the active interval. The generator is real skew symmetric. The last isolated coefficient remains zero. The speed four below comes from the factor two in the commutator and the two neighbouring contributions. This spin interaction has a free Majorana representation. It is a witness inside a class allowing much more general interactions.

## 3. Reflection distinguishes the two possible ends

Use $F(x)=\cos^4(\pi x/2)$ for $|x|\le1$ and zero otherwise. Let $f(y)=F(y/w)/\sqrt{35w/64}$. Its samples at any integer shift have squared sum one by the cosine expansion of the eighth power on $2w$ equally spaced points. The nonconstant frequencies through four sum to zero for $w\ge3$. Use

$$
a_j(0)=f(j+2w),\qquad b_j=-(-1)^{j-d-1} f(-2w-j).
$$

Both are confined to the laboratory. Measure $(I+C(b))/2$, assigning yes to the short chain. The probability of yes is $(1+b\cdot a(t))/2$. All strings required by this effect are local to the laboratory as a region. An arbitrary joint measurement there is assumed.

Start with the travelling samples $v_j(t)=f(j+2w-4t)$. On the active interval use the image solution candidate

$$
u_j(t)=v_j(t)-(-1)^{j-m}v_{2m-j}(t).
$$

Reflection with the alternating factor commutes with the skew difference operator. This combination vanishes at the missing site $m$. Its initial value on the active interval is exactly the launch packet. At the chosen time

$$
T=(2d+3+4w)/4
$$

the direct packet is beyond either end. The image is back inside the laboratory. The two possibilities have **opposite signs** and their centres differ from the target by one lattice spacing in opposite directions. Changing the hard end by one site changes the sign of the alternating factor. No choice of sign is made at the receiver based on the actual end.

## 4. Error in the moving packet

The compact envelope is three times continuously differentiable. From the cosine expansion, $\sup |F'|\le3\pi/4$ and $\sup|F'''|\le3\pi^3/2$. Let $C_w=\sqrt{64(2w+3)/(35w)}$. A centred Taylor estimate bounds the absolute residual of one travelling component by $2\sup|F'''|/(3w^3\sqrt{35w/64})$. At most $2w+3$ entries contribute. Combining a vector with its signed reflection increases its norm by at most $\sqrt2$ after restriction to the active interval, since the two input half-lines are disjoint.

At $t=T+\delta$ with $1+4|\delta|\le w-2$, the missing site on the left has zero candidate value at all preceding times. The direct term has passed the far end. By norm preservation and integration of the residual, then by integrating the norm of the shift derivative of the target, we get

```math
\|a(t)-(-1)^{m-d-1}b\|\le
R(t)=\sqrt2\,t\pi^3 C_w/w^3+
(1+4|\delta|)\,3\pi C_w/(4w).
```

The exact state and the target are unit vectors. Thus for **each** alternative, success is at least $1-R(t)^2/4$. At the midpoint $R=O(d^{-1/2})$. Throughout $|\delta|\le\sqrt w/4$ it tends uniformly to zero. The interval grows while $T/d\to1/2$. Together with the upper bound, this determines the leading round-trip time in this observation class. The coupling strength and the layer structure are provided, not derived.

## 5. Numerical checks and limitations

[Run the script](check.py) with Python, NumPy and SciPy. It checks 100 evolutions on full Hilbert spaces of four through eight spins against the string evolution, using different boundary patterns to test the reduction. It then solves the linear evolution by sine transforms, including the return experiment on larger chains. Only the smaller examples run full spin matrices.

| Distance | Time divided by distance | Short end correct | Long end correct | Analytic lower bound for either, rounded |
|---:|---:|---:|---:|---:|
| 64 | 0.761719 | 98.60% | 95.26% | 55.22% |
| 256 | 0.627930 | 99.75% | 98.89% | 92.02% |
| 1,024 | 0.563232 | 99.95% | 99.75% | 98.34% |
| 4,096 | 0.531433 | 99.99% | 99.94% | 99.62% |

This rules out extending the single-carrier lower bound unchanged to the spin model under the same per-cut interaction norm. The physical resources differ. A calibrated laboratory of growing size can apply and measure a string superposition. A real device must pay for those operations, a time reference, isolation and the common spin basis. A sequence of adjacent rotations generated by $c_j c_{j+1}$ can synthesize either real unit vector by successive plane rotations, using $O(w)$ local gates on the laboratory. This gate count is sublinear in distance. It assumes independent access and the ability to isolate the laboratory while preparing and decoding. The time theorem uses prepared input and final effect and does not require that particular implementation.

This study has no experiment on a physical device, no proof of selection of the microscopic Hamiltonian and no claim of a universal signal speed in nature. Related techniques include [operator growth](https://arxiv.org/abs/2303.07386) and [extended wave packets in spin chains](https://arxiv.org/abs/quant-ph/0312141). Priority for the operational formulation has not been established.
