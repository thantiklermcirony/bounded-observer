# Who can see a pulse?

**Daniel John Murray · The Bounded Observer · R243 · Exchange law, visible phase and entropy**

[Guide](README.md) · [Ordered pulses](Pulse.md) · [Cost of a record](Cost.md) · [Calculations](observer.py) · [Lean](Record.lean)

A claim that a record responded can mean three different things. The full trace of a probe changed. The value in a particular preparation changed. Or an algebraic relation held for all states. The difference determines whether a bounded record is possible.

## 1 · Start at the original law

Let $W$ assign complex weights to journeys with associative composition, an identity $1$ and a reversal operation $`*`$. Use [the original exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107). It requires positivity of each finite complex mixture of journeys with arbitrary permutations of identical travellers at the endpoints. Its quantification over every finite test is a substantive assumption. The existing Lean reconstruction gives

```math
 W(1)=d,\quad W(ab)=W(ba),\quad W(a)={\rm Tr}\,Q(a),
```

where $d$ is a nonnegative integer and $Q$ a $d$-dimensional unital representation respecting composition and reversal. Assume $d>0$. Reversible operations are represented by unitaries. Use $\tau=W/d$ for comparison, keeping $W$ as the unnormalized exchange weight.

Send an earlier reversible pulse $U$ and read a later unitary $V$. Then

```math
 \boxed{\tau(U^*VU)=\tau(V).}
```

This is exact cyclicity, proven from the imported law in **whole_blind**. Even a large apparatus cannot see a change in that average. The chronological trial of [Pulse §2](Pulse.md) instead needs a nonzero initial visibility $r=|{\rm Tr}(\rho V)|$ for a prepared state $\rho$. Its prediction is a rotation by $\theta=t\Gamma$ as source strength $t$ varies. A nonzero rotation of a nonzero reading requires a distinction between the state and uniform weighting when all source evolution is reversible and the same probe is used. The preparation is additional input. A detector using resetting, dissipation or changing observables needs accounting of those resources.

## 2 · An obstruction from return weights

The linear quantum field model has a stronger property than one successful reading. Its loop $`C=U^* V U V^*`$ is the scalar $z=e^{i\theta}$ times the identity. Suppose only that $W(C)=d z$ with $|z|=1$. Then already

```math
 {\rm Tr}\big[(Q(C)-z{\bf1})^*(Q(C)-z{\bf1})\big]=0 .
```

This is a sum of squared moduli. Thus $Q(C)=z{\bf1}$. The determinant of a multiplicative commutator is one, so $z^d=1$. The count $d$ was derived from the exchange law.

For a positive response $\Gamma$, set $t=\pi/(d\Gamma)$. The target gives $z^d=-1$. No single nonempty finite record satisfying the exchange law can reproduce the full loop at every strength. Arbitrarily short intervals starting at zero also fail, since the allowed phases form a finite set. This concerns exact **unweighted** loop data or the full operator identity on the record. A finite detector need not contain the complete field algebra. Reading $C$ experimentally would require access beyond the two chronological trials in §1.

The theorems **full_visibility**, **loop_phase**, **finite_scan** and **response_obstruction** in [Record.lean](Record.lean) import the exchange law. The last takes the positive pulse bound $\Gamma\ge(1-\delta)/(2I_{\max})$ with $\delta<1$ as input. The derivation of the bound and the decision to model the signal as a canonically quantized linear field are separate.

## 3 · How large must the error be?

Take any continuous finite unitary commutator path $C(\theta)$ starting at the identity. Require agreement with the scalar phase from $0$ to $\pi$. Define the observable loss

```math
 D(\theta)=1-\mathrm{Re}\left[e^{-i\theta}\frac{{\rm Tr}\,C(\theta)}d\right].
```

Then

$$
 \boxed{\max_{0\le\theta\le\pi}D(\theta)\ \ge\ 2/d.}
$$

