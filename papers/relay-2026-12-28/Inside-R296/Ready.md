# How much imperfect preparation can hide four returns?

Daniel John Murray · Bounded Observer · R296 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](ready.py) · [Results](ready.txt)

A detector would accept the fresh preparation with probability at least $1-\epsilon$ at zero delay. Instead of inspecting it then, choose one of the four delays $1,3/2,2,3$ privately and ask once. The system evolves with a static Hermitian generator. Its occupied energy interval has width at most $2\pi$ in radians per unit delay.

**The four return probabilities can all be zero if and only if $`\epsilon\ge\epsilon_*`$, with $`\epsilon_*`$ about 3.991951073%.** Below this threshold there is a positive, sharp floor on the pooled return probability. The optimal draw proportions change with the tolerance. The same five occupied energies suffice for the worst case at each tolerance, with their locations and amplitudes adjusted as below.

## What is being optimized

Let $P$ be the same orthogonal return projector at every delay. For density matrix $\rho$ write

$$
p_j=\mathrm{Tr}(P e^{-ijK}\rho e^{ijK}),\qquad p_0\ge1-\epsilon.
$$

There is no measurement at zero on the tested runs. We assume its probability bound separately. We maximize the guaranteed value of $\sum_j w_j p_j$ over probability vectors $w$ on the four delays. The adversary can choose any finite dimension, generator, state and projector satisfying the premises. We also obtain the smallest possible $\max_j p_j$. The two values coincide here.

The result applies conditionally on the past. The preparation may change on each fresh trial if the premises hold on that trial and the choice of delay still has the specified law after conditioning on the device's information. Each trial must admit the same state, evolution and detector for all four possible choices on that trial. For a fixed number of runs, a conditional lower bound $f$ on the chance of a return bounds the lower count tail by the corresponding binomial tail with parameter $f$. One can couple the conditional return bits to fresh uniform numbers, with each bit at least the indicator that its number is below $f$. The extremal device can repeat independently.

## The sharp curve

Let $t_0\simeq0.0436043672$ be the unique zero of $9t^3+47t^2-25t+1$ in $(0,0.1)$. For $0\le t\le t_0$ take

$$
u_0=\frac{t}{1-t},\qquad u_0\le u\le0.06,\qquad
v=\sqrt{1-u^2},\quad x=\sqrt{(1+u)/2},\quad z=x+i\sqrt{1-x^2}.
$$

In particular $z^2=u+iv$. Define a real mass and two complex masses by

$$
\gamma=\frac{1+(1-4u)t}{4(1-u)},\qquad
R=\frac{(1+2u)t-1}{2v^2},\qquad B=z^{-4}(R+i t/v),
$$

$$
A=\frac{1+t}{4(1+u)}+i\left(-t-\gamma-Rx-\frac{t}{2x}\right).
$$

Use the unique minimizing $u$ in

$$
L(t)=\min_{u_0\le u\le0.06}\left(\gamma+|A|+|B|\right).
$$

The solution, parametrized from worst to perfect preparation, is

$$
\boxed{\quad \epsilon=1-L(t)^{-2},\qquad
\max_w\min_{\rm devices}\sum_j w_j p_j
=\min_{\rm devices}\max_j p_j
=\frac{t^2}{L(t)^2}.\quad}
$$

$L$ decreases continuously from approximately $1.0205779429$ to $1$. Above the failure threshold $1-L(0)^{-2}$ keep the zero-return example at $t=0$. The prescription for the optimizing $w$ is given below.

## How a preparation error becomes a complex weight

Purify the input to a unit vector $\psi$, extending the generator and projector by identities on the reference. Write $\phi=P\psi/\sqrt{p_0}$ when $p_0>0$. Subtract the midpoint of the occupied energy interval. For each spectral projection $\Pi_E$ set $\mu_E=\langle\phi,\Pi_E\psi\rangle$ and $Z_E=e^{-iE/2}$. These points lie on the closed right semicircle. Cauchy–Schwarz gives

