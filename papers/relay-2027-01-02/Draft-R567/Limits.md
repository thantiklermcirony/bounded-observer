# How many coherent door calls can resolve a missing fluctuation?

**R567 · Statistical lower bounds · Written proof for review**  
[Five-door force](../Draft-R566/Fluctuations.md) · [Gaussian comparison](Matrix.md) · [Exact finite checks](limits.py) · [Transcript](limits.txt)

A static picture of the five operations can be extremely accurate and still miss the measured force. Even with inverse routes, coherent choices, unrestricted local storage and adaptive controls, distinguishing the equilibrium variance from a suppressed variance requires many uses of the same unknown doors. We give one explicit **coupled alternative to equilibrium**. Neither the construction nor the bound asserts that the alternative arises spontaneously.

## 1. Experiment and bound

Adopt the [R566 polynomial example](../Draft-R566/Polynomial.md) and the notation of the [force theorem](../Draft-R566/Fluctuations.md). Thus $\beta=q^{96}$, $b=3/4$, $B=\log_{1/b}\beta$, $L=\lfloor 3B/16\rfloor$, $m$ is the certified growing word scale, $a=m^{-1/10}$ and $t=\lfloor m^{1/3}\rfloor$. One five-tuple $U$ is drawn and held fixed. Use all five tangent coordinates. Fix smooth compactly supported vector tests with $f(-p)=\overline{f(p)}$. The target is

```math
 V_q(f,U)=\frac{\mathrm{tr}\, M_f(U)^2}{q(q+1)},\qquad
 V(f)=\int f(p)^\dagger\frac{I-pp^T/|p|^2}{|p|^2} f(p)\,\frac{d^4p}{(2\pi)^4}.
```

For **any fixed finite collection** of tests, there is a common alternative probability law, the image of equilibrium under an explicit map $U\mapsto U'$, with the following coupled properties as $q\to\infty$.

