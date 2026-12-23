# When can the meter stop sending its answer into waves?

**R67 · One common interaction with the signal and a fluctuating field**  
[Earlier phase comparison](../Exposure/README.md) · [The nine readings](../../../R66/Return/Nine.md) · [Emission bounds and spectral cutoffs](Bounds.md) · [Numerical checks](check.py) · [Results](results.txt) · [Lean](Radiation.lean)

Imagine a meter that pushes a field while it listens to it. A pulse can send ripples into the room, then a second push can bring the field back to its initial state. Can it do this at every wavelength, keep a useful answer, and still work if one more kind of wave is present?

In the model below the answer depends on how many independent spatial patterns the observer can apply. **With one wave speed, two spatial patterns suffice. With two distinct speeds, two patterns cannot work at any strength in the weak-signal limit. Three carefully chosen shapes suffice, at a much higher cost. Adding identical receivers at separate locations can fail for every fixed number of receivers.** The number of field components and the number of propagation speeds play different roles.

## 1. The experiment and the limits of the result

Fix a bounded time interval and a ball in three flat spatial dimensions with nonempty interior. Choose units with $\hbar=1$ and put the experiment inside $|t|\le T$, $|x|\le R$. A known clock advances in field distance as $s=\nu t$, with $\nu\downarrow0$. One may use only positive times, including a fixed interval well after preparation. The alternatives are uniform signals
$$
             F_+(t)=\cosh(\nu t),\qquad F_0(t)=1,\qquad F_-(t)=\cos(\nu t).
$$
Here $+$ denotes positive second derivative near zero, hence **negative** curvature of the normalized internal metric in [R66](../../../R66/Return/README.md). We select among these three profiles, a weaker task than recovering an arbitrary function. No curvature of ordinary space is inferred.

Let $m\ge1$ independent real, free, massless scalar fields have distinct positive speeds $c_j$, vacuum inputs and fixed nonzero real couplings $g_j$. For free fields the mode frequency is $\omega_j=c_j|k|$. The meter, memories and controls can have arbitrary law-independent dynamics. Their only contact with the signal and the fields is the interaction-picture Hamiltonian

```math
    \int d^3x\, B(t,x)
             \left[F(t)+\sum_{j=1}^m g_j\Phi_j(t,x)\right].
    \tag{1}
```

Here $B$ is a Hermitian operator on the apparatus. Assume well-defined unitary evolution with smooth, spatially smeared couplings of finite exposure

```math
 Q=\int dt\,d^3x\,\|B(t,x)\| .
```

Theorems about arbitrary controls below use the displacement covariance of (1) and the bounded-perturbation Duhamel inequality. Finite sums of bounded matrix controls with smooth smearings are the intended setting. One may purify the input and keep intermediate readouts in the apparatus. A controlled choice of actions is charged at its operator norm. All final access is to the apparatus, including any records written via (1). Measuring the bath independently, resetting it, or coupling to a second combination of fields is outside the model. Equal-speed fields with this same coupling reduce to a single active linear combination.

A budget of $d$ **spatial profiles** means $B(t,x)=\sum_{i=1}^d b_i(x)A_i(t)$ with fixed real compact smooth shapes $b_i$ independent of $\nu$. Arbitrary time dependence and quantum controls on the $A_i$ are allowed. This counts independently addressable shapes. It does not specify the number of simultaneous gates or sites.

### Results for a complete wave spectrum

| Access in a single experiment | What is possible as $\nu$ decreases |
|---|---|
| $d\le m$ fixed spatial profiles | The receiver trace distance between the two curved laws is $O(\nu^2)$ whatever the exposure. |
| Arbitrary spatial control | Achieving fixed nonzero discrimination between the two curved laws requires $Q=\Omega(\nu^{-r})$. |
| $m+1$ appropriately chosen fixed profiles | $Q=O(\nu^{-r})$ suffices to identify all three alternatives with error tending to zero. The outgoing fields are exactly independent of the meter label. |
| A continuous range of speeds of positive density, specified in §5 | Even unrestricted controls have trace distance $O(\nu^2)$ between the curved laws at any exposure. |

