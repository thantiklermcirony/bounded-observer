# The price of recognizing the end

**R524 · Finite reversible detector · Written theorem**  
[Exact checks](latch.py) · [Transcript](latch.txt)

A calculation can take a random number of forward and backward steps. Who knows when it has finished? An observer can put an extra register **inside** the device. Its blank state allows computation. A local transition copies the final answer into a distinct, visibly occupied state. The controller then stays at the end until the reverse transition erases the copy.

This lets the observer have a real answer without scheduling an inspection at the end of a guessed duration. The price appears when we ask for the blank apparatus back.

**Main result.** In the reversible model below, at a fixed forward rate limit and a specified long-run fraction of time showing the answer, the fastest complete cycle uses an unbiased walk up to the display. Bias can accelerate the first answer. Requiring that first answer in mean time linear in the programme length makes the mean time to write and reset at least exponential in that length. Both the exponent and the whole tradeoff curve are sharp, even allowing hidden states, arbitrary branching and internal waiting rooms.

## 1. What the detector does

Use $L$ forward crossings from a single launch state 0 to an answer region $D$. For example $B$ gate crossings take the machine to a computed result, and a separate copy step gives $L=B+1$. The finite controller is a time-homogeneous continuous-time Markov chain. The physical label at programme position $i$ can include hidden microstates. For a given input assume the following.

* The chain is irreducible and obeys detailed balance. Positive weights $w_x$ give symmetric conductances $c_{xy}=w_x Q_{xy}=w_y Q_{yx}$ for transition rates $Q_{xy}$, $x\ne y$.
* There are layers $0,\ldots,L$ with only same-layer or nearest-layer transitions, layer 0 a singleton, layer $L=D$. From any state outside $D$ the **sum** of rates into the next layer is at most $r$. The number of parallel edges cannot buy extra forward rate. Backward and within-layer rates need no such cap.
* While in $D$ the correct answer is readable. On exiting, the copy can be uncomputed. There are no destructive errors in this calculation. The reset is the first return to 0 after a visit to $D$. It restores the launch state and input with no retained output elsewhere. The apparatus keeps running. No rule depends on a first-hit counter, a wall clock or a command to reverse.

One realization uses the same gate on every forward edge of a layer, its inverse on each reverse edge and identity on internal edges. Every walk reaching the same layer then gives the same product. Suppose orthogonal answer labels $y$ are present at the penultimate layer. At the last crossing, controlled by $y$, swap a blank pointer with the distinct pointer label $y$. The reverse crossing applies the same swap and restores the blank. This can be part of an event-driven quantum circuit when rates are independent of the data. A superposition of labels becomes correlated with the pointer. This does not clone an arbitrary quantum state. A further observer that takes a permanent copy or measures coherently stored data irreversibly enlarges the apparatus and changes the reset requirement.

No state that can be entered from outside can be held forever in such a finite irreducible chain. A related obstruction holds for a finite closed unitary step. If a vector stays in a display subspace for every step after some point, the span of its tail is forward invariant and hence invariant under the inverse by finite dimensionality. The initial vector was already in that subspace. Neither obstruction excludes long temporary records.

## 2. The sharp frontier

Start in 0. Let $T$ be the mean time until first entry to $D$, $C$ the mean time until the ensuing reset, **including** the write, and $\pi_D$ the stationary fraction of time in $D$. Require $\pi_D\ge p$ with $`0<p<1`$. This requirement describes long-run availability. It is different from the probability of reaching the end before a fault or the probability of being on display at any particular early time.

For every $0<\rho<1$,

```math
\boxed{
r T + \frac{\rho^L}{1-\rho^L}(1-p)\,r C
\ \ge\ \frac{L}{1-\rho}.
}
```

In particular

$$
r C\ge \frac{L^2}{1-p},\qquad r T > L\quad (L\ge2).
$$

For the frontier point indexed by $\rho$ take one state per layer. On the $L$ pre-display states $i=0,\ldots,L-1$ choose $w_i=\rho^{-i}$ and all forward rates $r$. Set

$$
U=\sum_{i=0}^{L-1}w_i,\qquad w_D=\frac{p}{1-p}U.
$$

Detailed balance chooses all reverse rates. The internal reverse rate is $\rho r$. The last reverse rate is $r w_{L-1}/w_D$. Put $S_L(z)=1+z+\cdots+z^{L-1}$. Then