$$
\sum_E|\mu_E|\le1,\qquad \sum_E\mu_E=\sqrt{p_0},\qquad
\left|\sum_E \mu_E Z_E^{2j}\right|^2\le p_j .
$$

Conversely, put a complex mass $m_i$ at each of finitely many points on this semicircle, with $\sum_i |m_i|=1$. Choose the diagonal energies $-2\arg Z_i$, amplitudes $\psi_i=\sqrt{|m_i|}$ and $\phi_i=\sqrt{|m_i|}e^{-i\arg m_i}$ on nonzero entries. Take $P$ to be the ray of $\phi$. The displayed probability inequalities are then equalities, with $p_0=|\sum_i m_i|^2$. This also explains why treating the preparation error as a classical fraction of spoiled runs would miss allowed coherent errors.

Use the following unnormalized measure. Put $\gamma$ at $1$, $A/2$ at $i$, $B/2$ at $z$, and the conjugate masses at the conjugate points. Its real moments are

$$
M_n=\gamma+\Re(A i^n+Bz^n),\qquad
(M_0,M_2,M_3,M_4,M_6)=(1,t,-t,t,-t).
$$

These identities follow by substitution using $z^2=u+iv$. One way to derive the formulas is to interpolate the four even moments on $1,-1,z^2,\bar z^2$. They fix $\gamma,\Re A,B$. The remaining moment fixes $\Im A$. Dividing by $L(t)$ at the minimizing $u$ gives the announced initial probability and all four returns equal to $(t/L(t))^2$.

## The certificate and the draw proportions

First take $`t<t_0`$. The minimizing point is interior with $\Im A,\Im B>0$, as proved below. Interpolate a real-coefficient polynomial

$$
H(Z)=h_0+h_2 Z^2+h_3 Z^3+h_4 Z^4+h_6 Z^6
$$

by $H(1)=1$, $H(i)=\bar A/|A|$, $H(z)=\bar B/|B|$. The conjugate values follow automatically. Write $A=a+i e$, $B=j+i f$, and set

$$
h_3=e/|A|,\qquad S=(1-a/|A|-h_3)/2,\qquad
C=(1+a/|A|-h_3)/2.
$$

The other coefficients are

$$
h_0=\frac{C+uS+xh_3-R/|B|}{2v^2},\quad
h_6=u h_0+\frac S2+\frac{h_3}{4x}-\frac{t}{2v^2|B|},\quad
h_2=S-h_6,\quad h_4=C-h_0 .
$$

They have signs $h_0>0,h_2<0,h_3>0,h_4<0,h_6>0$. We check these below. Put $D=|h_2|+|h_3|+|h_4|+|h_6|$. Integrating $H$ against the unnormalized five masses gives

$$
h_0-tD=L(t).
$$

Here is the key restriction on the entire semicircle. For $y=\cos\theta$, $Q(y)=1-|H(e^{i\theta})|^2$ is a real polynomial of degree at most six. It vanishes at $0,x,1$. It has a double zero at $x$. To see this, keep $H$ fixed and differentiate the five-mass integral with respect to $u$ at the minimizing point. The integral is constant since all five moments are fixed. The contribution from varying the masses alone is $(\gamma+|A|+|B|)'=0$ by interpolation and stationarity. The moving nodes therefore give $`\Re(B\,dH(z)/du)=0`$. Since $B=|B|\overline{H(z)}$ and $dx/du\ne0$, this gives $Q'(x)=0$.

It follows that

$$
Q(y)=y(1-y)(y-x)^2(\alpha y^2+\beta y+\xi).
$$

Degrees six, five and one give

$$
\alpha=64h_0h_6,\qquad \beta=(1+2x)\alpha,\qquad
\xi=-2h_3\big[h_2+h_4-3(h_0+h_6)\big]/x^2.
$$

