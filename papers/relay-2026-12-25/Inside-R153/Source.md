# Can a finite record aim the pulse?

[Main study](README.md) · [Calculation](source.py) · [Transcript](source.txt)

**R153 · Written results under stated assumptions.** An exact continuum of targeted impacts is impossible if all information reaching the pulse source crosses one fixed finite record. This holds even for an ideal massive mirror. There is a sharp resolution cost, a corresponding minimum excess energy and a way to make a prediction with a separated apparatus. A controlled prediction still needs a separate collision to test it.

## 1. The source and the reader are different places to draw the boundary

Let $t$ denote body momentum, $E(t)$ its strictly convex energy and $`L<0<R`$ the two fixed signal slopes. Assume strictly intermediate secant velocities. Write

$$
g=R-L,\qquad X(t)=E(t)-Lt,\qquad Y(t)=E(t)-Rt.
$$

A right-going pulse with momentum $P>0$ reflects into momentum $-Q<0$. With actual initial momentum $i$ and actual final momentum $T$, conservation on this branch gives

$$
X(T)=X(i)+gP,\qquad Y(T)=Y(i)-gQ .
$$

Fix a desired momentum $j$ above all preparations. To hit it requires precisely $`P_*=(X(j)-X(i))/g`$. Because $X$ increases strictly, distinct starts require distinct incoming momenta even with the same target. The source may know $j$ and the entire dispersion law. Its only information about the actual start comes through the record under test, before the impact. The mirror itself subsequently carries its momentum to the collision. If the source can interrogate that mirror without accounting for the reply, the proposed separation has already failed.

We consider a classical mixture of starts and the ordinary momentum probabilities of an incoming channel. It suffices that the reflected distribution on each set of final $X$ values be bounded by the incoming mass mapped to the set by $X(i)+gP$. Loss and transmission are allowed. For an ideal two-channel quantum exchange, in total energy and momentum coordinates the reflected amplitude is the incoming amplitude times a coefficient of modulus at most one. The incoming positive branch is unique since its fixed-total-momentum energy has derivative $R-E'(i)>0$ where differentiable, or by the corresponding strict secant inequality. The outgoing negative branch is unique by the other inequality. Thus integrating squared amplitudes on these sets gives the required bound with no preliminary measurement of $P$. This uses one incident channel, the stated conservation laws and the record bound on the incoming conditional distributions. It does not cover a coherent second input or an initially correlated source and mirror outside that bound. Sharp plane waves are ideal labels. Finite-width distributions are treated below.

## 2. Sharp source resolution

Select $x=X(i)$ uniformly on $[u,u+U]$ with $U>0$. This is a choice of test preparations. For a prescribed $j$, let the conditional incoming law of $P$ be dominated for every $x$ by a common positive measure $\nu$ of total mass $D$.

* With $d$ classical record values take the sum of the $d$ possible output laws. Then $D=d$.
* With a single $d$-dimensional quantum record and independent receiver equipment, pull the source's momentum measurement back to an effect-valued measure $M$. Since $\rho_x\le I$, the probability of any set $B$ is at most $`\mathrm{Tr}\,M(B)`$. This gives $D=d$, even though a rank bound for mean scores would give $d^2$.
* Independent public randomness can be fixed before applying either argument and then averaged. It cannot improve these bounds. A reference initially entangled with the sender changes the quantum bound, as detailed below.

For any measurable set $B$ of final energy coordinates, integrate first over the starts at a fixed pulse momentum. The length of the contributing interval set is at most the length $|B|$. Thus

```math
\Pr(\text{reflect},\,X(T)\in B)
\le \frac1U\int \nu(dp)\int_u^{u+U}{\bf1}_{B}(x+gp)\,dx
\le \frac DU |B| .
```

An exact target has probability zero under this preparation. Even a device that may abstain cannot hit it with positive average probability. On $n$ equally likely distinct sharp starts, the $n$ required singleton pulse sets are disjoint, giving success at most $D/n$. This argument also works for disjoint tolerance windows.

Put $w=U/D$. With $z=X(j)$ and tolerance $\delta$,