$$
r T_\rho=\sum_{d=0}^{L-1}(L-d)\rho^d,\qquad
r C_\rho=\frac{S_L(\rho)S_L(1/\rho)}{1-p}.
$$

Equality holds in the boxed formula. For $L\ge2$ the displayed $T_\rho$ increases continuously from $L/r$ to $L(L+1)/(2r)$ as $\rho$ goes from zero to one. For any mean-write deadline in that open interval, solve $T_\rho=$ deadline. The boxed lower bound then proves $C_\rho$ is the least possible mean cycle time. At looser deadlines take $\rho=1$ to attain $L^2/[r(1-p)]$. This is an unbiased walk **through the pre-display layers** with a separately weighted receipt. There is no assertion that the receipt itself is unbiased.

### Why every hidden network pays this cost

Let $M=\sum_x w_x$ and $h_x$ be expected time spent at $x$ before the first display, divided by $w_x$. Thus $h=0$ on $D$, $T=\sum_x w_x h_x$. Integrating the net current up to first entry gives

```math
\sum_y c_{xy}(h_x-h_y)=\mathbf1_{\{x=0\}}\qquad(x\notin D).
```

For the full cycle ending on return to 0 the corresponding net current is zero at every vertex. The occupation divided by weight is therefore constant by the maximum principle. At 0 it equals $h_0$, since after the first display the cycle ends as soon as 0 is touched. Consequently

$$
C=M h_0,\qquad
\sum_{x\notin D} w_x h_0=(1-\pi_D)C\le(1-p)C .
$$

These identities use the actual first entrance and subsequent return. There is no artificial restart from an equilibrium draw in the answer region. For background on the classical connection between resistance and commute time see [Aldous and Fill, section 3.3](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S3.html).

Orient every positive current $j_{xy}=c_{xy}(h_x-h_y)>0$ downhill. The flow is acyclic and carries one unit from 0 to $D$. It splits into paths of total mass one. At each stage follow positive edges to the sink and subtract the least current on that path until no edges remain. Set $\lambda=\rho^L/(1-\rho^L)$ and $v_x=h_x+\lambda h_0$. Then

$$
r[T+\lambda(1-p)C]\ge
\sum_{x\notin D}r w_x v_x
\ge\sum_{\text{forward downhill }x\to y}
j_{xy}\frac{v_x}{v_x-v_y}.
$$

The second step uses the cap on the combined forward rates. The last expression is the path average of sums of positive terms.

On each path keep one forward crossing per layer boundary. For such an edge let $z=\log(v_x/v_y)>0$. All edge drops along the full path sum to $\log((1+\lambda)/\lambda)=-L\log\rho$. The $L$ selected drops have sum at most that. Their cost is the sum of $1/(1-e^{-z})$, a decreasing strictly convex function of $z>0$. Jensen gives at least $L/(1-\rho)$, proving the box. Sending $\rho$ to one after dividing by $\lambda$ gives the cycle bound. Taking $\rho$ small gives $rT\ge L$, strict for $L\ge2$ since the right side grows linearly in $\rho$ from $L$ while the cycle correction is of order $\rho^L$.

In the proposed line all unit current passes through every edge. The drops in $h$ are $1/(r w_i)=\rho^i/r$. This gives the stated $T_\rho,C_\rho$ by summation. With the chosen $\lambda$, the shifted potentials $v_i=\rho^i/[r(1-\rho)]$ have constant ratio, so the Jensen bound is attained. This also shows why the hidden branches cannot improve the optimum.

## 3. A speed penalty and a retention prediction

Fix $a>1$ and require $rT\le aL$. For any fixed $\rho>1-1/a$ below one the box gives

$$
r(1-p)C\ge L\left(\frac1{1-\rho}-a\right)(\rho^{-L}-1).
$$

Conversely, the example with $\rho=1-1/a$ meets the deadline. Its geometric sums give a matching asymptotic exponent,

```math
\lim_{L\to\infty}\frac1L\log\!\left(\inf_{rT\le aL}r(1-p) C\right)
=\log\frac a{a-1}.
```

Thus a downhill bias makes one outward trip cheap by making spontaneous reset expensive. There is no stationary circulation in a detailed-balance controller. A driven reset or consumable fuel can change the result and needs a separate accounting.

On the frontier line the display duration after **each** entry is exponential with rate

