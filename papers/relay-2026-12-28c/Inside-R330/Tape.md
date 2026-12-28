# Can an internal record outlast the comparison?

**R330 · Finite memory · Written mathematical proof for review**

[Binary memory](Memory.md) · [Reproduction](tape.py) · [Numerical results](tape.txt)

A circulating marker can spend almost all of its time away from its starting position even though the underlying motion is reversible. We give an instrument where such a departure is forbidden when the two settings have the same generator. A discrepancy can write several ordinary visible marks. **Time to become readable is a separate resource.**

## 1. Apparatus and statement

Use the three paths $0,r,s$, comparison Hamiltonian $D$ and difference projector $P$ from [the binary test](Memory.md). Assume the separate settings obey $e^{-iA}=e^{-iB}=U$. Choose $`0<g<\pi`$. Start on path 0 with internal state $\rho$ and a blank memory at position 0. The time-independent Hamiltonian is

```math
 H=D\otimes I+P\otimes G .
```

The memory has positions $0,\ldots,m-1$, $m\ge2$. Take $G$ tridiagonal with constant diagonal $\gamma$, first link $-\gamma/\sqrt2$ and all later links $-\gamma/2$, where $0<\gamma<\pi$. A move from $k$ to $k+1$ can be represented by turning on bit $k+1$ of a string with $k$ initial ones followed by zeros. Restricting to such strings, one can flip exactly the boundary bit in either direction by requiring a one on its left and a zero on its right with fixed sentinels at the ends. Use the stated link coefficients for those flips. Every link remains controlled by $P$. This is local along the register, but the common control reaches the whole register. Deriving that connectivity from a spatial model is still open.

Define $\mathcal D$ as the sum of common eigenspaces at equal energies as in [Switch](Switch.md), $w=\mathrm{tr}(\rho\Pi_{\mathcal D^\perp})$, and $h$ as the maximum dimension of a phase eigenspace of $U$ restricted to $\mathcal D^\perp$, or zero if absent. For any $\ell$ from 1 to $m-1$, the first $\ell$ marks are all on exactly when position $k\ge\ell$. Let a bar denote the infinite Cesàro average over **integer ticks** from a fresh launch, with no intermediate inspections.

**Results.**

* For every allowed $\gamma$, the average probability of at least $\ell$ marks is at least $w\max(0,1-3h\ell/m)$.
* For each given pair of generators a generic set of $m$ distinct memory eigenvalues chosen independently in a common open interval of width below $2\pi$, with uniform blank weights, gives the exact average $w(1-\ell/m)$. This second claim allows general memory matrices. It also applies to the stated tridiagonal memory whenever the specified phase collisions are absent.
* Under equality of generators no mark ever appears. In general there is no positive uniform detection rate within a fixed deadline from the sole condition $w=1$.

For commuting $A,B$, use simultaneous eigenlines as the invariant blocks. The first bound then holds with $h=1$ whenever there is any disagreement. The result describes an average over when a single observation is made. It does not allow an arbitrary guaranteed stopping time or assume that a closed system can perform unlimited repeated measurements.

## 2. Why the common sector is the only obstruction

All common eigenvectors reduce both generators. On their span path 0 never reaches the difference projector and the memory remains blank. Cross terms between the common and remaining sectors vanish in a memory probability. On the complement work in one phase of $U$, a sector preserved by $A,B$. Its distinct energies within either matrix differ by integer multiples of $2\pi$.

**Claim.** On this complement $D$ has no eigenvector in $\ker P$. Such a vector would have, in coordinates $0,+,-$, the form $(v,z,0)$. Its eigenvalue equations at $\lambda$ give

```math
 (A-\lambda)v+gz=0,\qquad (A-\lambda)z+gv=0,\qquad (A-B)z=0.
```

Thus $v+z$ and $v-z$, if nonzero, have $A$ energies $\lambda-g$ and $\lambda+g$. Both cannot occur in this phase since $0<2g<2\pi$. The remaining equation then makes $z$ a common eigenvector unless the entire vector vanishes. This proves the claim.

## 3. The memory spectrum and a counting argument

For the specified tridiagonal matrix let $\theta_j=(j+1/2)\pi/m$. Its eigenvalues are $\kappa_j=\gamma(1-\cos\theta_j)$. The real orthogonal matrix of columns is