```math
\Pr(\text{reflect},\,|X(T)-z|\le\delta)\le\min(1,2\delta/w).
```

If every trial reflects, the mean squared error in $X$ is at least $w^2/12$, by integrating the lower tail bound $\Pr(|X(T)-z|>s)\ge1-2s/w$ from $0$ to $w/2$ against $`2s\,ds`$. The mean squared pulse error is at least $w^2/(12g^2)$. Since $X$ has secants less than $g$, the same latter lower bound applies to mean squared momentum error of the mirror. If the total fraction retained is $\rho>0$, conditional reflected densities are at most $1/(\rho w)$. Replace $w$ by $\rho w$ in conditional lower bounds.

**Attainment for the coordinate and pulse costs.** Assume an ideal reflector and enough branch on either side of $z$. For integer $D$, split the input interval into $D$ equal bins. Send only the bin label. If its left edge is $\ell$, launch $gP=z-w/2-\ell$. This is positive since $z>u+U$. Every bin then produces the same uniform final interval $[z-w/2,z+w/2]$. The construction assumes ideal classical settings and independently adjustable pulse strengths at the receiver. It establishes the optimum in this model. Quantum packets may approach the sharp pulse tuning only as a limit.

**More general communication.** For a finite protocol count all information returning from the initial station to the source. A classical message of alphabet size $d$ costs a factor $d$ in $D$. A quantum message of dimension $d$ costs at most $d^2$ even with prior entanglement. To see this, suppose the source's state on $B$ is bounded by $D\sigma_B$ for an input-independent density operator $\sigma_B$. Source operations and sending information away preserve domination under a common channel. When register $A$ arrives, its joint state satisfies

$$
\rho_{AB}\le d I_A\otimes\rho_B\le d^2 D (I_A/d)\otimes\sigma_B .
$$

Indeed, evaluate the positive block matrix on a vector of $d$ components. The quadratic form is at most the square of the sum of the square roots of the diagonal contributions by positivity on every two components. This is at most $d$ times their sum, and each diagonal block is bounded by $\rho_B$. For a classical message the off-diagonal blocks vanish, removing the first factor $d$. The marginal before receipt is unchanged by the remote trace-preserving operation. Start with $D=1$ for a source marginal independent of the start and multiply the factors. Timings, flags and any analog side channel must also be counted. For one entanglement-assisted use the square is attainable in the record model. Sharing a maximally entangled pair, the sender can shift and phase its half to produce $d^2$ mutually orthogonal states $d^{-1/2}\sum_{n=0}^{d-1}e^{2\pi ibn/d}|n+a\bmod d\rangle|n\rangle$ indexed by $a,b$ modulo $d$, as seen by summing a geometric series.

## 3. Hitting the target on average still costs energy

Even if only the **mean** momentum has to equal $j$, the mean energy must exceed $E(j)$. There is a sharp bound for any strictly convex branch. Write $t(x)=X^{-1}(x)$. Assume the available branch covers $[z-w,z+w]$ and all trials reflect. There is a unique $a$ between $z-w$ and $z$ satisfying

```math
\frac1w\int_a^{a+w} t(x)\,dx=j.
```

The moving average is continuous and strictly increasing and brackets $j$. Among all sources obeying the stated density cap with $\mathbb E T=j$, the minimum excess is

```math
\boxed{\frac1w\int_a^{a+w} E(t(x))\,dx-E(j)>0.}
```

To prove this, subtract from $E$ the line through its graph at $t(a)$ and $t(a+w)$. Strict convexity makes the difference negative inside that interval and positive outside. A density bounded by $1/w$ minimizes the integral of the difference by filling the entire interval in $x$ at that cap. The subtracted line has the same expectation for all distributions with that mean. Strict convexity gives the strict gap. The previous bin protocol with $gP=a-\ell$ realizes the minimizing distribution. Its pulse is positive since $a>z-w>u+U-w$. This is an optimum over ideal tunable classical launches with $D$ distinguishable labels. The inequality itself needs only domination. It concerns a cost relative to the requested state, with no violation of energy conservation.