$$
\gamma=\frac{r(1-p)}{p S_L(\rho)}.
$$

Its mean is $1/\gamma$. A further independent response with rate $\eta$ beats this first reversal with probability $\eta/(\eta+\gamma)$ under the stated race model. The extra response is a resource. This first-visit probability can be substantially lower than stationary availability. No reaction is needed to create the original occupied register.

## 4. Attaching a physical reader to an unreliable programme

Here is an interface to a separate model of faults **before** receipt. Let the programme finish by arriving from a single last gate $b$ in a buffer $F$ of total weight $W$. The buffer is the penultimate layer. The total incoming conductance is $J=\sum_{f\in F}c_{bf}$. Internal edges of $F$ are arbitrary and reversible. Assume each connected component touches $b$. A writing event runs at rate $\kappa$ everywhere in $F$ and a destructive loss competes at rate $d\ge0$ there. Set $s=\kappa+d>0$. Reverse writing edges may exist after a successful receipt. They are irrelevant to this first event.

Let $g_0$ be the chance of first reaching $F$ safely from launch, $g_b$ the corresponding chance on starting afresh at $b$. Every return to $b$ restores exactly this same competition, with the same state of the controller. A hidden memory of previous visits would invalidate this reduction. The entrance law is $\alpha_f=c_{bf}/J$. If $Y$ is the duration of a visit to $F$ before returning to $b$ with writing and loss switched off, write $\chi=\mathbb E_{\alpha} e^{-sY}$. Summing retries gives

$$
P_{\mathrm{receipt}}=
g_0\frac{\kappa}{s}\frac{1-\chi}{1-g_b\chi}
\ \le\
g_0 \frac{\kappa W}{sW+J(1-g_b)} .
$$

The bound is attained by a single buffer state or a common exit hazard $J/W$ in every buffer state. For $g_b=1$ the duration distribution drops out. When the upstream process can fail, the idealized success probability $g_0$ for merely touching the buffer can overstate the probability of writing the record.

**Proof of the bound.** Let $A$ be the negative of the buffer subgenerator, killed at the exit. It is positive definite and self-adjoint in the weights $w_f$ since its quadratic form is a sum of edge differences squared plus the boundary terms $c_{bf}x_f^2$. We have $`J\alpha_f=w_f(A\mathbf1)_f`$. Thus

$$
\Pr_\alpha(Y>t)=
\langle A\mathbf1,e^{-At}\mathbf1\rangle_w/J
$$

is a convex mixture of exponential survivals. Its mean is $W/J$ by integration. For an exponential of mean $m$, the transform at $s$ is $1/(1+sm)$, convex in $m$. Hence $\chi\ge J/(J+sW)$, giving the result. For a single buffer the same formula remains valid if a finite reverse write rate is used to set the long-run occupancy in the fault-free run.

## 5. A single setting for the whole cycle

For a further conditional calculation, let a **single** setting $`0<u\le1`$ scale every rate on a frontier line by $r=\nu u^a$, with fixed $a,\nu>0$. An independent memory alarm has rate $\chi_0\nu u^{a+1}$ with $\chi_0>0$. This is an added survival test of the type used in R523. The reversible controller continues on its nominal route. A cycle counts as clean only if the alarm has not rung before the full return, so this version also protects the input and the return journey. It does not freeze the displayed copy.

Let $D_c=rC$ and let $s_0$ be the required probability of a clean cycle. The exact clean probability is

$$
s(u)=\prod_i\frac{\mu_i}{\mu_i+\chi_0 u},\qquad
\sum_i\mu_i^{-1}=D_c .
$$

