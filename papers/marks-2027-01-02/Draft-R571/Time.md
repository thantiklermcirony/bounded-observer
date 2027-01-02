# Does the free transfer already contain a clock?

**R571 · Conditional deductions on the R566 open sequence · Written proof for review**  
[Transfer](../../relay-2027-01-02/Draft-R566/Fock.md) · [Midpoint](../../relay-2027-01-02/Draft-R569/Cut.md) · [Layer time](../../relay-2027-01-02/Draft-R569/Layer.md) · [Programmed clock](../../relay-2027-01-02/Draft-R570/Clock.md) · [Checks](timecheck.py) · [Results](timecheck.txt)

The lower boundary can time a short interval by counting particles in the opposite hand. Halfway through the open stack that ability is lost on the same scale. Even a measurement of the *entire* midpoint state cannot count repeated periods of a specific length, to the accuracy below. A single deliberately changed spin can run as an exact periodic reference using the existing free generator. Launch, comparison and writing a record remain distinct operations.

## 1. Which clock is being tested?

Use the baseline hypotheses of [Cut §§1–2](../../relay-2027-01-02/Draft-R569/Cut.md) including the [polynomial comparison](../../relay-2027-01-02/Draft-R566/Polynomial.md) and the Fourier assumptions, $b=3/4$, $\beta=q^{96}$, $L=\lfloor18\log_{1/b}q\rfloor$. Let $D=\log T$, $U(t)=e^{itD}$ and $m=-\log b$. The exterior evolution is $\Gamma(U(t))$ up to a scalar. Signs of generators do not affect the return probabilities. Let $\Pi_\pm$ be the upper and lower hand projectors. For a unit wedge $\Phi$ of occupied projector $Q$ write

```math
 R_\Phi(t)=|\langle\Phi,\Gamma(U(t))\Phi\rangle|^2,\qquad
 V_\Phi=\mathrm{Var}_\Phi d\Gamma(D)
       =\|(I-Q)DQ\|_F^2.
```

The trace distance between readings separated by $t$ is $\sqrt{1-R_\Phi(t)}$ on the full pure state, an upper bound on the probability difference of any event. It is at most $|t|\sqrt{V_\Phi}$ by centering the generator and integrating the vector derivative. The boundary $\xi$ fills $\Pi_-$, the midpoint $\Psi$ fills the column space of $T^{L/2}E_-$. Real powers used to construct the latter are a filter. Treating the unitary layer group as elapsed physical time is a separate hypothesis.

## 2. A boundary signal at scale $1/q$

Use normalized Haar measure on the four-angle torus. In a commuting phase-pair block denote $D(\theta)=\log T(\theta)$. Set

```math
 c=\int\|\Pi_+D(\theta)\Pi_-\|_F^2\,d\theta .
```

Then $V_\xi/q^2\to c>0$ in probability. At fixed $\tau$,

$$
 R_\xi(\tau/q)\ \longrightarrow\ e^{-c\tau^2},
 \qquad N_+(\tau/q)\ \Rightarrow\ \mathrm{Poisson}(c\tau^2),
$$

where $N_+$ counts **all** upper modes on the evolved boundary. The cyclic lists in the check give $c$ near $0.35056$. The integral defines the constant.

Indeed the transfer and inverse are uniformly bounded, so the logarithm changes by $O(\epsilon)$ in operator norm for the commuting approximation of [Hand §3](../../relay-2027-01-02/Draft-R570/Hand.md), $\epsilon=q^{-21+o(1)}$. This follows also by integrating the difference of resolvents on the positive ray. Divide the squared off-diagonal norm by $q^2$ and use weak convergence of the phase differences. If $D$ preserved the hands, $T$ would too. The block $-B^{-1}C$ is nonzero on an open set, giving strict positivity.

By the wedge identity in [Cut §1](../../relay-2027-01-02/Draft-R569/Cut.md), the count is a sum of independent Bernoulli variables with parameters the squared singular values of $\Pi_+U(t)\Pi_-$. Each is $O(t^2)$ near zero and their sum is