For $E(t)=\sqrt{1+t^2}$, $R=-L=1$, we have $t(x)=(x-1/x)/2$. On $1\le x\le2$ with $z=3$ and four record values, the optimal mean squared error in $X$ is $1/192$. To match the mean momentum $4/3$, centre the final interval of width $1/4$ at approximately $3.00017376297083$. The least mean energy excess is approximately $0.00017376297083$ in these units. The two optima have slightly different centres. For the reverse experiment use the increasing coordinate $-Y$, reversing the signs of the displacement, or the decreasing coordinate $Y$ with a positive increment $gQ$ and the momentum order reversed.

## 4. A packet can look like a different law

On the massive branch put $x=X-A>0$ and $Y-B=K/x$. Prepare $x=a+Z$ and fix $gP=b-a$, where $Z$ is uniform on $[-h,h]$, $`0<h<a<b`$. Ideal reflection gives $x_{\rm final}=b+Z$. The mean measured gain is

```math
J(a,b)=K\,\mathbb E\left[\frac1{(a+Z)(b+Z)}\right].
```

At zero width the table has rank one. **For every positive width, every ordered square table of distinct centres on separated ranges is nonsingular.** This statement concerns a family of packet preparations. Programming $P$ here already uses both centres.

For $n$ rows and columns take independent copies $Z_k$ with this same distribution. Expand the determinants and permute the integration variables to obtain

$$
\det J=\frac{K^n}{n!}\mathbb E\left[
\det\left(\frac1{a_i+Z_k}\right)
\det\left(\frac1{b_j+Z_k}\right)\right].
$$

Each determinant is nonzero for distinct offsets. A dependent combination of rows would give a rational function with $n$ zeros and numerator of degree at most $n-1$. Clearing denominators and evaluating at its distinct poles makes every coefficient zero. With offsets fixed, continuously varying the increasing row centres from $a_i$ to $b_i$ preserves the determinant sign. The product is therefore positive almost surely. In contrast, the mean of the eventwise inverse gains on these same trials is $(ab+h^2/3)/K$, of rank two on nontrivial grids. This last quantity does not establish a separately prepared reverse experiment.

The script checks an exact four-offset example and a continuous uniform example. The continuous four by four determinant is about $3.93\times10^{-29}$ in the chosen units. Full rank and experimentally resolved rank are very different claims. A finite packet width can invalidate a sharp-state reading of the test even in perfect dynamics.

## 5. A physical prediction using only local probes

For each endpoint separately prepare two copies of a mirror and use right-going probe strengths $h$ and $2h$ fixed in advance. Assume reproducible, exactly resolved reflection, no missing trials and enough accessible states. Write $q_i(p)$ for the returned magnitude. Define

$$
C_i=\left(\frac{2h}{q_i(h)}-\frac{2h}{q_i(2h)}\right)^{-1/2}.
$$

Require a positive bracket. On a massive branch $q_i(p)=p(Y_i-B)/(X_i-A+gp)$ by conservation. Thus $C_i=\sqrt{K}/(X_i-A)$. The local extrapolation predicts the gain between any two states as $C_iC_j$. Independently repeat with left-going probes using the returned right-going magnitudes. This exchanges the two energy coordinates and predicts the reverse gain by the product of the two new local values.

On a calibrated compact range with $`0<C_i\le M`$, each station generates a private flag with probability $C_i/M$ from its own local probes. Transmit one flag and pay $M^2$ if both flags pass, zero otherwise. The unconditional mean is the product. A separate bound may be used for the other direction. This model assumes accurate continuous local calibration. A failure, out-of-range value or nonpositive bracket must be recorded as a failed premise. Applying the nonlinear extrapolation to noisy returns needs a separate bias analysis.

This operation uses a finite record for a **prediction**. It does not deliver an arbitrary matched impulse through that record. Test the prediction against independently measured held-out impacts with their actual momenta and uncertainty model. For example $Y=(3-X)^2$, $X_i=1$, $X_j=2$, $g=2$, $h=1/8$ gives a squared forward prediction of $441/52$ while the actual squared gain is $9$. Both branches obey the same conservation accounting. The response can distinguish them under controlled preparation. The source impossibility itself cannot select a spectrum, and no scattering rate follows from the energy curve.