```math
 F_{0j}=1/\sqrt m,\qquad
 F_{kj}=\sqrt{2/m}\cos(k\theta_j)\quad(1\le k<m).
```

The interior eigenvalue equations follow from cosine addition and the far boundary from $\cos(m\theta_j)=0$. The modified first link gives the starting equation. Orthogonality follows by summing cosines on this half-shifted grid. The occupied eigenvalues span less than $2\pi$ and the blank weights are all $1/m$. Other choices of distinct eigenvalues with the same blank weights also allow a nearest-neighbour form. Orthonormalize $1,x,\ldots,x^{m-1}$ in the equal-weight discrete measure and use multiplication by $x$. Its matrix is tridiagonal by symmetry and degree.

On one disagreement block the dynamics conditional on memory mode $j$ uses $D+\kappa_jP$ of size at most $3h$. The sorted eigenvalues of $D+kP$ are nondecreasing and 1-Lipschitz in $k$ by the variational principle since $0\le P\le I$. Each is in fact **strictly increasing**. Otherwise some real $\lambda$ is an eigenvalue on an interval. The polynomial $\det(D+kP-\lambda I)$ would vanish identically. At $k=i$, taking the imaginary part of the eigenvector equation forces zero expectation of $P$, hence membership of $\ker P$. Section 2 excludes this.

Therefore any particular sampled phase can occur at at most $3h$ of the memory modes. Each ordered eigenvalue travels less than one turn and hits any given phase at most once. Generically there are no coincidences between different memory modes at all. After fixing one mode, the forbidden values for the next are a finite set in the chosen interval. This argument holds for any finite collection of blocks. It gives no universal positive spacing between distinct phases.

## 4. Time averaging

For a unit starting vector $x$ in the given comparison block let $E_{j,z}$ be the eigenspace projector of $e^{-i(D+\kappa_j P)}$ at phase $z$, zero when absent. The position-$`k`$ amplitude vector at tick $n$ is

```math
 \sum_z z^n b_{k,z},\qquad
 b_{k,z}=m^{-1/2}\sum_j F_{kj} E_{j,z}x .
```

For complex memory coordinates use the phases of the eigenvectors to make $F_{0j}=1/\sqrt m$. A finite geometric sum shows that the long-time probability is $`\sum_z\|b_{k,z}\|^2`$. At most $3h$ terms contribute at each phase, so Cauchy–Schwarz gives

```math
 \sum_z\|b_{k,z}\|^2\le
 \frac{3h}{m}\sum_j |F_{kj}|^2\sum_z\|E_{j,z}x\|^2=\frac{3h}{m}.
```

When no phase is shared across modes the value is exactly $1/m$, since each squared norm then has no cross terms. Sum the first $\ell$ positions, take the complement, and average over the launch. This proves both bounds.

At finite $N$ the deviation from the limiting position probability is at most

```math
 \sum_{z\ne z'}\|b_{k,z}\|\|b_{k,z'}\|
 \min\left(1,\frac{2}{N|z-z'|}\right).
```

The denominator explains why waiting for the limit can require a timescale absent from the state count. The same phase argument applies at continuous read times with ordinary energy equality and a continuous average.

## 5. A good average can conceal a poor experiment

In the [numerical example](tape.txt) with one scalar difference of $2\pi$, $m=24$, $g=\pi/2$ and $\gamma=1$, the first mark is on about 95.85% of the time over the first 10,000 integer positions. In the three-level example where only one of three equally occupied energies shifts, the long-time chance is about 31.94%. The other two directions do not write. Numerical limits here group eigenphases using a stated tolerance. The general proof uses exact equality.

Now take $A=\mathrm{diag}(0,2\pi)$ and rotate its eigenvectors by a small angle $\eta$ to obtain $B$. For every $0<\eta<\pi/2$ the disagreement weight is one. With eight memory positions, the numerically resolved long-run chance of the first mark is 87.5% at every tested nonzero angle. At $\eta=0.01$ the chance averaged over the first 1,000 ticks is only about 0.0081%. At zero the bit stays blank. Any finite horizon can suffer this problem by continuity. More quantitatively the evolved-vector distance from the no-change device is bounded by $`t\|A-B\|`$ by variation of constants. A flag absent in the reference has probability at most $`t^2\|A-B\|^2`$.

This is a reversible recording process. Finite-dimensional recurrence permits later returns arbitrarily close to the starting position. A reliable answer throughout a specified short window, a high time average and a permanent record are different requirements.
