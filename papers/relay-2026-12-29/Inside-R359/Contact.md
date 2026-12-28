# Can independent answers require physical contact?

**R359 · An intervention, a causal constraint and a lower bound on interaction**

[Two resource limits](Ceiling.md) · [Lab design](Trial.md) · [Supporting Lean proof](Contact.lean) · [Log](Contact-log.txt) · [Matrix checks](contact.py) · [Results](contact.txt)

Two instruments answer independently on every available pair of settings. Could that very agreement force them to have interacted? With a particular physical budget, yes. What matters is which processes could have produced the answers.

A way to check the reasoning is to change a single input to the instruments. Replace the shared supply with a uniform state. On at least one pair of routes the model now predicts a **5.729 percentage point excess** in the probability of two matches over the product of their separate probabilities, averaged with independent uniform settings. This is far larger than the discrepancy on the original visible tables, which was exactly zero.

## 1. The boundary being tested

Use [Ceiling](Ceiling.md), two parallel sign squares with quarter minority sectors, exact local tables at visibility $5/6$, and independent visible answers conditional on **every** pair of local settings and routes. The resource cap is $d\lambda_{\max}(\tau)\le77/9$. Require the supply to have full rank. For example the construction at population ratio 693 meets all these requirements. A fixed pre-read unitary is used for each pair of routes. The only additional systems entering this operation are independent uniform registers. Route selection may change which unitary is used. It must not provide usable purity, shared control information beyond the route, or information about the replacement.

The claim concerns **interactions during delivery**. The starting supply can already be arbitrarily correlated. We assume the signal spaces and the tensor factors of the two output readers. Their separation does not require any given coordinates, ruler or propagation speed.

## 2. What has to happen inside

Choose a forced pair of minority routes as in [Joint](Joint.md). Use its theoretical scores $X,Y$ on the normalized Choi state, with flags $F,F'$. Their means satisfy $x,y\ge3/4$. The ordinary covariance matrix is zero, so the exact linear reconstruction gives $e=\mathbb E[XY]=xy$. The probability $h$ of both flags is at most $77/144$. Consequently

$$
0\le\mathbb E\Delta=9h+4-4(x+y)-5xy\le0 .
$$

All inequalities are equalities. Thus $h=77/144$ and $x=y=3/4$. The singular-value bound of Joint gives $\mathrm{tr}|A|^{-1}=3$ on both selected senders. Equality together with $`\|A\|_F^2\le3`$ makes all singular values one. The centroids vanish because the four preparations have norm at most one. Only the selected senders need this conclusion. Their unknown frames are orthogonal. Here $T=(5/6)OA^T$ and the polar factor in Joint is $W=OA^T$.

The [nonnegative operator](Ceiling.md) $\Delta$ has only four zero cases. The possible pairs of scores are forced to be

| Favourable flags | Scores |
|---|---|
| Both | $(1,1)$ |
| First only | $(1,0)$ |
| Second only | $(0,1)$ |
| Neither | $(-2,-2)$ |

The important point is that this support condition persists when the supply is replaced. Indeed $\tau\ge\ell I/d$ with $\ell=d\lambda_{\min}(\tau)>0$. The Choi state depends linearly and positively on the supply, so the original state dominates $\ell$ times the one with uniform supply. Nonnegativity and zero expectation force zero expectation on the latter too. A supply with an unoccupied subspace can lose this implication.

## 3. A prediction without a sector detector

Feed the same operation the uniform supply. Tracing out the input references gives a uniform state on **all** the hardware after delivery. This follows by unitarity on the mixed probes. Thus the four flag probabilities are $(1,3,3,9)/16$ by rank. Combined with the four forced score pairs they give

$$
\mathbb E_0 X=\mathbb E_0 Y=-7/8,\qquad
\mathbb E_0[XY]=37/16 .
$$

This can be read using the original preparations and three questions. If $M$ is the bit for matching the target sign with uniform independent label and question, its score $3\sqrt3(M-1/2)-1/2$ has exactly the Choi operator $X$. This uses $W=OA^T$ and the tetrahedral identity as in [Pool](Pool.md). The same is true jointly. The score values from single trials are not eigenvalue observations.

