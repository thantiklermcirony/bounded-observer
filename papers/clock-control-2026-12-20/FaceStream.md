# Keeping both integrated face currents of the half-left stream

Assume exact ensemble means, the scalar fine rule
$w_{t+1}(x)=(w_t(x)+w_t(x+1))/2$, and $q\ge2$. Use the line or a ring
of $L$ groups, each with $q$ sites. A complete report for interval $n$
includes the initial time face and the integrated outgoing left face

$$
Y_n(j)=q^{-1}\sum_{r=0}^{q-1}w_{qn}(qj+r),\qquad
J_n(j)=(2q)^{-1}\sum_{s=0}^{q-1}w_{qn+s}(qj).
$$

The [overview](FACES.md) explains the physical question. These integrated currents omit the individual samples along a face. With $E$ the forward group shift and $T$ the forward report shift,

$$
(T-1)Y=(E-1)J .
$$

The report finishes at the end of the interval. Using the final time
face in place of the initial face is equivalent by balance, provided
that all groups' fluxes are available. No later observations are used.

**Result.** For any $L\ge2$, and universally over all allowed initial
states, exactly $q-1$ consecutive reports are necessary and sufficient
to determine every subsequent mean and flux. Thus two sites require one
report and three require two. A local recurrence attains the bound.

## A local rule including the spatially constant mode

Use the phase column $v_r(j)=w_{qn}(qj+r)$. The within-cell shift $S$
reads the next entry, with $Sv_{q-1}$ interpreted as the next group’s
entry 0, so $S^q=EI$. Write $B=((I+S)/2)^q$ for one interval. Both
reports are fixed rows of the phase column. Specifically,

$$
J_n(j)=q^{-1}\sum_{r=0}^{q-1}p_r v_r(j),\qquad
p_r=2^{-q}\sum_{k=r+1}^q {q\choose k}.
$$

Indeed, in $q$ independent trials a packet from phase $r$ exits the
group left exactly if at least $r+1$ moves occur. It cannot cross a
second group boundary.

Let $p(t,E)=\det(tI-B)$ and set

$$
\pi(t,E)=\frac{p(t,E)-p(1,E)}{t-1},\qquad
d(E)=\frac{p(1,E)}{1-E}.
$$

Both are polynomials since $B(1)$ fixes the constant column.
Cayley–Hamilton applied to $Y$ and then balance give

$$
0=p(T,E)Y=(E-1)\big[\pi(T,E)J-d(E)Y\big].
$$

Cancel $E-1$ **in the polynomial row identity** acting on the phase
column over the polynomial ring in $E$. Each entry of that row is a
polynomial, so the ring has no zero divisors. Only after cancellation
evaluate the identity on a line or ring. Cancelling a difference
operator on an individual periodic history could lose a constant.

Consequently $\pi(T,E)J=d(E)Y$. Since $\pi$ is monic of degree $q-1$
in $T$, this predicts the next flux from $q-1$ fluxes and the initial
mean. Balance advances the mean. A rolling state needs just the latest
time face and the preceding $q-1$ integrated fluxes per group. Recover
any earlier mean in the window by subtracting the intervening current
differences. Examples are

```math
\begin{aligned}
q=2:\quad
J_{n+1}&=\frac{9-E}{16}Y_n-\frac{1-E}{2}J_n,\\
q=3:\quad
J_{n+2}&=\frac{343-20E+E^2}{512}Y_n
-\frac{5-3E}{8}J_{n+1}
-\frac{43-45E+3E^2}{64}J_n .
\end{aligned}
```

## Why fewer complete intervals cannot suffice

Take a nonconstant group Fourier mode $E=\zeta\ne1$. Its fine roots
$z^q=\zeta$ have nonzero time-face coefficient
$(1-\zeta)/(q(1-z))$ and interval eigenvalues
$\lambda_z=((1+z)/2)^q$. Equal magnitudes imply equal or conjugate
roots. Distinct conjugate roots in this group require $\zeta=-1$, in
which case their nonzero eigenvalues are opposite pure imaginaries,
since $\lambda_z^2=-|\lambda_z|^2$. Thus the eigenvalues are distinct.
The first $q$ means on this mode give a nonsingular weighted Vandermonde
matrix. Choose a difference annihilating the first $q-1$ means but not
the next. By balance its first $q-2$ fluxes vanish, then its next flux
does not. Taking a suitable real part and a small perturbation about
$1/2$ gives two actual positive inputs. For the line, repeat the
two-group witness. This argument covers nonlinear predictors too.