The exponent is the smallest integer $r\ge2m$ with $r=2\bmod 4$.

| Distinct speeds | Minimum number of profiles | Exposure power $r$ |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 3 | 6 |
| 3 | 4 | 6 |
| 4 | 5 | 10 |
| 5 | 6 | 10 |

The results fix the region, time, speeds and couplings. Constants need not be uniform as speeds coalesce, couplings weaken or the region grows. For the stated clock normalization, a fixed physical time gap corresponds to a field step proportional to $\nu$. The inverse-square phase cost in [the earlier comparison](../Exposure/README.md) survives one reacting wave species if the spatial control is adequate. It need not survive a second speed. These are **conditional** conclusions. No principle in the observer axioms yet forces (1), its wave spectrum or the clock normalization.

## 2. Why the wave field limits every controller using this interaction

Let $u_j$ be real free classical waves. Displacing vacuum by the corresponding coherent amplitudes $\alpha_j$ shifts the free field by $u_j$. Explicitly use the mode coefficient $1/\sqrt{2\omega_j(2\pi)^3}$ multiplying $a_j(k)e^{ik\cdot x-i\omega_jt}$ and its conjugate. The shift follows by substituting $a_j(k)+\alpha_j(k)$ for $a_j(k)$. For classical data $u_j,\dot u_j$ at a common initial time, with unitary spatial Fourier transform,

```math
 \|\alpha\|^2=\frac12\sum_j\int
       \left[\omega_j|\widehat u_j|^2+
          |\widehat{\dot u}_j|^2/\omega_j\right]d^3k .
```

Cross terms integrate to zero for real data. Smooth data of size $O(\nu^2)$ on fixed compact supports with first spatial derivatives of the same order give $`\|\alpha\|=O(\nu^2)`$. At small $|k|$ use the $L^1$ norm of the data and integrability of $1/|k|$ in three dimensions. At high frequency use the first-derivative and $L^2$ norms. Any smooth free wave defined on the full backward cone of the experimental region can be realized there by multiplying its earlier Cauchy data by a cutoff equal to one on the entire backward cone. This step uses finite propagation for the full wave equations.

Define $H(t)=F_+(t)-F_-(t)$. Suppose
$$
 \left|H(t)-\sum_j g_j u_j(t,x)\right|\le \delta
$$
throughout the interaction region. For any allowed protocol the final receiver trace distance obeys

```math
 D(\rho_+,\rho_-)\le \sqrt{1-e^{-\|\alpha\|^2}}+Q\delta
                      \le \|\alpha\|+Q\delta . \tag{2}
```

Indeed running the minus law with these coherent inputs costs at most the initial vacuum-to-coherent trace distance, by unitary evolution and partial trace. Conjugating by the free-field displacement replaces those inputs by vacuum and adds the specified classical waves to (1). A final bath-only displacement disappears on tracing. Compared with the plus law the remaining Hamiltonian difference is bounded, with integrated norm at most $Q\delta$. The unitary difference satisfies this same bound by Duhamel's formula. Pure-state trace distance is at most vector distance, and a purification covers mixed inputs. If the discrepancy integrates to zero against every allowed spatial profile at every time, the error term vanishes exactly, even if the discrepancy is nonzero pointwise.

The fictitious incoming wave is a proof device. Both actual hypotheses start from vacuum. No observer has been given the ability to create this alternative input.

### The first power the waves cannot imitate by interpolation

Set $z_j=c_j^{-2}$ and let $L_j$ be the Lagrange weights for evaluation at zero on the nodes $z_j$. Thus $\sum_j L_j p(z_j)=p(0)$ through degree $m-1$. Take the spherical average over unit directions $n$,

```math
 g_j u_j(t,x)=L_j\,\mathop{\rm avg}_n H(t-\sqrt{z_j}\,n\cdot x).
```