**Proof.** If $e^{-i\theta}C(\theta)$ never has eigenvalue $-1$, its eigenangles in $(-\pi,\pi)$ have a continuous sum. This follows from the continuous principal logarithm away from the negative real axis. The determinant fixes that sum to $-d\theta$ modulo $2\pi$. Continuity and the initial value fix the multiple of $2\pi$ to zero. At $\pi$ the required sum $-d\pi$ is impossible. At some parameter one eigenvalue is opposite the requested phase. It contributes $2/d$ to $D$, and all other contributions are nonnegative. At that setting the operator norm error is exactly two.

**Sharp example.** Let $V|j\rangle=|j+1\bmod d\rangle$ and $U(\theta)|j\rangle=e^{-ij\theta}|j\rangle$ for $`0\le j<d`$. On $d-1$ basis states the loop is exactly $e^{i\theta}$. On the remaining state $|0\rangle$ it is $e^{-i(d-1)\theta}$. Hence

$$
 D(\theta)=\frac{1-\cos(d\theta)}d .
$$

The lower bound is attained. The largest complex error in the normalized trace is also exactly $2/d$, optimal by the projection bound. The worst-state error stays maximal however large the dimension.

If sampled phase points are at most $h$ apart and include both ends, and an independent bound $L_D$ on the Lipschitz constant is available, then $\max D_{\rm samples}+L_D h/2\ge 2/d$. Add measurement uncertainty to the left. Without control between samples no finite scan proves the continuous statement. The example is invisible at angles $2\pi k/d$. The output can look perfect precisely where it was calibrated.

## 4 · A finite observer can see the entire rotation exactly

For a fixed unitary probe $V$, prepared state $\rho$ and reversible drives, require only

```math
 {\rm Tr}(\rho\,U(\theta)^* V U(\theta))=r e^{i\theta}\quad(0\le\theta\le2\pi).
```

For $d\ge2$ and $0\le r\le1$ this is possible **if and only if**

$$
 \boxed{r\le\cos(\pi/d).}
$$

All expectations lie in the convex hull of the eigenvalues of $V$. The largest gap between their angles is at least $2\pi/d$. Projection along its midpoint gives the bound. This part uses no covariance or smoothness of the drives. With uniform complex error at most $\epsilon$, replace $r$ by $r-\epsilon$ in the necessary inequality. On a finite equally spaced grid of $N$ phases the necessary version becomes $r\cos(\pi/N)-\epsilon\le\cos(\pi/d)$ by taking the nearest grid direction.

For sufficiency, take the same continuous clock and shift of §3. On states $j=1,\ldots,d-1$ put $\xi_j=\sqrt{2/d}\sin(j\pi/d)$ and put $\xi_0=0$. The wrap term never contributes to the expectation. The sum $\sum_{j=0}^{d-2}\xi_j\xi_{j+1}$ equals $\cos(\pi/d)$ by the sine recurrence with zero boundary values. The pure state $\xi$ gives the largest permitted radius. Mixing it with the uniform state gives every smaller radius since $`\mathrm{Tr}\,V=0`$. For $d=2$ only zero is possible. A positive radius arbitrarily close to one requires increasing dimension.

A stronger statement holds for the pure state above. Since it has zero weight in the exceptional direction, its own expectation of $C(\theta)$ is exactly $e^{i\theta}$ for the entire scan. The state is not invariant under all the operations. A subsequent probe can move weight into the zeroth direction and expose the error. For instance $V^j\xi$ shifts the hidden weight. The average of its loop losses over all $d$ shifts is exactly $(1-\cos d\theta)/d$.

This separates what is seen by one preparation, what can be tested by changing that preparation and what is true of the whole algebra. The construction reproduces this family of readings. It does not reproduce all time-ordered products, all higher moments or the full field theory.

## 5 · Where the observer enters the calculation

A finite response $\Gamma$ sets the conversion between source strength and phase. It does not choose the state, visibility or resources of a detector. [Cost](Cost.md) determines the least entropy deficit compatible with a phase score and constructs finite records that achieve the bounds in the stated cases. The conclusions concern reversible coding and common readout. They do not imply a specific amount of dissipated heat, a theory of consciousness or that nature literally uses these matrices.