The positive $\mu_i$ are the eigenvalues of the two negative generators divided by $r$, killed at the opposite end for each leg. For the outward leg solve the Laplace-transform first-step equations with boundary value one at the destination. The tridiagonal cofactor from start to destination gives a constant numerator and the killed characteristic determinant as denominator. Normalizing at Laplace parameter zero gives the product. Reverse and repeat, using independence of the return leg at the single display node. This is the standard [birth-and-death passage identity](https://arxiv.org/abs/0707.4042). Only relative rates enter the survival probability.

Using $1+\sum t_i\le\prod(1+t_i)\le e^{\sum t_i}$ gives

$$
e^{-\chi_0 u D_c}\le s(u)\le(1+\chi_0 u D_c)^{-1}.
$$

For a given line the fastest setting satisfying $s(u)\ge s_0$ is one if feasible, otherwise the unique root of $s(u)=s_0$. Over all the frontier lines set $`D_*=L^2/(1-p)`$ and define the optimum nominal mean cycle duration $`C_*`$ at this survival requirement. Then

```math
\frac{D_*}{\nu}\max\left(1,\frac{\chi_0D_*}{1/s_0-1}\right)^a
\le C_*
\le
\frac{D_*}{\nu}\max\left(1,\frac{\chi_0D_*}{-\log s_0}\right)^a .
```

The lower bound uses the necessary survival condition and $`D_c\ge D_*`$. The upper bound uses the unbiased line at the sufficient setting. They agree in leading order as $s_0\to1$. The stationary display fraction $p$ and clean-cycle probability $s_0$ are separate specifications. The survival estimate does not apply unchanged to hidden networks with long rare traps, nonuniform alarm rates or a controller abandoned and restarted at each alarm.

## 6. Distinguishing first arrival from an answer available later

For the frontier line the actual probability of an occupied display at elapsed time $t$ after launch is

```math
P_{0L}(t)=p\,\Pr(X_1+\cdots+X_L\le t),
```

where the $X_i$ are independent exponentials with the nonzero eigenvalues of $-Q$ as rates. The exponentials describe a distribution. They are not extra physical timing devices. To verify it, take the $(0,L)$ entry of $(sI-Q)^{-1}$ by cofactors. Its numerator is the product of forward rates and its denominator $s\prod_i(s+\lambda_i)$. The residue at zero is $p$ by equilibrium convergence. This is precisely the Laplace transform of the displayed probability. Related birth-and-death identities are discussed by [Fill](https://arxiv.org/abs/0707.4042). The endpoint here can reverse after the first visit.

Occupancy thus grows monotonically from zero to $p$ on the line. A requested finite-time probability $`p_0<p`$ can be guaranteed for every time after a sufficient warm-up, for example $t\ge\sum_i\lambda_i^{-1}/(1-p_0/p)$ by Markov's inequality. This last specification requires someone able to impose a delay. The internal copy mechanism does not wait for such a delay.

**Counterexample to generalizing the monotonicity.** Take weights $1,1,1000,8$ on launch 0, two intermediate states $f,g$, and a display. Let the only conductances be 1 from 0 to $f$, $1/1000$ from 0 to $g$, and 1 from $f$ to the display. By time two the probability of being on display exceeds $0.21$. Indeed take the path that moves to $f$ within one unit, then to the display within another unit and stays there through time two. Its probability is at least

$$
\frac{1-e^{-1.001}}{1.001}\frac{1-e^{-2}}{2}e^{-2/8}.
$$

Yet the stationary fraction is only $8/1010$. Hidden states therefore matter when interpreting short runs, even when the full-cycle bound applies.

## 7. Observable contrast and limits

Set $L=12$, $r=1$ and $p=0.95$. The predicted mean times in inverse-rate units are

| Internal reverse to forward rate | Write | Write and reset | One uninterrupted display |
|---:|---:|---:|---:|
| 1 | 78.000 | 2,880.000 | 228.000 |
| 4/5 | 41.374 | 5,048.254 | 88.472 |
| 1/2 | 22.000 | 163,760.010 | 37.991 |

For a test, calibrate the combined forward-rate cap and stable rates first. Record the first copy, the first subsequent reset, and occupation over long runs separately. Repeat with controlled reverse rates, counting incomplete resets as censored observations. A statistically established violation of the boxed bound would challenge the specific joint assumptions. It could mean missing parallel transitions, a driven reset, extra unseen memory, a bypass or the wrong stationary calibration.

The [script](latch.py) solves the finite hitting and return equations by rational elimination, independently of the path bound. It checks the frontier, hidden branches, reader races and a transient counterexample. [Recorded output](latch.txt) is synthetic.

Detailed balance has been assumed. Realizing unequal weights through energies, degeneracies or a particular reservoir requires additional physics. The model presumes a prepared launch state, a stable input, a rate law, and exact undoing on return. It pays for a reset by waiting, and does not pay for preparation of a different input, preservation of an outside copy or irreversible disposal of garbage. It establishes a cost of temporary recognition within reversible kinetics. It cannot derive a universal direction of time.