Every term solves its free wave equation. On fixed bounded regions the data and needed derivatives are $O(\nu^2)$. In the power series for $H$, the only nonzero powers are $k=2,6,10,\ldots$, each with coefficient $2\nu^k/k!$. The directional average of $`(t-\sqrt z\,n\cdot x)^k`$ is a polynomial in $z$ of degree at most $k/2$ with constant coefficient $t^k$. All terms with $k<2m$ are therefore reproduced exactly. Summing the tail on a fixed bounded interval yields $\delta=O(\nu^r)$. In particular
$$
 D(\rho_+,\rho_-)\le C\nu^2+C'Q\nu^r .
$$
The event of declaring $+$ must differ in probability by at least $1-2p$ if each error is at most $p<1/2$. This proves the exposure lower bound. The gap from order two to order six occurs because $\cosh$ and $\cos$ have the **same** fourth derivative at zero. Distinguishing either from a flat law alone can be cheaper.

## 3. The exact obstruction with too few spatial profiles

For each shape form the entire function

```math
 p_i(y)=\sum_{\ell\ge0}
       \frac{y^\ell}{(2\ell+1)!}\int |x|^{2\ell} b_i(x)\,d^3x.
```

The spherical average of $`\cosh(\nu(t-\sqrt z\,n\cdot x))`$, integrated against $b_i$, is $p_i(\nu^2z)\cosh(\nu t)$. The corresponding expression for $\cos$ uses $p_i(-\nu^2 z)\cos(\nu t)$. Indeed odd angular powers vanish and the even average is $|x|^{2\ell}/(2\ell+1)$. The target spatial integral of a constant uses $p_i(0)$.