Hence on the selected pair, with $p=1/2-1/(8\sqrt3)$,

$$
\Pr_0(M_1=1)=\Pr_0(M_2=1)=p,\qquad
\Pr_0(M_1=M_2=1)-p^2=\frac{11}{192}.
$$

The pooled joint probabilities in order $11,10,01,00$ are $5/16-1/(8\sqrt3),3/16,3/16,5/16+1/(8\sqrt3)$. No independence across physical trials follows from this calculation. [Trial](Trial.md) states separate sampling requirements. The intervention assumes the same hardware responds linearly to the replacement. Reconfiguring the instrument when changing the supply would break that inference.

## 4. A constraint on the paths inside the apparatus

Under the uniform replacement, two separate local operations on disjoint registers would produce a product Choi state across the two sides. The predicted covariance forbids that. Even a circuit with many intermediate gates cannot have disjoint input histories for the two final score measurements on this pair. Trace the supports of the two observables backwards through the gates, including their input references. If the resulting input sets are disjoint, the uniform experiment starts in a product across these sets, treating each signal and its reference as one initial site. The expectation of their product would factor.

Thus in a depth $m$ circuit of one-site and neighbouring two-site gates on any graph, the two backwards neighbourhoods must meet. The shortest graph distance between the two sets, each containing its reader and corresponding input reference site, is at most $2m$. This is a conclusion about a specified circuit. It does not choose a metric, identify who sent a signal first, or imply faster-than-light influence.

## 5. A continuous-time bound

Partition the hardware into two parts, with each input and its corresponding output reader on the same side. Include every mediator on some side. Fix the selected route pair and suppose the evolution is generated over a time interval by

$$
H(t)=H_L(t)\otimes I+I\otimes H_R(t)+J(t).
$$

Let $U$ be its propagator, $V$ the product propagator with $J$ removed, and $`\theta=\int\|J(t)\|_{\rm op}\,dt/\hbar`$. For any such decomposition,

$$
\boxed{\theta\ \ge\ \arccos((\sqrt5-1)/2)\ \simeq\ 0.90456.}
$$

This is a lower bound. Attainment is open. If $\theta\ge\pi/2$ it holds already. Otherwise $V^\dagger U$ is reached from identity by a generator whose integrated norm is $\theta$. Every unit vector travels a path on the real unit sphere of length at most $\theta$, treating the complex inner product by its real part. Its endpoint angle is bounded by that length, as follows by differentiating the angle to the starting vector and using Cauchy–Schwarz on its tangent component. Hence $`\mathrm{Re}(V^\dagger U)\ge\cos\theta\, I`$. Unitary conjugation gives the same bound for $UV^\dagger$.

Purify every uniform input locally, including the two qubits as Bell pairs with their references. For any one of the four joint output flag projectors $P$, include spectator identities. The two resulting vectors have the same squared norm after projection, $`\mathrm{rank}\,P`$ divided by the hardware dimension. Their normalized projected overlap is $`\mathrm{Tr}(P UV^\dagger)/\mathrm{rank}\,P`$. Its real part is at least $c=\cos\theta$.

On the $U$ side the score pair is fixed in each flag sector. On the $V$ side let $a,b$ denote the probabilities of score $-2$ conditional on the local flag being unfavourable. Since $V$ acts separately on the two sides, Cauchy–Schwarz in the first-only, second-only and neither sectors gives

$$
c^2\le1-b,\qquad c^2\le1-a,\qquad c^2\le ab .
$$

Thus $c\le1-c^2$, proving the claim. No conditional selection on the observed data is needed. The four projections are used in the proof. Measuring the clock time separately would translate the result into a lower bound on mean interaction norm. The formula cannot independently determine both a strength and a time.

### An upper bound from a physical implementation