```math
 M_q(t)=\|\Pi_+U(t)\Pi_-\|_F^2=t^2 V_\xi+O(q^2 t^4).
```

The two off-diagonal blocks of a unitary with equal halves have the same singular values by unitarity, so the count law is even in $t$. The expansion follows by uniformly bounded derivatives after division by $q^2$. At $t=\tau/q$ the sum of squares of the parameters vanishes. Expanding the log generating function gives the Poisson law. Zero upper particles at this fixed total number is precisely the original lower wedge. At offsets $o(1/q)$ even full-state discrimination fails by the variance bound.

**How many readings?** With the curve $M_q$ calibrated, a single count can resolve order $q$ possible times in a sufficiently small fixed positive interval at fixed error. In fact on $[a,2a]$ for fixed small $a>0$, the derivative is at least $c a q^2$ with probability tending to one, by the differentiated expansion. Clip to the range and invert. The count variance is at most $4q^2$, so root mean square time error is at most $2/(c a q)$. Rounding on a grid of spacing $A/q$ gives arbitrarily small fixed error by choosing $A$ sufficiently large. Conversely adjacent times distinguished with error at most $\eta<1/2$ must be separated by at least $(1-2\eta)/\sqrt{V_\xi}$. The count needs no colour labels. The inversion needs calibration, an origin and a choice of side of zero.

For any fixed nonzero $t$, $M_q(t)/q^2$ has a strictly positive limit. For almost every phase, distinct eigenvalues of $D(\theta)$ still have distinct exponentials at that time by the rank-two calculation in [Layer §2](../../relay-2027-01-02/Draft-R569/Layer.md). The exceptional frequencies lie on countably many lines in the two energies. Commutation with $U(t)$ then implies commutation with $D$. The preceding open-set argument applies. Thus $R_\xi(t)\le e^{-M_q(t)}$ vanishes. This last test distinguishes return to the origin from an offset.

## 3. The whole midpoint has a common recurrence

Use the commuting approximation in the same frame. For each ordered phase pair let $\theta=x_a-x_c$ be wrapped, append $\theta_5=0$, and put

$$
 K_{ac}=25-\left|\sum_{i=1}^5 e^{i\theta_i}\right|^2,\quad
 p_{ac}=\frac{K_{ac}}{4(1-b^2)^2 b^{2L}},\quad
 w_{ac}=\frac{4p_{ac}}{(1+p_{ac})^2}.
$$

For every fixed $\delta>0$, uniformly on $|t|\le q^{20-\delta}$ in probability,

$$
 \boxed{\displaystyle R_\Psi(t)
 =\prod_{a,c}\left(1-w_{ac}\sin^2(mt)\right)^2+o(1)},\qquad
 V_\Psi=2m^2\sum_{a,c} w_{ac}+o(1).
$$

The error in the variance is absolute. No minimum pair spacing is required. Thus $V_\Psi=o(q^2)$ by weak convergence and bounded weights, so the boundary's $1/q$ signal disappears. More strongly, every allowed multiple of $\pi/m$ gives the same state up to vanishing trace distance and a phase. Any unassisted winding count based on this state fails, even with a global measurement. Intermediate measurements that alter the evolution are outside this comparison.

An exactly coincident pair has zero weight. Only separations of order $b^L$ give order-one weight per pair. Many smaller weights could add. If every nonzero separation exceeds $q^{-17+\nu}$ for some fixed $\nu>0$, then $\sum w_{ac}=O(q^{-2\nu})$ and the midpoint is silent throughout this time range. No such spacing estimate under the full law is assumed here.

### Proof