Discard dependencies among the $p_i$ and suppose the rank is $d'\le d\le m$. If zero, all these profiles miss a uniform signal. Otherwise use any $d'$ distinct speed nodes. For small real $y$ solve
$$
                 \sum_{j=1}^{d'} p_i(y z_j)a_j(y)=p_i(0). \tag{3}
$$
There is a bounded solution analytic through $y=0$. To see this, change the row basis by constant elimination on the power series until the first nonzero degrees are distinct $\ell_i$. Divide row $i$ by $y^{\ell_i}$ and its leading coefficient. The right side is zero except for a row of degree zero. The limiting matrix is $(z_j^{\ell_i})$. It is invertible since a polynomial with $d'$ nonzero monomials has at most $d'-1$ distinct positive roots. Divide by its lowest power and apply Rolle's theorem inductively to the derivative. The scaled matrix therefore has an analytic inverse near zero. Dependencies discarded in forming this basis also hold for the targets at zero.

Now use the angular average of

```math
 a_j(\nu^2)\cosh(\nu(t-\sqrt{z_j}\,n\cdot x))
 -a_j(-\nu^2)\cos(\nu(t-\sqrt{z_j}\,n\cdot x))
```

as $g_j u_j$. This is $O(\nu^2)$ with its derivatives on the needed region. Equation (3) reproduces the difference **exactly against every profile**, even for sign-changing shapes. Equation (2) leaves $D=O(\nu^2)$ independently of $Q$. The proof requires fixed spatial profiles as $\nu$ changes.

### Why more separated copies can still fail

A stronger obstruction applies to any fixed finite number of **translated copies of one profile** with distinct centers, even with one wave speed. Copies can have disjoint supports. If their common integral is zero there is no signal. Otherwise the impossibility follows from a more general condition. Suppose the profiles give independent linear functionals on the space of harmonic polynomials. Choose harmonic polynomials $p_j$ so that $(\int b_i p_j)$ is invertible. The polynomials may be complex, since we will take real parts of the final waves.

For each homogeneous harmonic term of degree $l$, use the extension
$$
 p_l^{(\xi)}(x)=p_l(x)\sum_{k\ge0}
    \frac{(\xi |x|^2)^k}{\prod_{u=1}^k 2u(2l+2u+1)} .
$$
It satisfies $\Delta p_l^{(\xi)}=\xi p_l^{(\xi)}$ by differentiating each term. The series and all needed derivatives converge on compact sets. Reassemble the extended polynomials and invert their profile matrix near $\xi=0$. This gives an analytic family $P_\xi$ with $\Delta P_\xi=\xi P_\xi$ and $\int b_i P_\xi=\int b_i$ for every $i$. At one available speed $c$ the real part of
$$
       P_{\nu^2/c^2}(x)\cosh(\nu t)-P_{-\nu^2/c^2}(x)\cos(\nu t)
$$
is a free wave of size $O(\nu^2)$ on bounded regions. It gives the exact difference against all profiles. Divide by the coupling and apply the same spatial cutoff argument as before.

For translated profiles $b(x-x_i)$ of common nonzero integral, choose a plane onto which the finitely many centers project to distinct points. For an orthonormal basis $u,v$ of that plane, take $e=u+iv$. The polynomials $(e\cdot x)^k$ are harmonic since $e\cdot e=0$ in the bilinear convention. Integrating against the translated shape gives a polynomial of degree $k$ in $e\cdot x_i$ with common nonzero leading coefficient $\int b$. Degrees zero through $d-1$ give an invertible Vandermonde matrix after triangular basis change. This proves the claim.

Thus the $m+1$ upper bound requires appropriate shapes. Adding any fixed number of identical separated receivers does not reproduce it. A shape like $\Delta b$ annihilates every harmonic polynomial by integration by parts and violates precisely the independence hypothesis of this stronger obstruction. Shrinking the separation or increasing the number of cells as the signal weakens is outside the fixed-profile result.

## 4. A source that restores the field and retains the decision

For a smooth real $q(t,x)=a(t)b(x)$ supported inside the experimental region with unit integral and nonnegative factors, put

```math
  J=A\nu^{-r}\partial_t^{r-2m}
       \prod_{j=1}^m(\partial_t^2-c_j^2\Delta)\,q,\qquad A=2\pi/3 .
  \tag{4}
```

This is a prescribed local density with $m+1$ fixed shapes $b,\Delta b,\ldots,\Delta^m b$. The time coefficients depend on the known speeds and clock scale, independently of the unknown row. The shapes are independent because a polynomial annihilating $b$ in $\Delta$ must vanish on an open interval of $|k|^2$ in Fourier space. Each separate shape's integrated absolute drive scales at most as $\nu^{-r}$.

Take $B=ZJ$ with three levels $l=-1,0,1$ initially in equal superposition. In each block the field experiences an ordinary linear source. In the interaction picture the commutator of two smeared free fields is a scalar. The time-ordered exponential is therefore the product of a displacement, the signal phase $\exp(-il\int JF)$ and a scalar phase quadratic in $l$ known from the commutator. This follows by multiplying the individual short-time displacement operators and taking the integral limit. The displacement amplitude of field $j$ is proportional to

```math
    \frac{lg_j}{\sqrt{\omega_j}}
       \int e^{i\omega_j t-ik\cdot x}J(t,x)\,dt\,d^3x .
```

It vanishes at every wave vector because of the factor $-\omega_j^2+c_j^2|k|^2$ from (4). There is no final branch record in these fields. The known quadratic phase is undone by an independent diagonal gate. For the linear-source field calculation compare [Non locality and causal evolution in QFT](https://arxiv.org/abs/quant-ph/0602221).

Spatial integration removes every Laplacian. Integration by parts in time then gives
$$
 \int J F_0=0,\qquad \int J F_\pm=\pm A\int q F_\pm
                   =\pm 2\pi/3+O(\nu^2).
$$
This uses $r=2\bmod 4$. A measurement in the three Fourier vectors now has error $O(\nu^4)$ uniformly for the three alternatives, by the cosine overlap of the three levels. This proves the upper bound. If the signal itself solved any one of these homogeneous wave equations, the integration by parts would kill that signal as well. The prescribed curved uniform signal is **not a free wave** of the bath.

For the first speed, writing $J$ as its wave operator on a compact function means the retarded field excursion is exactly that function times the branch coupling and sign. The same holds for each speed with the corresponding factor removed. During the pulse the classical excursion can be of order $\nu^{-r}$ and its free-field energy of order $\nu^{-2r}$. The [matching intermediate energy bound](Bounds.md) shows that the latter power is unavoidable for a pair of prescribed histories with nonvanishing phase separation and final field overlap bounded away from zero. A constant fractional error in speed generally leaves a displacement that grows as $\nu^{-r}$. For a small absolute speed error $\eta$ the displacement norm is at most $C|\eta|\nu^{-r}$ by smooth Fourier decay, and is of this order for a single simple speed mismatch, since the other factors are nonzero on that shell away from zero and the transform of $q$ is nonzero near zero. Keeping the uncontrolled displacement vanishing requires $\eta=o(\nu^r)$ in this case. The quadratic phase calibration must be maintained separately.

The common label in (4) requires prior coherent preparation over the support and a later operation to recover the answer. For example, one may cover the support by finitely many small overlapping balls and split $J$ with a smooth partition of unity. Put the local labels in an equal superposition of all labels equal, use their own local operators on their own pieces, and undo preparation after switching. On that subspace the action is the same. Such an implementation uses multiple pieces per programmed pattern. The profile count in §3 concerns linear dimension of the allowed interaction **on the active subspace**. Independent control of the individual pieces can increase that dimension. The construction budgets only the sensing exposure. It grants local smearing inside each cell, sufficient preparation and return time outside the interaction, exact wave parameters, ideal switching and the quadratic correction. It gives no derivation of those resources from gravitating matter.

## 5. A continuous range of wave speeds

Replace the sum by independent free fields indexed by $z=c^{-2}$ with one-particle space integrated in $dz$ over $[a,b]\subset(0,\infty)$, $`a<b`$. Let $g$ be bounded and bounded away from zero there. Use a bosonic Fock space over that direct integral. Displacement norm squared is integrated in the same measure. Additional bath components outside this interval may remain undisplaced.

Let $K_n(z)$ reproduce evaluation at zero for polynomials through degree $n$ on this interval. An explicit choice is
$$
 K_n(z)=\sum_{\ell=0}^n P_\ell(0)P_\ell(z)
$$
for real orthonormal shifted Legendre polynomials $P_\ell$. Since zero is a fixed point outside the interval, $|K_n(z)|\le C^{n+1}$ uniformly on $[a,b]$. The three-term Legendre recurrence gives such an exponential bound on any fixed bounded interval, including at zero.

For the $`k`$th term of $H$, $k=2,6,10,\ldots$, prescribe

```math
 \frac{2\nu^k}{k!}\,\frac{K_{k/2}(z)}{g(z)}
              \mathop{\rm avg}_n(t-\sqrt z\,n\cdot x)^k
```

as a classical wave in channel $z$. Its integrated contribution is exactly $2\nu^k t^k/k!$. Sum over $k$. The factorial controls every fixed number of derivatives on compact sets despite the exponential weight growth. The data have size $O(\nu^2)$ uniformly in $z$. Apply the same initial spatial cutoff to all channels. The coherent norm remains $O(\nu^2)$ and the signal difference is now reproduced **pointwise**. Equation (2) proves the claimed bound, however the observer chooses the exposure.

An interval of wave **frequencies** at one speed is quite different from an interval of wave **speeds**. A hard spectral cutoff can change the conclusion. [The companion derivation](Bounds.md) proves which costs survive a restricted frequency band and gives sharp bounds on the radiation emitted by the original temporal comparison.

## 6. What was checked

[Ten Lean statements](Radiation.lean) check polynomial interpolation at arbitrary distinct nodes, cancellation at the mode frequencies, homogeneous signal multipliers, the two parity cases and algebra used in cost bounds. [Compiler transcript](Lean-log.txt). The coherent displacement argument, continuum estimates, matrix-rank proof and physical assumptions are written analysis. [Python](check.py) checks exact rational moments and finite examples, including cancellation failures. It does not simulate full field quantization. The model assumes quantum mechanics, a prescribed target, motionless geometry and externally supplied sources. In particular the emitted field can return to vacuum while its earlier stress has already disturbed another degree of freedom.