There is no harmonic of order five among the exponent differences. All three coefficients are positive. Hence $|H|\le1$ on the whole semicircle, with equality only at the five nodes.

For any device with $\sqrt{p_0}\ge1/L(t)$ the complex-weight inequalities now imply

$$
\sum_{n=2,3,4,6}|h_n|\sqrt{p_{n/2}}
\ge h_0\sqrt{p_0}-1\ge tD/L(t).
$$

Draw the delays with probabilities $w_{n/2}=|h_n|/D$. Weighted Cauchy–Schwarz proves the lower bound on the pool. The equal-return construction proves optimality against every draw law.

## Verifying the interior solution and signs

The following elementary bounds justify the certificate over the full parameter range. All terminating decimals in the inequalities are rational bounds. Throughout $0\le u\le0.06$, $0\le t\le0.044$,

```math
0.707<x<0.729,\quad v>0.998,\quad
0.235<a<0.262,\quad \gamma<0.279,\quad
j=1-\gamma-a>0.459,\quad |B|<0.51 .
```

In the minimization interval $f=(u-(1+u)t)/v\ge0$. For differentiation with respect to $u$ define $r_A=e/(|A|+a)$ and $r_B=f/(|B|+j)$. Then

$$
(\gamma+|A|+|B|)'=
\frac{e}{|A|}(e'-r_A a')+\frac{f}{|B|}(f'-r_B j').
$$

We have $0\le r_B<1.1u$ for $u>0$, with equality to zero at $u=0$ when admitted. Since $f'\ge0.956$ and $j'\le0.262$, $f'-r_B j'>0.938$. Also

$$
e'=-\frac{1-3t}{4(1-u)^2}-\frac{tx}{v^2}
+[1-(1+2u)t]\left(\frac1{8xv^2}+\frac{xu}{v^4}\right)+\frac{t}{8x^3}.
$$

Using $(1-u)^{-2}\ge1+2u$, $1/(8xv^2)<0.178$, $x/v^4<0.735$ and $-x/v^2+1/(8x^3)<-0.35$ gives

```math
-0.16<e'\le-0.072+0.235u+0.4t+1.5ut<0.
```

The lower bound uses the first two terms greater than $-0.283,-0.033$ and the positive term $[1-(1+2u)t]/(8xv^2)>0.162$. Direct differentiation gives $\partial_t e<-2$, hence $e\le0.104-2t$. When $e\ge0$ we obtain $e'-r_A a'\le e'+e/2<0$.

At $u_0$ one has $f=0$ and

$$
e=-t-\frac{1-5t^2+\sqrt2(1-t)^{3/2}(3t-1)}{4(1-2t)} .
$$

This is positive for $`t<t_0`$ and zero at $t_0$. Squaring the comparison of the positive terms gives the factor $(2t-1)(1+t)(9t^3+47t^2-25t+1)$, and the cubic decreases through its root. Thus the derivative of the objective at the left endpoint is negative for $`t<t_0`$. Wherever $e\le0$ to the right, both terms in the derivative are nonnegative and the second is positive. At $u=0.06$ if $e>0$, the derivative is bounded below by

$$
-\frac{0.16}{0.235}(0.104-2t)+\frac{0.938}{0.51}(0.06-1.06t)>0.
$$

Every minimizer is therefore interior with $e,f>0$ for $`t<t_0`$.

To check the coefficient signs, put $\beta_0=f/|B|$. The interpolation formulas rearrange to

$$
2v^2(h_0-1)=
h_3\left[x(1-x)-(1-u)r_A/2\right]
+\beta_0\left[2uv-(1-2u^2)r_B\right],
$$

$$
h_6=u(h_0-1)+\frac{1/x-1+r_A}{4}h_3
+\left(u r_B+\frac{1-2u^2}{2v}\right)\beta_0 .
$$