**Comparison of wedges.** For equal-rank occupied projectors $Q,Q'$ the wedge trace distance is bounded by $`\|Q-Q'\|_F/\sqrt 2`$. Indeed the squared overlap is the product of the squared cosines of their principal angles, and one minus this product is at most the sum of the squared sines. By [Hand §3](../../relay-2027-01-02/Draft-R570/Hand.md) the actual $Q$ differs from the finite commuting midpoint by $q^{-3+o(1)}$ in operator norm, hence $q^{-2+o(1)}$ in Frobenius norm. The corresponding change of generator is $O(q\epsilon)$ in Frobenius norm. Under evolution the projector error increases by at most $O(|t|q\epsilon)$ by integrating the unitary difference. These errors suffice for the stated time window. For the variance use $`2V=\|[D,Q]\|_F^2`$. An $o(q^{-1})$ Frobenius error in this commutator costs $o(1)$ in the square since the norm is $O(q)$.

**Away from coincidence.** Write $r=|\theta|$ and let $P$ be the four-dimensional positive spectral projector of $D(\theta)$. We need
$\sigma_{\min}(PE_-)\ge c_0r$ for $r>0$ and constant $c_0>0$.
Indeed take $y=(u_0,l_0)$ in the negative band and propagate $T^j y=(u_j,l_j)$. Then $`\|l_n\|\le b^n\|y\|`$. The open equations

$$
 B u_{j+1}+C l_j-u_j=0,\qquad
 -C^\dagger u_{j+1}+B l_j-l_{j+1}=0
$$

with sources $u_0,l_n$ bound $`\|l_0\|\le(C_0/r)(\|u_0\|+b^n\|y\|)`$ by [Window §2](../../relay-2027-01-02/Draft-R566/Window.md) and [Crossover §3](../../relay-2027-01-02/Draft-R560/Crossover.md). Send $n$ to infinity. This bounds the norm of lower projection on the negative band by $\sqrt{1-c_0^2r^2}$ after reducing $c_0$. Taking the adjoint gives the desired lower bound. Propagating the lower space for $L/2$ thus gives a graph over $P$ of norm at most $C_1 b^L/r$, by the spectral gap $m$ on both sides. For $r\ge q^{-11}$ this is $O(q^{-7})$. Replacing those blocks by the stationary positive band costs $O(q^{-6})$ in total Frobenius norm. Restoring their factors and variance terms in the formulas costs at most $O(q^2 q^{-14})$, since $K$ is comparable to $r^2$.

**Near coincidence.** Let $M=\log(10+b)$. At zero the four double levels of $D$ are $+M,+m,-m,-M$, respectively lower antisymmetric, upper symmetric, lower symmetric and upper antisymmetric in the two sites. By [Fock §3](../../relay-2027-01-02/Draft-R566/Fock.md) they continue as $+E_2,+E_1,-E_1,-E_2$, with $E_1=m+O(r^2)$ and $E_2=M+O(r^2)$. Take smooth orthonormal frames by projecting the zero-angle frames and orthonormalizing within each separated level. Write all coordinates in these frames.

On the lower input columns, use first the lower antisymmetric pair and then the lower symmetric pair. The $+E_2$ row on the first pair is $I+O(r)$ and on the second is $O(r)$. Eliminate the latter exactly by subtracting an $O(r)$ multiple of the first. On the resulting second pair, the $+E_1,-E_1$ rows are

$$
 X=-\frac{i\sum_i\theta_iG_i}{1-b^2}+O(r^2),\qquad Y=I+O(r).
$$

Here $G_i$ are the five spin tables in the convention of [layer.py](../../relay-2027-01-02/Draft-R569/layer.py). To see the first variation, the symmetric upper-to-lower block of the change in $T$ is $-i b^{-1}\sum_i\theta_iG_i$ to first order, from $-B^{-1}C$. The zero-order eigenvalue difference is $b^{-1}-b$. Differentiating the eigenvector equation and projecting onto the other level divides by this difference. The eliminated columns affect this row only at second order.

After propagation the first pair spans the fast positive level up to $O(\exp(-(E_2-E_1)L/2))$. On the second pair dropping the fast negative component costs the same because $Y$ stays invertible. These statements follow by rescaling the first pair by $e^{-E_2L/2}$ and the second by $e^{E_1L/2}$, leaving disjoint leading rows with minimum singular values bounded below. The error is $O(q^{-60})$ in this region. The remaining slow subspace is the graph with upper over lower matrix $e^{E_1L}XY^{-1}$.

To leading order this matrix is
$Z=-i b^{-L}\sum_i\theta_iG_i/(1-b^2)$. Its two singular values are identical. Indeed the simplex spin identity for real coefficients gives

$$
 Z^\dagger Z=\frac{5\sum_i\theta_i^2-(\sum_i\theta_i)^2}
                  {4(1-b^2)^2 b^{2L}}I .
$$

The numerator is $K+O(r^4)$. For $r>0$, replace $Z$ by $\sqrt{p_{ac}}$ times its unitary polar factor. The error from the exact slow graph matrix is $O((r+Lr^2)\sqrt{p_{ac}})$. The corresponding subspace error is only $O(r+Lr^2)$, because the reference graph columns have minimum singular value $\sqrt{1+p_{ac}}$ and one can approximate each normalized graph vector with the same lower component. At $r=0$ the graph is exactly zero. Together the near-block subspace errors are $O(q^{-10})$ in Frobenius norm. Replacing $E_1$ by $m$ in those frames costs $O(q q^{-22})$ in generator Frobenius norm. This too suffices through the stated time window.

Each slow pair now consists of two independent occupied columns, each having probabilities $p/(1+p),1/(1+p)$ on levels $+m,-m$. Each column gives squared return $1-w\sin^2(mt)$ and variance $m^2w$. The fast occupied level contributes only a phase. Multiplication and addition respectively prove the two formulas.

## 4. One mark launches a lasting relative reference

On the paired identity line of [Site §1](../../relay-2027-01-02/Draft-R570/Site.md), the lower hand is full and the upper empty in both boundary and midpoint. This pattern is stationary for every tuple. If a hand swap is supplied on spin one at site A on that line, one upper particle starts at A. The upper transfer there is $B_0^{-1}$, where the two site eigenvalues of $B_0$ are $b,10+b$. Therefore

$$
 \Pr(A\text{ upper, spin one at }t)=
 \cos^2(\omega t/2),\qquad \omega=\log((10+b)/b).
$$

This exact free oscillation has no size-dependent decay. It is possible to compare two such launches without an external phase at readout. Use the other spin for a second launch. In the sector of one upper traveller per spin, identify the two site spaces by fixing the order of the spin creation operators. The projector onto the antisymmetric vector of those two site spaces commutes with their common evolution $U_\mathrm{site}\otimes U_\mathrm{site}$. Extend it by zero on other upper spin counts and by identity on the remaining modes. For ages $t_1,t_2$ it reads

$$
 \frac{1-|\langle U_\mathrm{site}(t_1)A,U_\mathrm{site}(t_2)A\rangle|^2}{2}
 =\tfrac12\sin^2(\omega(t_1-t_2)/2).
$$

It measures relative phase with a sign and winding ambiguity. The line must be addressable, the two launches have to occur and the comparison uses both sites. Any observable commuting with the whole evolution has constant expectation on a single unmodified orbit. The comparison works because the relative delay was encoded in the preparation. Free evolution alone supplies no writing interaction between this decoupled line and the remaining records.

## 5. What the check covers

Run `python timecheck.py` with NumPy. The script sums all 70 four-particle exterior weights per eight-mode block independently of the slow-graph formula, including odd $L$. It tests the boundary on cyclic lists $x_a=2\pi a(1,\ell,\ell^2,\ell^3)/q$, $q=\ell^4+1$, with each difference repeated $q$ times. These deterministic lists tend to Haar measure since every fixed nonzero integer frequency eventually gives a nonzero polynomial of absolute value below $q$. The final check evolves both marked spins through common time shifts. These computations test finite formulas and convergence examples. They establish neither the probability of close pairs in the full ensemble nor a physical identification of the layer time.