* $V_q(f,U)\to V(f)$ and $V_q(f,U')\to0$ in probability for every test in the collection.
* Except on a set of probability tending to zero, $`\max_i\|U_i-U'_i\|_{\rm op}\le C a\sqrt{q/\beta}`$, with $C$ independent of $q$.
* The two lists have the same commuting approximation within the order of the original error, the same Fourier control on that approximation and the same order of low-action upper bound. These conditions alone do not determine the measured variance.

One query applies one selected fundamental door or inverse. We allow a coherent choice of index, direction, or idle branch, with fixed controls independent of the realized tuple. Count each factor of a parallel application. For equal prior chances of the two laws, any fixed nonzero advantage in deciding which law supplied the unknown doors needs

```math
 N=\Omega\!\left(\frac1a\sqrt{\frac{\beta}{q}}\right).
```

The same order holds for uniformly reliable estimation with fixed additive accuracy smaller than $V(f)/2$ for one test with $V(f)>0$, across these alternatives. The bound is on access to the doors, even if every other gate is free. Applying a channel $
homapsto U
ho U^dagger$ or a relative door costs a constant number of fundamental queries. A coherent paired unitary $Uotimesar U$ is a separate access assumption. Its distance for two inputs is at most twice their operator distance by telescoping, or four times for relative pairs. Thus the same lower order applies directly, with no conversion of unknown unitaries to their complex conjugates assumed. An oracle that returns an exact real-valued trace, a supplied classical description of the matrices or a free tuple-dependent initial state changes the question.

**Scope.** If equilibrium is guaranteed and only limiting accuracy in probability is required, one can announce the predicted variance with zero queries. That would not test the mechanism. Our lower bound is for distinguishing the laws or estimating the actual statistic across the two possibilities. The perturbed doors need not commute exactly.

## 2. Two facts about the force

Write $R$ for the vector of ten triangle differences in [R566](../Draft-R566/Curvature.md), using real Frobenius metrics, so $`S=\|R\|_F^2/2`$. Write $D=dR$ in left tangent coordinates, $`H=D^*D`$ and $`Y_f=\sqrt{J_A}\,O^T C_t\Phi_a(f)/(2a)`$ for the map from one Hermitian probe into the five tangents. Thus

```math
 M_f=\sqrt\beta\,Y_f^*D^*R.
```

Here $H$ is the squared derivative. It agrees with the ring Hessian at commuting tuples. All maps $D,H,Y_f$ and their first derivatives in left coordinates have norm at most $P_m$, denoting a fixed polynomial in $m$ allowed to change between estimates. Indeed only bounded-length triangle products and polynomial-length words with polynomially bounded absolute coefficient sums occur. Use the Frobenius norm for the input tangent of a derivative and the operator norm for all unitary factors.

We use the joint comparison in [Matrix §2](Matrix.md). In bounded Lipschitz expectations, the finite family of $M_h/\sqrt q$ may be replaced by

```math
 G_h=q^{-1/2}Y_h^*D^*Z
```

with a **common** independent real standard Gaussian $Z$ in the residual space. The quantitative estimate there allows Lipschitz constants at most $q^3$ in the family and the doors. The controls in a test of the Gaussian comparison may depend on $U$. On the good event we may move the coefficients of these Gaussian matrices to the commuting approximation. If the relative doors are within $\epsilon=O(q^3 B^{1/4}\beta^{-1/4})$, keep the original fifth door and restore it on the right of every approximating relative door. The expected Frobenius change in each proxy conditional on that tuple is bounded by $P_m\epsilon\sqrt q=o(1)$ by $`\mathbb E\|Z\|_F=O(q)`$. We use this replacement after applying the comparison.

**A sufficient spectral bound.** We need only that $`\|M_h\|_{\rm op}\le C_h\sqrt q`$ with probability tending to one. The following short proof also covers tests supported at the origin. In the commuting basis a pair of labels separated by angles $\theta$ has $k=A\theta$, $K=25(1-\lambda)$ and $K\asymp |k|^2$ near zero. By [the ring calculation](../Draft-R566/Gauge.md) the variance operator of $G_h$ in this pair sector is bounded by

```math
 \frac{C}{q a^2}|\widehat h_m(\theta)|^2\,K\min(t,K^{-1})^2,
```

where $\widehat h_m$ denotes the truncated test symbol, and the bound at $K=0$ is zero. At angular momentum $k=ap$ the symbol agrees with $h(p)$ up to errors smaller than any inverse power of $m$. It is uniform on the centered torus with the compactly supported scaled test continued periodically. Outside $|k|\le C_h a$, the variance is therefore at most $1/q$ eventually. A fixed centered angular region can be used throughout since only a shrinking neighborhood of zero matters.

Within that support use dyadic shells of outer radius $ar$ down to $ar_0=1/\sqrt t$, followed by one ball of comparable radius. Here $r_0=1/(a\sqrt t)\to0$. For each shell the variance bound is $C/(q a^4 r^2)$, which also holds for the inner ball at $r=r_0$. Cover the four-angle torus by cubes of side comparable to $ar$. Every cube contains at most $Cq a^4 r^4$ labels. To see this, majorize its indicator by a translate of a fixed smooth bump scaled to that side. Its Fourier coefficients have uniformly bounded absolute sum, and the omitted tail above $2m$ decays faster than any power of $m$ since $mar\gtrsim m/\sqrt t$. The empirical Fourier hypothesis on the retained nonconstant coefficients in the [paper](../Draft-R566/paper/SharedPole.pdf) leaves just the integral, of order $(ar)^4$, plus smaller errors. This works simultaneously for every translate.

Keep only entries belonging to the shell. Each cube has a bounded number of possible neighboring cubes by the support condition, and the same is true in the reverse direction. For each such rectangular block use $1/4$ nets on its two complex unit spheres. A maximal separated set in complex dimension $n$ has at most $9^{2n}$ points by disjoint balls. The norm is at most twice the maximum absolute matrix element on the nets, by approximation in both arguments. For fixed net vectors the real and imaginary parts are Gaussian with variances bounded by the sector bound, since the masked rank-one test has Frobenius norm at most one. A Gaussian tail bound and a union bound give block norm at most $C' r$ except with probability $\exp[-c q a^4 r^4]$, with sufficiently large $C'$. There are only polynomially many blocks in $m$, and $q a^4 r_0^4=q/t^2$. The bounded neighbor count gives the same order for the whole shell by Cauchy–Schwarz on block rows and columns. The exterior part uses one full block with variance bound $1/q$ and norm $O(1)$. Summing the geometric series in $r$ bounds the full norm by a fixed constant. The Lipschitz comparison with a clipped excess above that constant transfers this estimate to the actual scaled force with an extra unit of slack. This argument requires no sharp asymptotic edge estimate.

## 3. Removing the measured modes

Take any real even smooth compactly supported scalar $\varphi$ and $g_j=\varphi e_j$ for $1\le j\le4$. For the stated deletion choose $\varphi=1$ on the supports of all tests. Collect the four force matrices in a column $\mathbf M$. Define

```math
 Y=-\frac{a}{2\sqrt{J_A\beta}}O^T\mathbf M,\qquad
 U'_i=e^{iY_i}U_i.
```

This is a mathematical coupling of two input distributions. An observer need not compute the map. Simultaneous changes of site bases rotate the left-frame forces by conjugation. The map transports these basis changes to the outputs. Independent scalar phases on individual doors leave the forces unchanged. Thus one can also use a common random choice of frames or door phases in the coupling.

By §2, $`\max_i\|Y_i\|_{\rm op}\le C a\sqrt{q/\beta}`$ and $`\|Y\|_F\le C a q/\sqrt\beta`$ with high probability. These bounds imply the asserted door distance and preserve the commuting and Fourier guarantees. Since $`\|D\|`$ is uniformly bounded, the new $`\|R\|_F`$ is at most the old one plus $O(aq/\sqrt\beta)$. This preserves the order $O(q^2B/\beta)$ for the low-action bound.

Taylor expansion along the five changes gives

```math
 M_f(U')=M_f(U)-
 \frac{a}{2\sqrt{J_A}}Y_f^* H O^T\mathbf M+o_{\mathbb P}(1)
```

in Frobenius norm. Indeed $R$ changes by $`D Y+O(\|Y\|_F^2)`$, and $`Y_f^*D^*`$ changes in norm by $`O(P_m\|Y\|_F)`$. After scaling by $\sqrt\beta$ the total remainder is at most $`C P_m\sqrt\beta\,\|Y\|_F(\|Y\|_F+\|R\|_F)`$, tending to zero on the high-probability event above.

**Transfer to a common Gaussian.** Subtract $M_{(1-\varphi)f}(U)$ from the leading expression, divide by $\sqrt q$, then test with $`x\mapsto\min(1,\|x\|_F/\sqrt q)`$. Before applying the test, project each scaled input force onto the Frobenius ball of radius $q$ by nearest-point projection. This changes the answer with vanishing probability by §2 and the same Gaussian bounds. The resulting bounded test is Lipschitz in its scaled inputs and in $U$ with constants at most $q^3$ for large $q$, since all coefficient norms and first derivatives are at most $P_m$, and projection is contractive. The comparison in §2 applies. After comparison every coefficient, including $H$ and $`Y_f^*`$ in the displayed formula, may be evaluated on the commuting approximation by the same $P_m\epsilon$ estimate. The resulting total change in this bounded expectation tends to zero.

At a commuting tuple, in each pair sector $H$ is $K$ times the projection off the two gauge directions, and $`H D^*=K D^*`$ including $K=0$. Also $`O^T O D^*=D^*`$. Write $c_t=4(1-\lambda^t)/K$, continuously extended to $K=0$. In the common Gaussian expression the change term therefore acts on $G_f$ by the scalar

```math
 \frac14 c_t K\,\overline{\widehat\varphi_m(\theta)}
 =(1-\lambda^t)\overline{\widehat\varphi_m(\theta)}.
```

The bar occurs because the filters are adjointed. All remaining test truncation errors, including those for products, are smaller than any inverse power of $m$. Polynomial coefficient bounds make their contribution to the expected Frobenius norm divided by $\sqrt q$ vanish. What remains after subtraction is the Gaussian for the test $\varphi f$ multiplied by $\lambda^t$ in each sector.

Its expected squared Frobenius norm divided by $q$ tends to zero. This is precisely the commuting normalized trace in [Gauge §2](../Draft-R566/Gauge.md) for the polynomial response tested against $\varphi f$ on both sides, with one extra factor $\lambda^{2t}$. The factor is bounded by one and tends to zero at $k=ap$ for each $p\ne0$ since $ta^2\to\infty$. The same integrable bound $C/|p|^2$ applies on the support. Differentiating the extra factor costs at most $Ct$, so the prior $O(t^2)$ response derivative bound still works because the response has norm $O(t)$. The empirical approximation is thus uniform on the good event. This proves

```math
 q^{-1}\| M_f(U')-M_{(1-\varphi)f}(U)\|_F\ \longrightarrow\ 0
 \qquad\text{in probability}.
```

By R566, the limiting variance on the changed tuple is $V((1-\varphi)f)$. A single smooth change can suppress all the tested modes and retain the limits for tests supported outside its band. Choosing negative $\varphi$ can instead raise the variance on that band. No assertion of equilibrium for the changed law is needed.

## 4. Why coherent access cannot distinguish the alternatives cheaply

For two coupled inputs let $`d=\max_i\|U_i-U'_i\|_{\rm op}`$. A coherent direct sum of the allowed forward and backward calls differs by at most $d$, since inversion preserves this distance. Purify the initial state and retain the intermediate outcomes in ancillary registers. Replace the queries one at a time. Norm preservation and the triangle inequality bound the final vector difference by $Nd$, which also bounds the difference of any acceptance probabilities. Additional fixed channels and randomization cannot increase it. For random inputs average $\min(1,Nd)$ over the coupling. Equal-prior success is therefore at most

$$
 \tfrac12+\tfrac12\mathbb P(\text{exception})+\tfrac12 NC a\sqrt{q/\beta}.
$$

The exception probability vanishes. This proves §1. The resource counts all trials and controls using the same unknown doors. If a protocol has random stopping time and bounded mean call count under the equal-prior mixture, truncate at a sufficiently large constant multiple of that mean. Markov's inequality loses less than half any fixed positive advantage, giving the same order for the mean.

**Exactly commuting alternatives.** A different coupling replaces an equilibrium draw by its actual commuting approximant from R566 and restores the fifth door on the right. A measurable choice is available, for example by taking the first member of a countable dense list of diagonal phases and frames inside slightly enlarged error bounds on the good event. Outside it use an arbitrary fixed commuting relative tuple. The force is then zero. This coupling gives the weaker bound

```math
 N=\Omega\!\left(\frac{\beta^{1/4}}{q^3B^{1/4}}\right)
 =\Omega\!\left(\frac{q^{21}}{B^{1/4}}\right).
```

The larger lower bound of §1 concerns a different discriminator. The suppressed alternative has no obligation to be exactly commuting.

**A stronger exactly commuting control.** For the same equilibrium law one can also choose an exactly commuting relative tuple giving the improved query bound

```math
 N=\Omega\!\left(\frac{\beta^{1/4}}{q^{15/16} B^{1/4}}\right)
 =\Omega\!\left(\frac{q^{369/16}}{B^{1/4}}\right).
```

Let $\kappa$ be the largest Frobenius norm of the six commutators of the four relative unitaries. The triangles containing the fifth door give $\kappa\le\sqrt{2S}$. We show there is a commuting tuple within $O(R)$ in operator norm per door, where

$$
 R=q^{7/16}\sqrt\kappa .
$$

We need only $`0<R<1`$, since zero commutators need no change and operator distances are bounded by two. Use three successive refinements of simultaneous blocks, starting with the whole space. At each stage all remaining doors are unitary, preserve the current blocks and have pair commutators bounded by $\kappa_j$ in Frobenius norm with $\kappa_1=\kappa$. Previous doors have become scalar on each block.

Diagonalize one remaining door $A$ within the blocks. Cut the angle circle into equal cells of length $h$ between $R/2$ and $R$ by taking $\lceil 2\pi/R\rceil$ cells. Use one uniformly random rotation of this grid. Forbid cuts inside consecutive eigenangle gaps shorter than $h/(4q)$ within any one block, including gaps across the angle origin. The total probability of these cut events is at most $1/4$, since there are at most $q$ gaps across all blocks. Ties have zero gap, and hitting an endpoint has probability zero.

On the allowed event two angles in one block at shorter arc distance $`d<h/(4q)`$ remain together. Without conditioning their separation probability is at most $\min(1,d/h)$. Thus for every pair in a block the conditional probability is at most $Cq d^2/h^2$, using the zero probability for the smallest $d$. Chord length is at least $2d/\pi$. If $\Pi$ retains only entries within the refined blocks, the conditional expected squared Frobenius norm removed from another remaining door $V$ is at most

```math
 C q\,\|[A,V]\|_F^2/R^2.
```

This follows entry by entry in the eigenbasis of $A$. Sum over the at most three other doors. Some allowed grid makes every discarded part $E=V-\Pi V$ have Frobenius norm at most $`\rho_j=C\sqrt q\,\kappa_j/R`$. Replace $A$ by the scalar middle phase on each refined block at operator cost at most $R$. Put $T=\Pi V$. Its unitary polar completion $P$ chosen within each block satisfies

```math
 \|P-T\|_F\le\mathrm{tr}(I-T^\dagger T)=\|E\|_F^2.
```

Indeed each singular value $s$ lies in $[0,1]$ and $1-s\le1-s^2$. Moreover $[T_1,T_2]=\Pi[V_1,V_2]-\Pi[E_1,E_2]$ since mixed products have zero compression. Replacing the retained contractions by the polar unitaries therefore permits

$$
 \kappa_{j+1}\le\kappa_j+C\rho_j^2.
$$

The three stages give $\kappa_j=O(\kappa q^{u_j})$ with $u_j=0,1/8,3/8$, respectively. The corresponding $\rho_j$ are bounded by constants times $\sqrt\kappa$ times $q^{1/16},q^{3/16},q^{7/16}$. Thus every correction is $O(R)$ in operator norm, including polar corrections. After three stages the fourth unitary commutes with all previously fixed scalars. This proves the approximation.

On the low-action event $\kappa=O(q\sqrt{B/\beta})$, hence $R=O(q^{15/16} B^{1/4}\beta^{-1/4})$. Select commuting approximants measurably as before with a deterministic enlarged radius on this event. The low Fourier estimates persist since the original and new commuting tuples are within $O(\epsilon+R)$ in operator norm. On the tested box their normalized word traces differ by $O(m(\epsilon+R))$ by telescoping. Summing the squared errors over the box costs only $O(m^6(\epsilon+R)^2)$, smaller than any fixed negative exponential in $m=O(\log\log q)$. Applying the same query comparison proves the improved bound. Neither commuting comparison claims optimality.

## 5. An elementary finite subfamily with a matching experiment

For $q=2r$ take $U_1=e^{i\theta X}\otimes I_r$, $U_2=iZ\otimes I_r$ with Pauli matrices $X,Z$, and three identities. Use the constant filter from [R566 §6](../Draft-R566/Fluctuations.md), $O^Tf=e_1-e_3$, omitting $\sqrt{J_A}/a$ there. This finite illustration makes no assumption of phase uniformity. Put $c=(1-(9/25)^t)/4$. Directly,

```math
 M=4c\sqrt\beta\,\sin(2\theta)\,X\otimes I_r,\qquad
 \frac{\mathrm{tr}\, M^2}{q(q+1)}
  =\frac{16c^2\beta\sin^2(2\theta)}{q+1}.
```

Indeed invariance under multiplicity rotations and conjugation by $X$ (which changes the second door by an irrelevant sign) forces the traceless $M$ to have this matrix direction. For an $X$ eigenprobe with eigenvalue $+1$ on one block, $W$ multiplies the Pauli component by $9/25$. The shifted angles on doors 1 and 3 have velocities $c/4,-c/4$. Each affected triangle containing door 2 contributes $4\sin^2$ of the remaining angle difference. Their derivatives sum to $4c\sin(2\theta)$, giving the coefficient above.

Compare $\theta=0$ to the small positive solution of $\sin(2\theta)=\sqrt{q+1}/(4c\sqrt\beta)$ as $\beta/q\to\infty$. The statistic changes from zero to one. The distance is $2\sin(\theta/2)\le\theta$, so the lower bound is $\Omega(\sqrt{\beta/q})$. It is attained in order using a balanced commutator route of the first two relative doors. The route acts by $e^{2i\theta X}\otimes I_r$. Compare $n$ repetitions on one branch with an idle branch. Starting the control in the plus state gives minus probability $\sin^2(n\theta)$ for any carrier, also after common basis changes. Take the nearest integer to $\pi/(2\theta)$. This costs $O(\sqrt{\beta/q})$ queries on this promise. To distinguish a prescribed $+1$ eigenprobe reading of one from zero instead, choose $\sin(2\theta)=1/(4c\sqrt\beta)$. The cost is then of order $\sqrt\beta$. Estimating one small component and estimating the trace statistic are different operational goals.

The [finite checks](limits.py) use exact rational Pauli arithmetic for this subfamily and exact rational complex arithmetic for the crucial sector cancellation in §3. They also check the three-stage exponents and conditional cell probabilities in 1,980 finite cases. They do not simulate a growing equilibrium.
