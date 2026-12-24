[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Gate/Speed.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How fast can a clock-limited reader write its answer?

[Moving reader](README.md) · [Nine-level decision experiment](../Rates/Decision.md)

A finite clock limits how well the reader can distinguish two phases. A finite coupling limits how quickly the reader can change its answer from the initial guess. Under the conditions below, **the two limits multiply the advantage over guessing**. The bound is exact, even for a reader triggered by motion across one bond.

## 1. One output at a fixed time

Use units $\hbar=1$. Supply either of two states $\rho_+,\rho_-$ with equal probabilities. These include the same independently prepared clock. Write $Q$ for their combined internal energy. All coherent resources for this energy are counted in the input. Motion and optional auxiliary registers start independently in a prescribed state and carry zero charge under $Q$. Motion may have its own kinetic energy. Require separate conservation $[H,Q]=0$ for the full time-independent Hamiltonian $H$. Work in finite dimensions, or with bounded operators and the finite internal spectrum used here.

There is one fixed two-state degenerate pointer. It starts in the plus state. Let $P$ project onto this state with identity on everything else. At time $t$ report plus on $P$ and minus on $I-P$, counting every trial. Any operation that changes this report must be included in the evolution. Assume

```math
 [P,Q]=0,\qquad \|(I-P)HP\|\le g .
```

This is a bound on the operator norm coupling the two pointer sectors. It allows arbitrary dynamics within each sector.

Write $`E_*`$ for the minimum equal-prior decision error on the specified inputs over all binary effects commuting with $Q$. Define

```math
 s(t)=\sin^2\!\big(\min\{gt,\pi/2\}\big),\qquad t\ge0 .
```

**The least possible error at the specified time is**

```math
 \boxed{ E_{\min}(t)=\frac{1-s(t)}2+s(t)E_* . }
```

Here the reader can be designed for the chosen time and arbitrary couplings within each energy sector are allowed. If only the width of the clock is prescribed, optimize $`E_*`$ over the permitted clocks. Equality for each clock makes this substitution exact, including for an infimum.

For example, with the two copies and width eight of the [finite certificate](../Rates/Decision.md), $`E_*`$ optimized over clocks is about $0.00540252117$. Halfway to the fastest possible full decision, at $gt=\pi/4$, even the best reader errs about **25.270126%** of the time. Full advantage needs $gt\ge\pi/2$ when $`E_*<1/2`$.

## 2. Proof and equality conditions

For any normalized pure input in $P$ let $`p(t)=\|(I-P)\psi(t)\|^2`$. Schrödinger evolution gives
$$
 |p'(t)|\le 2g\sqrt{p(t)(1-p(t))}.
$$
Only the off-diagonal block of $H$ contributes. Integrating the angular speed gives $\arcsin\sqrt{p(t)}\le gt$ until the first possible unit probability. One rigorous way to handle endpoints is to integrate the derivative of $\arcsin\sqrt{(p+\epsilon)/(1+2\epsilon)}$, bounded in magnitude by $g$, and let $\epsilon\downarrow0$. Therefore $p(t)\le s(t)$ on every such input.

Compress the evolved minus projector to the initial blank pointer and average over the fixed auxiliary and motional input. The resulting effect $F$ on signal and clock obeys
$$
 0\le F\le s(t)I,\qquad [F,Q]=0 .
$$
The first inequality uses the probability bound for **all** inputs. The commutator follows from separate conservation and the trivial action of $Q$ on the other registers. For $s(t)>0$, $F/s(t)$ is itself an allowed invariant effect. With $D=\rho_- -\rho_+$,

```math
 \frac12-E(t)=\frac12\mathrm{Tr}(F D)
       \le s(t)\big(\tfrac12-E_*\big).
```

At $s(t)=0$ the pointer remains plus. For $s(t)>0$ equality requires $F/s(t)$ to be an optimal invariant decision. More explicitly, let $D_0=\sum_n P_n D P_n$ for the spectral projections $P_n$ of $Q$. The normalized effect must equal identity on the positive spectral subspace of $D_0$ and vanish on the negative one. Any allowed choice on its null space gives the same error. This follows by maximizing the trace in an eigenbasis of $D_0$.

Let $\Pi_-$ project onto the positive subspace of $D_0$. A stationary contact attains the bound with

```math
 H=Q+h\,\Pi_-\otimes X,\qquad
 h=\min\{g,\pi/(2t)\},\quad t>0 ,
```

where $X$ flips the pointer. An overall scalar can make $H$ nonnegative. The minus effect is $\sin^2(ht)\Pi_-$. For times beyond the first maximum this construction uses a smaller coupling chosen in advance. One fixed device can undo its answer later.

## 3. Equality with a moving signal

Use a left site $0$, a right site $1$, and a unitary $B$ on the internal system and pointer commuting with $Q$. Choose $B$ to realize any optimal invariant readout on the blank. For example, it can flip the pointer on $\Pi_-$ and leave it unchanged elsewhere. The sector rotations of the moving reader can also be used if they attain $`E_*`$ for the supplied clock. Set
$$
 H=I\otimes Q+hI-h\big(|1\rangle\langle0|\otimes B+
                                      |0\rangle\langle1|\otimes B^\dagger\big).
$$
The operator in parentheses is a Hermitian involution. Its norm is one, so the coupling between pointer sectors is at most $h\le g$. The evolution from the left on internal input $\eta$ including the blank is, up to a scalar phase,
$$
 \cos(ht)|0\rangle e^{-itQ}\eta+
          i\sin(ht)|1\rangle B e^{-itQ}\eta .
$$
Ignoring position gives an unchanged guess with weight $1-s(t)$ and the optimal decision with weight $s(t)$. This saturates the bound without postselection. At first full transfer the entire internal output is the desired gate output in the free frame. The argument optimizes the decision alone. It places no independent optimality guarantee on the quality of signal or clock return.

## 4. How long for an entire chain?

Requiring the carrier to reach the far endpoint exactly adds a distance constraint. Here is the even-site perfect-transfer bound in the notation of the [moving reader](README.md). The spin-chain speed limit is established prior work. [Yung, 2006](https://arxiv.org/abs/quant-ph/0603179) and [Kay, Xie and Tamon, 2016](https://arxiv.org/abs/1609.01854).

Take a scalar nearest-neighbour path with $L+1=2m$ sites and arbitrary real site energies. Let $b>0$ be the magnitude of its central hopping. Perfect endpoint transfer at time $T$ requires
$$
                    T\ge \frac{\pi(L+1)}{4b}.
$$
The same holds for the internal gate on the path obtained by conjugation in the companion note, since that conjugation preserves every position probability.

**Proof.** Transfer excludes disconnected links. Choose site phases so each hopping is real and positive. The tridiagonal matrix $K$ has a cyclic endpoint since successive applications reach one new site with nonzero coefficient. Its spectrum is simple and every eigenvector has nonzero endpoint weight. Perfect transfer forces equal spectral measures at the endpoints by projecting the transfer equation onto each eigenspace. Orthogonalizing $1,x,\ldots,x^{2m-1}$ with positive leading coefficients in this measure recovers the site basis starting from either end, because each new power adds one site with positive coefficient. Thus the two orders recover the same matrix and $K$ is reflection symmetric.

In the symmetric and antisymmetric bases of mirror pairs the two blocks $K_+,K_-$ differ by $2b$ on the last diagonal entry alone. Their ordered eigenvalues satisfy $\lambda_j^+\ge\lambda_j^-$ by the variational principle. Every symmetric eigenmode gains the same transfer phase and every antisymmetric eigenmode its opposite, since none has zero endpoint amplitude. Consequently each difference is at least $\pi/T$. Taking traces gives
$$
           2b=\sum_{j=1}^m(\lambda_j^+-\lambda_j^-)\ge m\pi/T.
$$
For hopping magnitudes $J\sqrt{(x+1)(L-x)}/(L+1)$ from $x$ to $x+1$, the central value is $J/2$ and the transfer time $\pi(L+1)/(2J)$ saturates the inequality. An earlier readout anywhere to the right of the contact need not meet this endpoint requirement.

## Scope

The first bound depends on a fixed initial guess and a fixed pointer measurement. Reading a different observable, using coherently prepared additional clocks or allowing an unpriced final decoding changes the problem. The contact can be spatially short while $B$ requires complicated interactions among internal levels. Neither bound prices that synthesis, long-term storage or the preparation of the incoming state. These are model predictions and written proofs.