Here $r_A<0.23$ and $x(1-x)>0.19$. The two displays give $h_0>1$ and $h_6>0$. Also $S=-(1-r_A)h_3/2<0$ and $C<1$, giving the other signs.

## Endpoints and uniqueness

At any stationary point with these signs the certificate forces every minimizing measure to live on its five contact nodes. Another minimizing parameter would use a different interior pair with nonzero mass, which is impossible. This also proves uniqueness of the stationary point in the interval for $`t<t_0`$. The minimum is continuous by compactness after linear rescaling of its interval. If $`t<t'<t_0`$, integrate the certificate at $t'$ against the masses at $t$. It gives $L(t)\ge L(t')+(t'-t)D(t')>L(t')$. At $t=t_0$, $u=u_0$ gives positive real masses and $L=1$. Any other $u$ has $f>0$ and larger total variation. For $`t<t_0`$, $L>1$ since the interior masses have nonzero imaginary parts.

For perfect preparation take a limiting vector of the draw proportions as $t$ increases to $t_0$. Compactness guarantees a subsequential limit, and the guarantee passes to it by continuity. To compute it, put $`u_*=t_0/(1-t_0)`$ and $`x_*=\sqrt{(1+u_*)/2}`$. The nonnegative polynomial $(1-\Re H)/D$ on the semicircle has constant term in its cosine expansion between $-t_0$ and $-t$. The upper bound follows from $h_0=L+tD$, and the lower by integrating against the perfect-preparation masses. In the limit its mean on those masses vanishes, so it is zero at $`y=0,x_*,1`$ with derivative zero at $`x_*`$. Its even part is a cubic in $2y^2-1$ and the sole odd term is a multiple of $4y^3-3y$. The odd coefficient cannot vanish, since the cubic would then have four zeros counting multiplicity and all normalized coefficients would vanish. Thus the four interpolation conditions fix the limiting polynomial up to scale. With

```math
s=\frac3{4x_*}+\frac1{4(1+x_*)},\qquad
d_*=-\frac{3/x_*^2+1/(1+x_*)^2}{16x_*},
```

the positive weights proportional to

```math
\left(\frac12-\frac{d_*}{4},\ 1,\ \frac{s-u_*d_*}{2},\ -\frac{d_*}{4}\right)
```

satisfy those conditions by substitution with the coefficient signs of $1-\Re H$. This avoids dividing by zero at the endpoint.

At the other endpoint, $t=0$, the minimized expression in terms of $x$ simplifies to

$$
\frac{1}{4x^2(1-x^2)}
+\frac{\sqrt{1+(x/(1+x))^2}-1}{8x^2}.
$$

Its stationary point is between $0.7086863067690$ and $0.7086863067691$. The [calculation](ready.py) checks the derivative signs there and bounds the failure threshold by rational arithmetic. At four population zeros the certificate gives $h_0\sqrt{p_0}\le1$, with $h_0=L(0)$. The five-level construction attains equality.

## Limited timing privacy

Suppose a private draw survives with conditional probability at least $\eta$ on each trial. The preparation guarantee must also hold conditional on the private flag. Only leaked trials allow preparation tailored to the delay. On private runs the specified delay distribution is independent of the device as above. On the other runs the device can know both the leak flag and the delay before preparing the state. Then the sharp floor is exactly $\eta$ times the private floor. For attainment use the extremal preparation on the private runs. For each revealed delay $j$ use a separate two-level block with energies $\pm\pi/(2j)$, an equal superposition and its own ray detector. Its initial return is one and its return at $j$ is zero. The direct sum of the five-level and four two-level blocks uses one fixed generator and one projector, with all energies in $[-\pi,\pi]$. The adversary can even preserve the nominal draw frequencies. A bound on the marginal delay histogram alone gives no privacy guarantee.

These are ideal population results. They do not establish a spectral bound or the preparation guarantee for an actual device. An observed absence of counts is not a population zero. Extra interventions, drift within a run or selective loss can invalidate the test.