For the full-rank example of Ceiling the selected pair can be implemented with integrated cross norm $\pi/3$ in the stated decomposition. Hence the optimal value over this model lies between $0.90455$ and $1.04720$. This interval refers to the forced delivery, with local operations free. The two ends have not been proved equal.

In the physical coordinates of the reversed route, an ordinary bad copy uses one of $V=I,Y,Z$ uniformly. Inversion uses $X$, here the Pauli matrix. Supply each side with a separate uniform control for the choice of $V$. Mark a bad label by $b=1$ and a favourable one by $b=0$. On bad copies let $A$ be a Hermitian involution equal to $V^\dagger X$ up to phase. This exists since these products are Hermitian or skew Hermitian. On good copies set $A=0,V=I$.

On the two sides the block-diagonal generators $A_L,A_R$ commute. In units with $\hbar=1$ apply a unit-time pulse with local part $\tfrac\pi3(A_L+A_R)$ and remainder

$$
J=\left(\tfrac\pi2 b_L b_R-\tfrac\pi3\right)(A_L+A_R).
$$

The sum vanishes unless both labels are bad. In that case it produces $(-iA_L)(-iA_R)$. Follow it by the two local $V$ rotations. This implements simultaneous inversion up to phases on the classical controls and gives the specified ordinary operations otherwise. On one bad label the remainder has norm $\pi/3$, and on two it has norm at most $2(\pi/2-\pi/3)=\pi/3$. This is an allowed decomposition into two local terms and a remainder. It does not assert that a fixed microscopic Hamiltonian supplies the pulse. The [calculation](contact.py) checks each block up to phase.

## 6. An imperfect version that uses the original supply

Full-rank support arguments alone can be delicate at finite error. Here there is a direct quantitative obstruction. Keep $K\le693$ and $D\le77/9$. Suppose that, on the uniform replacement probe, the two theoretical scores are independent. Separate local operations and disjoint histories imply this condition. Let $a,b$ now denote their uniform means. Each lies in $[-7/4,1/4]$ by the flag fractions and the score spectra. Since the flags themselves have uniform rank probabilities,

$$
\mathbb E_0\Delta=9/16+4-4(a+b)-5ab\ge9/4 .
$$

The last inequality holds at the four corners and the expression is bilinear. The actual state contains a uniform component of weight at least $16h/693$. Therefore $\mathbb E\Delta\ge36h/693$. Combine this with $h\le77/144$. At exact local tables,

$$
xy-e\ge 1/180+(3/4+4/5)(x+y-3/2).
$$

Applying the norm penalty in [Ceiling](Ceiling.md) gives **$R_{\max}\ge1/4860$** for separate operations. This is about 0.0206 percentage points. It applies even if the actual supply is entangled. In the allowed local error range of Joint the more general bound is

```math
27 R_{\max}\ge\max\{0,\ w^2+8w/5-4/5-(9-36/693)(77/144)/5\}.
```

The same expansion about $w$ applies because the constant is at most $1/180$. This version needs extremely accurate local tables to remain positive. It is distinct from the larger intervention effect, which assumes exact endpoint conditions.

## 7. Where the argument can fail

At unlimited ratio, zero population directions can carry the would-be forbidden alternatives. A pair of local instruments can reproduce exact visible independence at peak $77/9$ if the supply has zeros. Use twelve labels per position, three favourable, eight ordinary bad and one inverting bad. Populate the favourable–favourable block with total $77/144$, the two favourable–ordinary blocks with $33/144$ each and the inverting–inverting cell with $1/144$. Spread each block uniformly and leave every other cell empty. The peak relative to the mean is $77/9$. The local actions from Ceiling reproduce the exact visible statistics. On ordinary routes use independent uniform labels as there. A uniform replacement now gives independent scores. The [calculation](contact.py) keeps this counterexample.

Correlated external controls, an accessible purification, a hidden signal beyond the qubits, loss or changing the operation during replacement can also invalidate the inference. This is a test of physical assumptions about the machinery of agreement. It supplies no independent evidence for a particular fundamental force or conscious observer.