For $q=3$, set $v=(1,-2,1)/2$ and use initial states
$(1\pm(v,-v))/2$. The first block has
$\Delta Y_0=\Delta J_0=\Delta Y_1=0$,
$\Delta J_1=-3/64$ and $\Delta Y_2=3/32$.

## What no history of means can buy

Let $w_0^\pm(qj+r)=(1\pm\cos(2\pi r/q))/2$. Then every reported mean
agrees forever, yet with $\lambda=-\cos(\pi/q)^q$ one has

$$
\Delta J_n=\frac{1-\lambda}{2q}\lambda^n .
$$

To see this, put $z=\exp(2\pi i/q)$. For the fine mode $z^r$, summing
the geometric series on the space face gives
$(1-\lambda)/(q(1-z))$ at $n=0$. Its real part is the stated coefficient.
For $q=2$ the difference disappears after the initial interval, while
for $q\ge3$ it persists at every finite time. Differences of neighbouring
fluxes lose exactly such a common current. Conversely a full flux history
does not restore every microscopic phase. Repeating the $q=3$ vector
$(v,v)$ as a difference makes both outputs vanish forever.

## Minimum causal state and its scope

The future-output equivalence of phase columns is explicit on a ring.
Every nonconstant group mode contributes $q$ real dimensions after
pairing conjugates across modes. In the constant group mode the mean
determines the constant fine component. For $z^q=1$, $z\ne1$, the flux
coefficient $(1-\lambda_z)/(q(1-z))$ is nonzero. Conjugate roots give
the same real eigenvalue. Different conjugate pairs and the possible
single root $-1$ have distinct magnitudes. Thus the remaining observable
dimensions are exactly $\lfloor q/2\rfloor$, one per distinct nonconstant
decay. The only loss is an invisible quadrature per nonreal conjugate
pair in this constant group mode. For the special one-group ring,
$\lfloor q/2\rfloor$ reports suffice and are necessary by the scalar
Vandermonde argument after subtracting the known constant contribution.

* Including the current interval and all future intervals, the exact
  real state dimension is $D=q(L-1)+1+\lfloor q/2\rfloor$. A linear
  realization stores the observable quotient just described. It may
  use all groups together. If only strictly later intervals are required
  from arbitrary initial preparations, subtract one exactly when $qL$
  is even, because the sole zero eigenvalue is at fine root $-1$.
* If the current $(Y,J)$ is available for free and one asks what extra
  state of the preparation is needed for later intervals, the minimum
  is $D-2L$. The two current rows are independent in each group since
  the $p_r$ strictly decrease. Complete those rows to coordinates on
  the observable quotient. Equivalently restrict differences to their
  joint kernel for the matching lower bound.
* These are real dimensions for linear or continuous encoders on an
  open set of preparations. A continuous encoder must be injective on
  an open slice complementary to invisible directions, so a smaller
  Euclidean state contradicts [invariance of domain](https://math.berkeley.edu/~nadler/215a.lecture21.pdf#page=3) by embedding the smaller state in a coordinate plane. The result allows
  arbitrary total density. Fixing the total removes one global degree
  for the full state. With no regularity, the quotient still specifies
  the distinct predictions but a count of real registers is not a
  meaningful lower bound.
* For arbitrarily large rings a common per-group budget needs at least
  $q$ real slots, or $q-2$ extra slots if the current pair is free.
  Both the positive phase update and the history recurrence attain the
  full budget. A single-packet Markov implementation using a phase
  label in each group needs at least $q$ labels for uniform performance
  on all rings. Its ensemble state has at most the number of group-label
  pairs minus one independent probabilities for a normalized packet,
  and the preceding dimension bound applies. The original $q$ phases
  attain this using the binomial displacement law and the crossing flag.
  These stochastic labels differ from exact deterministic storage of
  a real mean. A finite set of deterministic states cannot reproduce
  continuously variable exact means.

The [checker](FaceStream.py) with its [transcript](FaceStream.txt) uses integer rank elimination and rational
recurrences on every impulse for $q=2,\dots,9$ and $L=1,2,3,4,7$.
It checks the three $q=3$ witnesses separately.
